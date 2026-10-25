#!/usr/bin/env python3
"""Convert academic/technical documents (PDF, PPTX, DOCX) to Markdown.

Docling is the primary engine (layout analysis, tables, LaTeX formulas, OCR);
MarkItDown is the fallback. Run with the project venv:

    .venv/bin/python .claude/skills/doc-to-markdown/scripts/convert.py documents/
"""

from __future__ import annotations

import argparse
import json
import logging
import re
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

SUPPORTED = {".pdf", ".pptx", ".docx"}
PROFILES = ("auto", "paper", "thesis", "slides", "technical")
THESIS_MIN_PAGES = 60
TEXTLESS_PAGE_CHARS = 20  # a page with less extractable text than this has no real text layer

log = logging.getLogger("doc-to-markdown")


class EnvironmentBroken(RuntimeError):
    """Docling cannot run at all (e.g. a shared library vanished after `brew upgrade`)."""


@dataclass
class PdfInfo:
    pages: int
    landscape_ratio: float
    textless_ratio: float
    title: str | None


@dataclass
class Result:
    markdown: str
    engine: str
    pages: int | None
    title: str | None


# --------------------------------------------------------------------------- #
# Inspection
# --------------------------------------------------------------------------- #


def inspect_pdf(path: Path, sample: int = 12) -> PdfInfo:
    import pypdfium2 as pdfium

    pdf = pdfium.PdfDocument(str(path))
    try:
        n = len(pdf)
        idx = sorted({round(i * (n - 1) / max(sample - 1, 1)) for i in range(min(sample, n))})
        landscape = textless = 0
        for i in idx:
            page = pdf[i]
            w, h = page.get_size()
            if page.get_rotation() in (90, 270):
                w, h = h, w
            landscape += w / h > 1.2
            textless += len(page.get_textpage().get_text_range().strip()) < TEXTLESS_PAGE_CHARS
        title = (pdf.get_metadata_dict().get("Title") or "").strip()
        return PdfInfo(
            pages=n,
            landscape_ratio=landscape / len(idx) if idx else 0.0,
            textless_ratio=textless / len(idx) if idx else 1.0,
            title=title if is_meaningful_title(title, path) else None,
        )
    finally:
        pdf.close()


def is_meaningful_title(title: str, path: Path) -> bool:
    if len(title) < 4 or title.lower() in {"untitled", path.stem.lower()}:
        return False
    if title.lower().startswith(("microsoft word", "microsoft powerpoint", "powerpoint presentation")):
        return False
    if re.search(r"\.(docx?|pptx?|pdf|tex|dvi)$", title, re.I):
        return False
    # Publisher job IDs such as "EM-NBRI240033 265..283" or "IJM-08-2020-0378_proof 982..1000"
    if re.search(r"\d+\.\.\d+|_proof\b", title, re.I):
        return False
    return len(re.findall(r"\b[^\W\d_]{2,}\b", title)) >= 2


def detect_profile(path: Path, info: PdfInfo | None) -> str:
    if path.suffix.lower() == ".pptx":
        return "slides"
    if info:
        if info.landscape_ratio >= 0.6:
            return "slides"
        if info.pages > THESIS_MIN_PAGES:
            return "thesis"
    return "paper"


def ocr_mode(requested: str, info: PdfInfo | None) -> str:
    """Return 'off', 'regions' (bitmaps only) or 'full' (whole-page OCR)."""
    if requested == "off":
        return "off"
    if requested == "force":
        return "full"
    if info and info.textless_ratio >= 0.5:  # scanned: most pages are images only
        return "full"
    return "regions"


# --------------------------------------------------------------------------- #
# Docling
# --------------------------------------------------------------------------- #

_converters: dict[tuple, object] = {}


def ocr_options(engine: str, langs: list[str], full_page: bool):
    from docling.datamodel import pipeline_options as po

    cls = {
        "auto": po.OcrAutoOptions,  # macOS: Apple Vision (ocrmac), else RapidOCR
        "ocrmac": po.OcrMacOptions,
        "rapidocr": po.RapidOcrOptions,
        "tesseract": po.TesseractCliOcrOptions,
    }[engine]
    return cls(
        lang=[f"iso:{lang.strip()}" for lang in langs if lang.strip()],
        mode=po.OcrMode.FULL_PAGE if full_page else po.OcrMode.DEFAULT,
    )


def docling_converter(profile: str, ocr: str, args: argparse.Namespace):
    key = (profile, ocr, args.ocr_engine, args.lang, args.formulas, args.images)
    if key in _converters:
        return _converters[key]

    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions()
    opts.do_ocr = ocr != "off"
    if opts.do_ocr:
        opts.ocr_options = ocr_options(args.ocr_engine, args.lang.split(","), ocr == "full")
    opts.do_table_structure = True
    opts.table_structure_options.mode = TableFormerMode.ACCURATE
    opts.table_structure_options.do_cell_matching = True
    # Formula decoding is ~10x the cost of everything else: default it on only for short docs.
    opts.do_formula_enrichment = args.formulas if args.formulas is not None else profile in ("paper", "technical")
    opts.do_code_enrichment = profile == "technical"
    opts.generate_picture_images = args.images
    opts.images_scale = 2.0

    conv = DocumentConverter(
        allowed_formats=[InputFormat.PDF, InputFormat.DOCX, InputFormat.PPTX],
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)},
    )
    _converters[key] = conv
    return conv


def convert_docling(path: Path, out_md: Path, profile: str, ocr: str, args) -> Result:
    from docling_core.types.doc import ImageRefMode

    doc = docling_converter(profile, ocr, args).convert(path).document

    tmp = out_md.with_suffix(".docling.md")

    def export(page_no: int | None = None) -> str:
        doc.save_as_markdown(
            tmp,
            artifacts_dir=Path(f"{out_md.stem}_artifacts"),
            image_mode=ImageRefMode.REFERENCED if args.images else ImageRefMode.PLACEHOLDER,
            page_no=page_no,
        )
        return tmp.read_text(encoding="utf-8")

    try:
        if profile == "slides" and doc.pages:
            notes = pptx_notes(path) if path.suffix.lower() == ".pptx" else {}
            md = join_slides([export(p) for p in sorted(doc.pages)], notes)
        else:
            md = export()
    finally:
        tmp.unlink(missing_ok=True)
    title = doc.name if is_meaningful_title(doc.name or "", path) else None
    return Result(md, "docling", doc.num_pages() or None, title)


def pptx_notes(path: Path) -> dict[int, str]:
    """Speaker notes per 1-based slide number (Docling does not export them)."""
    try:
        from pptx import Presentation
    except ImportError:
        return {}
    notes = {}
    for i, slide in enumerate(Presentation(str(path)).slides, 1):
        if slide.has_notes_slide:
            text = slide.notes_slide.notes_text_frame.text.strip()
            if text:
                notes[i] = text
    return notes


def join_slides(chunks: list[str], notes: dict[int, str]) -> str:
    out = []
    for i, chunk in enumerate(chunks, 1):
        body = chunk.strip()
        # Demote headings inside a slide so "## Slide N" stays the section level.
        body = re.sub(r"^(#{1,5}) ", lambda m: "#" * max(len(m.group(1)) + 1, 3) + " ", body, flags=re.M)
        part = f"## Slide {i}\n\n{body}" if body else f"## Slide {i}\n\n*(no text)*"
        if i in notes:
            part += "\n\n> **Speaker notes:** " + notes[i].replace("\n", "\n> ")
        out.append(part)
    return "\n\n---\n\n".join(out)


# --------------------------------------------------------------------------- #
# MarkItDown
# --------------------------------------------------------------------------- #


def convert_markitdown(path: Path) -> Result:
    from markitdown import MarkItDown

    res = MarkItDown(enable_plugins=False).convert(str(path))
    md = res.text_content
    if path.suffix.lower() == ".pptx":
        chunks, notes = re.split(r"<!-- Slide number: \d+ -->", md)[1:], {}
        for i, chunk in enumerate(chunks):
            body, _, note = chunk.partition("### Notes:")
            chunks[i] = body
            if note.strip():
                notes[i + 1] = note.strip()
        md = join_slides(chunks, notes)
    return Result(md, "markitdown", None, getattr(res, "title", None))


# --------------------------------------------------------------------------- #
# Post-processing
# --------------------------------------------------------------------------- #


def normalize_headings(md: str) -> str:
    """Shift headings so the shallowest one outside code fences is level 1."""
    lines, in_fence, levels = md.splitlines(), False, []
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence and (m := re.match(r"^(#{1,6}) ", line)):
            levels.append(len(m.group(1)))
    shift = min(levels, default=1) - 1
    if shift <= 0:
        return md
    out, in_fence = [], False
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence and re.match(r"^#{1,6} ", line):
            line = line[shift:]
        out.append(line)
    return "\n".join(out)


CHAPTER_RE = re.compile(r"^(BAB|CHAPTER|BAGIAN|PART|LAMPIRAN|APPENDIX)\b|^[IVX]+\.?\s", re.I)
NUMBERED_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+\S")
ENUM_RE = re.compile(r"^(\d+|[A-Za-z])[.)]\s+\S")  # "1. Foo", "b. Foo", "A) Foo"
# Cover-page lines that are not the document's title.
NOT_TITLE_RE = re.compile(
    r"^(universitas|institut|fakultas|program studi|departemen|karya akhir|skripsi|tesis|"
    r"disertasi|tugas akhir|laporan|proposal|halaman|lembar|"
    # journal first-page boilerplate
    r"abstract|a b s t r a c t|article info|a r t i c l e|original (paper|article|research)|"
    r"research (article|paper)|review article|full paper|short paper|contents lists|"
    r"journal of|international journal|proceedings|keywords)\b"
    r"|\bjournal$",
    re.I,
)


def is_garbled(text: str) -> bool:
    """Text from a PDF font with a broken encoding map: mostly punctuation, few letters."""
    t = text.replace("&amp;", "&").strip()
    return len(t) >= 8 and sum(c.isalpha() for c in t) / len(t) < 0.5


def is_title_candidate(text: str) -> bool:
    if NOT_TITLE_RE.search(text) or is_garbled(text) or re.fullmatch(r"Slide \d+", text):
        return False
    return len(re.findall(r"\b[^\W\d_]{2,}\b", text)) >= 2  # not a page number / author initial


# Word's Symbol/Wingdings characters land in the Private Use Area (U+F0xx). Map the common ones;
# where the two fonts disagree, the reading that appears in academic documents wins (bullets, ○, ✓).
SYMBOL_FONT_GLYPHS = {
    **{chr(0xF000 + c): chr(c) for c in range(0x20, 0x40) if chr(c) not in "\"$'*"},
    **dict(zip(
        (chr(0xF000 + ord(c)) for c in "abcdefghiklmpqrstwxyzDFGLPQSWY"),
        "αβχδεφγηικλμπθρστωξψζΔΦΓΛΠΘΣΩΨ",
    )),
    "\uf022": "∀", "\uf024": "∃", "\uf02a": "∗", "\uf0a3": "≤", "\uf0b3": "≥", "\uf0b1": "±",
    "\uf0b4": "×", "\uf0b8": "÷", "\uf0b9": "≠", "\uf0bb": "≈", "\uf0ae": "→", "\uf0ac": "←",
    "\uf0de": "⇒", "\uf0db": "⇔", "\uf0a5": "∞", "\uf0b6": "∂", "\uf0d6": "√", "\uf0e5": "∑",
    "\uf0f2": "∫", "\uf0ce": "∈", "\uf0c7": "∩", "\uf0c8": "∪", "\uf0b0": "°", "\uf0b7": "•",
    # Wingdings
    "\uf06e": "■", "\uf071": "❑", "\uf076": "❖", "\uf0a1": "○", "\uf0a7": "▪", "\uf0a8": "◻",
    "\uf0d8": "➢", "\uf0e0": "→", "\uf0fb": "✗", "\uf0fc": "✓", "\uf0fe": "☑",
}


def clean_control_chars(md: str) -> str:
    """Repair characters that PDF fonts with custom encodings leak as control codes."""
    md = re.sub(r"\x00(?=[\d.])", "-", md)  # minus sign before numbers (Emerald/Wiley tables)
    md = re.sub(r"(?<=\d)\x03+", lambda m: "*" * len(m.group()), md)  # significance stars
    md = re.sub(r"[\uf020-\uf0ff]", lambda m: SYMBOL_FONT_GLYPHS.get(m.group(), m.group()), md)
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", md)


def _is_prose(line: str) -> bool:
    return bool(line.strip()) and not line.lstrip().startswith(("|", "![", "$$", "<!--", "```", "~~~"))


def drop_noise(md: str, pages: int | None) -> str:
    """Remove garbled-encoding lines and repeated running headers/footers ("Universitas Indonesia")."""
    lines = md.splitlines()
    counts: dict[str, int] = {}
    for line in lines:
        key = line.lstrip("#").strip().lower()
        if _is_prose(line) and len(key) <= 60:
            counts[key] = counts.get(key, 0) + 1
    threshold = max(5, int((pages or 0) * 0.1))
    out, in_fence = [], False
    for line in lines:
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence and _is_prose(line):
            text = line.lstrip("#").strip()
            if is_garbled(text) or counts.get(text.lower(), 0) >= threshold:
                continue
        out.append(line)
    return "\n".join(out)


def infer_heading_levels(md: str) -> str:
    """Rebuild heading depth for Docling PDF output, which flattens every section header.

    Title (first heading that isn't cover boilerplate like "UNIVERSITAS INDONESIA") -> #;
    "BAB I", "Chapter 1", "IV." and unnumbered headings -> ##; numbered sections take depth from
    their numbering: "3" -> ##, "3.2" -> ###, "3.2.1" -> ####. Enumerated sub-items ("a. Foo",
    and "1. Foo" once inside a BAB/Chapter) nest one level below the current section.
    """
    out, in_fence, seen_title, in_chapter, current = [], False, False, False, 2
    for line in md.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence and (m := re.match(r"^#{1,6} (.+)$", line)):
            text = m.group(1).strip()
            if not seen_title and is_title_candidate(text):
                level, seen_title = 1, True
            elif CHAPTER_RE.match(text):
                level = current = 2
                in_chapter = in_chapter or not re.match(r"^[IVX]+\.?\s", text)
            elif (n := NUMBERED_RE.match(text)) and not (in_chapter and ENUM_RE.match(text)):
                level = current = min(2 + n.group(1).count("."), 6)
            elif ENUM_RE.match(text):
                level = min(current + 1, 6)
            else:
                level = current = 2
            line = "#" * level + " " + text
        out.append(line)
    return "\n".join(out)


def postprocess(md: str, profile: str, images: bool, flat_headings: bool, pages: int | None = None) -> str:
    if not images:
        md = re.sub(r"^\s*<!-- image -->\s*$\n?", "", md, flags=re.M)
    md = clean_control_chars(md)
    if profile != "slides":
        md = drop_noise(md, pages)
        md = infer_heading_levels(md) if flat_headings else normalize_headings(md)
    md = re.sub(r"[ \t]+$", "", md, flags=re.M)
    md = re.sub(r"^((?!\|).+)\n(?=\|)", r"\1\n\n", md, flags=re.M)  # tables need a blank line before
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def first_heading(md: str) -> str | None:
    if m := re.search(r"^# (.+)$", md, re.M):
        return m.group(1).strip()
    for m in re.finditer(r"^#{2,3} (.+)$", md, re.M):
        if is_title_candidate(m.group(1).strip()):
            return m.group(1).strip()
    return None


def front_matter(**fields) -> str:
    lines = ["---"]
    for k, v in fields.items():
        if v is not None:
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False) if isinstance(v, str) else v}")
    return "\n".join(lines + ["---", ""]) + "\n"


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #


def refresh_one(md_path: Path) -> str:
    """Re-run post-processing on an existing output, without re-converting the source.

    Docling's raw output is not kept, but every post-processing step is idempotent and
    infer_heading_levels() ignores the current levels, so this matches a fresh conversion.
    """
    text = md_path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("no front matter (not produced by this script)")
    fields = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(": ")
        try:
            fields[key] = json.loads(value)
        except json.JSONDecodeError:
            fields[key] = value
    profile = fields.get("type", "paper")
    docling_pdf = str(fields.get("converter", "")).startswith("docling") and str(
        fields.get("source", "")
    ).lower().endswith(".pdf")
    body = postprocess(
        text[m.end() :], profile, images=True, flat_headings=docling_pdf, pages=fields.get("pages")
    )
    old_title = str(fields.get("title", ""))
    if not is_title_candidate(old_title):
        fields["title"] = first_heading(body) or md_path.stem
    md_path.write_text(front_matter(**fields) + body, encoding="utf-8")
    return f"title: {old_title!r} -> {fields['title']!r}" if fields["title"] != old_title else "title unchanged"


def collect(inputs: list[str], out_dir: Path) -> list[tuple[Path, Path]]:
    """Return (source, output .md) pairs; directory inputs keep their sub-structure."""
    pairs = []
    out_abs = out_dir.resolve()
    for raw in inputs:
        p = Path(raw)
        if p.is_dir():
            for f in sorted(p.rglob("*")):
                if (
                    f.suffix.lower() in SUPPORTED
                    and not f.name.startswith(("~$", "."))
                    and out_abs not in f.resolve().parents
                ):
                    pairs.append((f, out_dir / f.relative_to(p).with_suffix(".md")))
        elif p.is_file() and p.suffix.lower() in SUPPORTED:
            pairs.append((p, out_dir / f"{p.stem}.md"))
        else:
            log.warning("skip (missing or unsupported): %s", p)
    return pairs


def convert_one(src: Path, out_md: Path, args) -> str:
    info = inspect_pdf(src) if src.suffix.lower() == ".pdf" else None
    profile = detect_profile(src, info) if args.profile == "auto" else args.profile
    ocr = ocr_mode(args.ocr, info) if src.suffix.lower() == ".pdf" else "off"
    out_md.parent.mkdir(parents=True, exist_ok=True)

    result, note = None, ""
    if args.engine == "docling":
        try:
            result = convert_docling(src, out_md, profile, ocr, args)
            if len(result.markdown.strip()) < 100:
                note, result = " (docling output empty, fell back)", None
        except (ImportError, OSError) as e:
            # Broken environment (missing module / shared library), not a bad document: stop
            # instead of silently degrading every file to MarkItDown.
            raise EnvironmentBroken(f"{type(e).__name__}: {e}") from e
        except Exception as e:  # noqa: BLE001 - any Docling failure -> fallback
            log.debug("docling failed", exc_info=True)
            note = f" (docling failed: {type(e).__name__}: {e}, fell back)"
    if result is None:
        result = convert_markitdown(src)

    md = postprocess(
        result.markdown,
        profile,
        images=args.images and result.engine == "docling",
        flat_headings=result.engine == "docling" and src.suffix.lower() == ".pdf",
        pages=info.pages if info else result.pages,
    )
    title = (info and info.title) or result.title or first_heading(md) or src.stem
    converter = result.engine + (f", ocr={ocr}" if result.engine == "docling" and ocr != "off" else "")
    try:
        source = str(src.resolve().relative_to(Path.cwd()))
    except ValueError:
        source = str(src.resolve())
    header = front_matter(
        title=title,
        source=source,
        type=profile,
        pages=(info.pages if info else result.pages),
        converter=converter,
        converted=date.today().isoformat(),
    )
    out_md.write_text(header + md, encoding="utf-8")
    return f"{converter}, {profile}{note}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="files or directories (.pdf .pptx .docx)")
    ap.add_argument("--out", default="documents/md", help="output directory (default: documents/md)")
    ap.add_argument("--engine", choices=("docling", "markitdown"), default="docling")
    ap.add_argument("--profile", choices=PROFILES, default="auto")
    ap.add_argument("--ocr", choices=("auto", "off", "force"), default="auto")
    ap.add_argument("--ocr-engine", choices=("auto", "ocrmac", "rapidocr", "tesseract"), default="auto")
    ap.add_argument("--lang", default="en,id", help="OCR languages as BCP-47 codes, comma-separated (default: en,id)")
    ap.add_argument(
        "--formulas",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="decode equations to LaTeX (default: on for paper/technical, off for thesis/slides)",
    )
    ap.add_argument("--no-images", dest="images", action="store_false", help="do not export figures")
    ap.add_argument("--force", action="store_true", help="re-convert even if output is up to date")
    ap.add_argument(
        "--refresh",
        action="store_true",
        help="re-apply post-processing to existing .md outputs (INPUTS = .md files or dirs); no re-conversion",
    )
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.WARNING, format="%(levelname)s %(message)s")
    if not args.verbose:
        for name in ("docling", "docling_core", "rapidocr", "RapidOCR", "ocrmac", "httpx"):
            logging.getLogger(name).setLevel(logging.ERROR)

    if args.refresh:
        mds = [f for raw in args.inputs for f in ([Path(raw)] if Path(raw).is_file() else sorted(Path(raw).rglob("*.md")))]
        for md_path in mds:
            try:
                print(f"refreshed  {md_path}  [{refresh_one(md_path)}]")
            except Exception as e:  # noqa: BLE001
                print(f"FAIL  {md_path}: {type(e).__name__}: {e}", file=sys.stderr)
        return 0

    pairs = collect(args.inputs, Path(args.out))
    if not pairs:
        print("nothing to convert", file=sys.stderr)
        return 1

    failed = 0
    for src, out_md in pairs:
        if not args.force and out_md.exists() and out_md.stat().st_mtime >= src.stat().st_mtime:
            print(f"up-to-date  {src} -> {out_md}")
            continue
        t0 = time.time()
        try:
            how = convert_one(src, out_md, args)
            print(f"ok   {time.time() - t0:6.1f}s  {src} -> {out_md}  [{how}]")
        except EnvironmentBroken as e:
            print(
                f"ERROR docling cannot run: {e}\n"
                "Fix the environment (e.g. `brew install openssl@3`, or recreate .venv), "
                "or pass --engine markitdown to convert without Docling.",
                file=sys.stderr,
            )
            return 2
        except Exception as e:  # noqa: BLE001
            failed += 1
            log.debug("conversion failed", exc_info=True)
            print(f"FAIL {time.time() - t0:6.1f}s  {src}: {type(e).__name__}: {e}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
