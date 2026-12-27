#!/usr/bin/env python3
"""Export the manuscript to Word (``thesis.docx``) with Pandoc in Docker.

Pandoc cannot read the ``uithesis`` class, so the LaTeX sources are first flattened into one plain
``report`` document (``word/build/thesis-flat.tex``):

- every number is taken from the last PDF build (``*.aux``, ``thesis.lot``, ``thesis.lof``), so headings,
  captions ("Tabel 2.1 Judul") and ``\\ref`` match the PDF exactly; run ``./build.sh`` first;
- ``UIlongtable`` becomes a plain ``table`` + ``tabular``; ``P``/``E`` columns become ``p`` columns (the
  ``E`` number columns are right-aligned afterwards in Word);
- TikZ diagrams are replaced by their preview PNG (``diagrams/preview/``, rebuilt when the YAML is newer);
- ``\\textcite``/``\\parencite`` are left to Pandoc citeproc with ``word/apa.csl`` and Indonesian locale.

The page setup (A4, 3 cm margins, Times New Roman 12, 1.5 spacing, bordered tables) lives in a reference
document generated from Pandoc's default one. ``frontmatter.py`` then adds the pages that
``\\makefrontmatter`` generates in the PDF, the page numbers and footer, and the landscape pages (see its
docstring). Daftar isi/gambar/tabel/lampiran are Word fields: Word fills them when it asks to update fields
on opening (answer Yes).

Usage (from the repo root):
    .venv/bin/python karya-akhir/word/build_docx.py          # -> karya-akhir/thesis.docx
    .venv/bin/python karya-akhir/word/build_docx.py --revisi # -> karya-akhir/thesis-revisi.docx

With ``--revisi`` the text inside ``\\rev{R-xx}{...}`` is highlighted yellow and gets a Word comment (once per
paragraph and code); ``\\revtanda{R-xx}`` becomes a highlighted "[Revisi R-xx]" line. The comment text comes from
``word/build/revisi-komentar.json`` (``{"R-02": "..."}``, written by the tabel-revisi script) when it exists.
Without the flag both macros leave only their text. The Daftar Istilah is rebuilt from ``config/glossary.tex``.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.run import Run
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontmatter  # noqa: E402

KA = Path(__file__).resolve().parents[1]  # karya-akhir/
WORD = KA / "word"
BUILD = WORD / "build"
PANDOC_IMAGE = "pandoc/core:latest"
REPO = KA.parent

CHAPTERS = ["bab1", "bab2", "bab3", "bab4", "bab5"]


# --------------------------------------------------------------------------- LaTeX helpers
def read_group(s: str, i: int, open_="{", close="}") -> tuple[str, int]:
    """Content of the balanced group starting at or after ``i`` (whitespace skipped) and the index after it."""
    while s[i].isspace():
        i += 1
    if s[i] != open_:
        raise ValueError(f"expected {open_!r} at: {s[i:i + 60]!r}")
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == open_:
            depth += 1
        elif c == close:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError(f"unbalanced group at: {s[i:i + 60]!r}")


def strip_comments(s: str) -> str:
    out = []
    for line in s.splitlines(keepends=True):
        if line.lstrip().startswith("%"):
            continue  # a comment-only line is not a paragraph break in LaTeX
        out.append(re.sub(r"(?<!\\)%.*", "", line))
    return "".join(out)


def env_body(s: str, name: str) -> str:
    m = re.search(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (name, name), s, re.S)
    return m.group(1) if m else ""


def macro_arg(s: str, name: str) -> str:
    m = re.search(r"\\%s(?![A-Za-z])" % name, s)
    return read_group(s, m.end())[0] if m else ""


# --------------------------------------------------------------------------- revision markers
REV_TOKEN = re.compile(r"ZZREV(R\d+)ZZ|ZZVERZZ")


def rev_markers(s: str, revisi: bool) -> str:
    """Replace \rev{R-xx}{text} and \revtanda{R-xx} by text tokens (revisi) or by the bare text (final)."""
    out, pos = [], 0
    for m in re.finditer(r"\\(rev|revtanda)(?![A-Za-z])", s):
        if m.start() < pos:
            continue
        code, i = read_group(s, m.end())
        tag = re.sub(r"\W", "", code)
        out.append(s[pos:m.start()])
        if m.group(1) == "revtanda":
            out.append(f"\n\nZZREV{tag}ZZ[Revisi {code}]ZZVERZZ\n\n" if revisi else "")
            pos = i
        else:
            text, pos = read_group(s, i)
            text = rev_markers(text, revisi)
            out.append(f"ZZREV{tag}ZZ{text}ZZVERZZ" if revisi else text)
    out.append(s[pos:])
    return "".join(out)


def mark_revisions(path: Path) -> None:
    """Highlight the runs between the revision tokens and attach one comment per paragraph and code."""
    notes_file = BUILD / "revisi-komentar.json"
    notes = json.loads(notes_file.read_text()) if notes_file.exists() else {}
    doc = Document(path)
    n_spans = n_comments = 0

    def comment(runs, tag, seen):
        nonlocal n_comments
        if not runs or tag in seen:
            return
        seen.add(tag)
        code = f"{tag[0]}-{tag[1:]}"
        doc.add_comment(runs=[Run(runs[0], None), Run(runs[-1], None)],
                        text=notes.get(code, f"Revisi {code}"), author="Condro Wiyono", initials="CW")
        n_comments += 1

    for par in doc.element.body.iter(qn("w:p")):
        active, span, seen = None, [], set()
        for r in list(par.iter(qn("w:r"))):
            texts = r.findall(qn("w:t"))
            text = "".join(t.text or "" for t in texts)
            if not REV_TOKEN.search(text):
                if active and (texts or r.find(qn("w:drawing")) is None):
                    Run(r, None).font.highlight_color = WD_COLOR_INDEX.YELLOW
                    span.append(r)
                continue
            anchor, pos = r, 0
            pieces = []
            for m in REV_TOKEN.finditer(text):
                if m.start() > pos:
                    pieces.append(("text", text[pos:m.start()]))
                pieces.append(("start", m.group(1)) if m.group(1) else ("end", ""))
                pos = m.end()
            if pos < len(text):
                pieces.append(("text", text[pos:]))
            for kind, val in pieces:
                if kind == "start":
                    active, span = val, []
                    n_spans += 1
                elif kind == "end":
                    comment(span, active, seen)
                    active, span = None, []
                else:
                    new = copy.deepcopy(r)
                    keep = new.findall(qn("w:t"))
                    for t in keep[1:]:
                        new.remove(t)
                    keep[0].text = val
                    keep[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    anchor.addnext(new)
                    anchor = new
                    if active:
                        Run(new, None).font.highlight_color = WD_COLOR_INDEX.YELLOW
                        span.append(new)
            r.getparent().remove(r)
        if active:
            print(f"  warning: revision span {active} not closed in its paragraph", file=sys.stderr)
            comment(span, active, seen)
    left = [t.text for t in doc.element.body.iter(qn("w:t")) if t.text and "ZZREV" in t.text or t.text and "ZZVERZZ" in t.text]
    if left:
        print(f"  warning: {len(left)} revision tokens left in the text: {left[:3]}", file=sys.stderr)
    doc.save(path)
    print(f"  revisions: {n_spans} spans highlighted, {n_comments} comments")



# --------------------------------------------------------------------------- numbers from the PDF build
def load_labels() -> dict[str, str]:
    labels = {}
    for aux in [KA / "thesis.aux", *KA.glob("src/**/*.aux")]:
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux.read_text(errors="replace")):
            labels[m.group(1)] = m.group(2)
    return labels


def load_list(ext: str) -> list[tuple[str, str]]:
    """(number, title) of each caption in ``thesis.<ext>``, in document order."""
    items = []
    for line in (KA / f"thesis.{ext}").read_text(errors="replace").splitlines():
        m = re.search(r"\\numberline \{([^}]*)\}\{\\ignorespaces (.*)\}\}\{", line)
        if m:
            items.append((m.group(1), m.group(2)))
    return items


def load_bab_titles() -> dict[str, str]:
    settings = (KA / "config/settings.tex").read_text()
    return dict(re.findall(r"\\Var\{\\(bab\w+)\}\{([^}]*)\}", settings))


# --------------------------------------------------------------------------- source transformations
class Flattener:
    def __init__(self, revisi: bool = False) -> None:
        self.revisi = revisi
        self.labels = load_labels()
        self.tables = load_list("lot")
        self.figures = load_list("lof")
        self.bab_titles = load_bab_titles()
        self.chapter = self.section = self.subsection = self.appendix = 0
        self.missing_refs: set[str] = set()
        self.right_cols: list[list[int]] = []
        self.landscape: list[str] = []  # caption labels ("Tabel 2.7") placed on landscape pages in the PDF

    # numbered captions ---------------------------------------------------------
    def numbered(self, kind: str, title: str) -> str:
        # The list is in page order; a float placed after a later longtable (Tabel 3.2 after 3.3) is out of
        # source order, so take the first remaining entry with this title, else the next one.
        items = self.tables if kind == "table" else self.figures
        norm = lambda t: re.sub(r"\W+", "", re.sub(r"\\[A-Za-z]+ ?", "", t))
        i = next((i for i, (_, t) in enumerate(items) if norm(t) == norm(title)), 0)
        num, listed = items.pop(i)
        if norm(listed) != norm(title):
            print(f"  warning: {kind} {num} caption differs from list: {title!r} vs {listed!r}", file=sys.stderr)
        return f"{'Tabel' if kind == 'table' else 'Gambar'} {num} {title}"

    def longtables(self, s: str) -> str:
        out, pos = [], 0
        for m in re.finditer(r"\\UIlongtablecaption(?![A-Za-z])", s):
            if m.start() < pos:
                continue
            parts, i = {}, m.start()
            while True:
                mm = re.compile(r"\s*\\UIlongtable(\w+)").match(s, i)
                if not mm:
                    break
                parts[mm.group(1)], i = read_group(s, mm.end())
            mb = re.compile(r"\s*\\begin\{UIlongtable\}").match(s, i)
            spec, i = read_group(s, mb.end())
            end = s.index(r"\end{UIlongtable}", i)
            body = s[i:end]
            caption = parts.get("caption", "").strip()
            table = ["\\begin{table}\n"]
            if caption:
                table.append(f"\\caption{{{caption}}}\n")  # numbered by captions(), in document order
            table.append(f"\\begin{{tabular}}{{{spec}}}\n{parts.get('firsthead', '')}\n{body}\n"
                         f"{parts.get('lasttail', '')}\n\\end{{tabular}}\n\\end{{table}}\n")
            out.append(s[pos:m.start()])
            out.append("".join(table))
            pos = end + len(r"\end{UIlongtable}")
        out.append(s[pos:])
        return "".join(out)

    def captions(self, s: str) -> str:
        wide = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{UIlandscape\}.*?\\end\{UIlandscape\}", s, re.S)]
        out, pos, env = [], 0, None
        for m in re.finditer(r"\\begin\{(table|figure)\}|\\caption\{", s):
            if m.group(1):
                env = m.group(1)
                continue
            if m.start() < pos:
                continue
            title, end = read_group(s, m.end() - 1)
            out.append(s[pos:m.start()])
            caption = self.numbered(env, title)
            if any(a < m.start() < b for a, b in wide):
                self.landscape.append(" ".join(caption.split()[:2]))
            out.append(f"\\caption{{{caption}}}")
            pos = end
        out.append(s[pos:])
        return "".join(out)

    def headings(self, s: str) -> str:
        def chapter(m):
            self.chapter += 1
            self.section = 0
            title = self.bab_titles[m.group(1)].upper()
            return f"\\chapter*{{BAB {self.chapter} {title}}}"

        def section(m):
            level, title_start = m.group(1), m.end() - 1
            title, end = read_group(s, title_start)
            if level == "section":
                self.section += 1
                self.subsection = 0
                num = f"{self.chapter}.{self.section}"
            else:
                self.subsection += 1
                num = f"{self.chapter}.{self.section}.{self.subsection}"
            return f"\\{level}*{{{num} {title}}}", end

        s = re.sub(r"\\chapter\{\\(bab\w+)\}", chapter, s)
        out, pos = [], 0
        for m in re.finditer(r"\\(section|subsection)\{", s):
            if m.start() < pos:
                continue
            new, end = section(m)
            out += [s[pos:m.start()], new]
            pos = end
        out.append(s[pos:])
        return "".join(out)

    def appendices(self, s: str) -> str:
        def lampiran(m):
            title, _ = read_group(m.group(0), len(r"\begin{lampiranBab}"))
            self.appendix += 1
            return f"\\chapter*{{Lampiran {self.appendix}: {title}}}"

        s = re.sub(r"\\begin\{lampiranBab\}\{(?:[^{}]|\{[^{}]*\})*\}", lampiran, s)
        return s.replace(r"\end{lampiranBab}", "")

    def refs(self, s: str) -> str:
        def ref(m):
            key = m.group(1)
            if key not in self.labels:
                self.missing_refs.add(key)
                return "??"
            return self.labels[key]

        return re.sub(r"\\ref\{([^}]+)\}", ref, s)

    def figures_png(self, s: str) -> str:
        # A note after the caption would turn the figure into a layout table in Word; it goes below instead.
        s = re.sub(r"(\\label\{fig:[^}]*\})\s*\\par(?:\\noindent)?\\small(.*?)\\end\{figure\}", r"\1\n\\end{figure}\n\n\2", s,
                   flags=re.S)
        return re.sub(r"\\input\{assets/diagrams/([\w-]+)\.tex\}",
                      r"\\includegraphics[width=\\linewidth]{diagrams/preview/\1.png}", s)

    @staticmethod
    def plumbing(s: str) -> str:
        s = re.sub(r"\\(begin|end)\{UIlandscape\}", "", s)
        s = re.sub(r"\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}", "", s)
        s = re.sub(r"\\(clearchapter|phantomsection|CAPinToC|clearpage|noindent)(?![A-Za-z])", "", s)
        # Column types of the class: P = ragged right, E = ragged left (numbers), U = centred. Pandoc drops the
        # first token of a cell under >{\raggedleft}, so E becomes p and right_columns() aligns it in Word
        # afterwards; Pandoc does not know U and would drop the whole table.
        s = re.sub(r"(?<![A-Za-z\\])[PEU]\{", "p{", s)
        # Cell colours are lost by Pandoc, so they travel as a text token that
        # frontmatter.shade_cells() turns back into cell shading; \cline and \multirow are dropped.
        colours = dict(re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}", s))
        s = re.sub(r"\\(cell|row)color\{(\w+)\}",
                   lambda m: f"{frontmatter.SHADE}{m.group(1)}{colours.get(m.group(2), 'D9D9D9')}{frontmatter.SHADE} ", s)
        s = re.sub(r"\\cline\{[^}]*\}", "", s)
        s = re.sub(r"\\multirow\{[^}]*\}\{[^}]*\}", "", s)
        # \multicolumn{1}{spec}{x} only re-aligns one header cell (Tabel Alur Seleksi Literatur); Pandoc drops the
        # whole table when spec holds >{...}, so the cell is reduced to x.
        while (i := s.find(r"\multicolumn{1}")) >= 0:
            _, j = read_group(s, s.index("{", i + len(r"\multicolumn{1}")))
            cell, k = read_group(s, s.index("{", j))
            s = s[:i] + cell + s[k:]
        s = s.replace("$<$", r"\textless{}").replace("$>$", r"\textgreater{}")  # plain text, not a Word equation
        # Layout-only enumitem options (topsep, itemsep, ...) are dropped; label= is kept.
        s = re.sub(r"(\\begin\{enumerate\})\[[^\]]*sep=[^\]]*\]", r"\1", s)
        return s

    def right_columns(self, s: str) -> None:
        """Record, per tabular in document order, the indices of its E (right-aligned) columns."""
        for m in re.finditer(r"\\begin\{tabular\}", s):
            spec, _ = read_group(s, m.end())
            cols, i = [], 0
            while i < len(spec):
                c = spec[i]
                if c in "@<>!":
                    _, i = read_group(spec, i + 1)
                    continue
                if c.isalpha():
                    if i + 1 < len(spec) and spec[i + 1] == "{":
                        _, i = read_group(spec, i + 1)
                    else:
                        i += 1
                    cols.append(c)
                    continue
                i += 1
            self.right_cols.append([k for k, c in enumerate(cols) if c == "E"])

    def chapter_file(self, path: Path) -> str:
        s = strip_comments(path.read_text())
        # A block marker inside a float (so it travels with the figure in the PDF) goes before the float in Word.
        s = re.sub(r"(\\begin\{(?:figure|table)\}(?:\[[^\]]*\])?\s*)(\\revtanda\{[^}]*\})", r"\2\n\n\1", s)
        s = rev_markers(s, self.revisi)
        s = self.longtables(s)
        s = self.captions(s)
        s = self.headings(s)
        s = self.appendices(s)
        s = self.figures_png(s)
        s = self.refs(s)
        self.right_columns(s)
        return self.plumbing(s)


def glossary_tex(revisi: bool) -> str:
    r"""Daftar Istilah as a two-column table, from the \istilah entries of config/glossary.tex (sorted by sort=)."""
    src = strip_comments((KA / "config/glossary.tex").read_text())
    rows = []
    for m in re.finditer(r"\\istilah\[sort=\{([^}]*)\}\]", src):
        _, i = read_group(src, m.end())
        name, i = read_group(src, i)
        desc, _ = read_group(src, i)
        rows.append((m.group(1).lower(), name, desc))
    if not rows:
        return ""
    body = "\n".join(f"{name} & {desc} \\\\ \\hline" for _, name, desc in sorted(rows))
    mark = "ZZREVR01ZZ[Revisi R-01]ZZVERZZ\n\n" if revisi else ""
    return ("\\chapter*{DAFTAR ISTILAH}\n" + mark + "\\begin{tabular}{|p{0.27\\linewidth}|p{0.63\\linewidth}|}\n\\hline\n"
            "\\textbf{Istilah} & \\textbf{Keterangan} \\\\ \\hline\n" + body + "\n\\end{tabular}\n")


def flatten(revisi: bool = False) -> tuple[str, list[str], list[list[int]]]:
    fl = Flattener(revisi)
    thesis = strip_comments((KA / "thesis.tex").read_text())
    thesis = rev_markers(thesis[thesis.index(r"\begin{document}"):], revisi)
    settings = strip_comments((KA / "config/settings.tex").read_text())
    judul = macro_arg(settings, "judul")

    parts = [
        r"\documentclass{report}",
        r"\newcommand{\f}[1]{\emph{#1}}",
        r"\newcommand{\bo}[1]{\textbf{#1}}",
        r"\newcommand{\todo}[1]{\textbf{[TODO: #1]}}",
        r"\newcommand{\judul}{%s}" % judul,
        r"\begin{document}",
        r"\chapter*{KATA PENGANTAR}",
        fl.plumbing(env_body(thesis, "kataPengantar")),
        r"\chapter*{ABSTRAK}",
        env_body(thesis, "abstrakID"),
        r"\noindent\textbf{Kata kunci:} " + macro_arg(thesis, "katakunci"),
        r"\chapter*{ABSTRACT}",
        env_body(thesis, "abstractEN"),
        r"\noindent\textbf{Keywords:} " + macro_arg(thesis, "keywords"),
    ]
    glossary = glossary_tex(revisi)
    if glossary:
        fl.right_columns(glossary)
        parts.append(fl.plumbing(fl.refs(glossary)))
    for name in CHAPTERS:
        parts.append(fl.chapter_file(KA / f"src/01-body/{name}.tex"))
    parts.append(fl.chapter_file(KA / "src/99-backMatter/acknowledgement.tex"))
    parts += [r"\chapter*{DAFTAR REFERENSI}", "", "REFSPLACEHOLDER", ""]
    parts.append(fl.chapter_file(KA / "src/99-backMatter/lampiran.tex"))
    parts.append(r"\end{document}")

    for kind, it in (("table", fl.tables), ("figure", fl.figures)):
        left = list(it)
        if left:
            print(f"  warning: {len(left)} {kind} captions in the list were not matched: {left}", file=sys.stderr)
    if fl.missing_refs:
        print(f"  warning: unresolved \\ref: {sorted(fl.missing_refs)}", file=sys.stderr)
    return "\n".join(parts), fl.landscape, fl.right_cols


def metadata() -> str:
    # No title block and no Pandoc table of contents: frontmatter.py builds the front pages and list fields.
    return "---\nlang: id-ID\nlink-citations: false\n---\n"


LUA_FILTER = r"""
-- Puts the bibliography where the placeholder paragraph stands (citeproc fills the div with id "refs").
function Para(el)
  if pandoc.utils.stringify(el) == "REFSPLACEHOLDER" then
    return pandoc.Div({}, pandoc.Attr("refs"))
  end
end
"""


# --------------------------------------------------------------------------- reference document
def set_fonts(rpr, name: str) -> None:
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = etree.SubElement(rpr, qn("w:rFonts"))
    for attr in list(rfonts.attrib):
        del rfonts.attrib[attr]
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)


def build_reference(path: Path) -> None:
    default = BUILD / "reference-default.docx"
    with open(default, "wb") as fh:
        subprocess.run(["docker", "run", "--rm", PANDOC_IMAGE, "-o", "/dev/stdout", "--print-default-data-file",
                        "reference.docx"], check=True, stdout=fh)
    doc = Document(default)

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(3)

    # Theme fonts override explicit ones, so every style's rFonts is rewritten.
    for el in doc.styles.element.iter(qn("w:rFonts")):
        for attr in list(el.attrib):
            del el.attrib[attr]
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            el.set(qn(attr), "Times New Roman")
    rpr_default = doc.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    set_fonts(rpr_default, "Times New Roman")

    styles = doc.styles

    def style(name):
        try:
            return styles[name]
        except KeyError:
            return styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)

    normal = style("Normal")
    normal.font.name, normal.font.size = "Times New Roman", Pt(12)
    for name in ("Body Text", "First Paragraph"):
        st = style(name)
        pf = st.paragraph_format
        pf.line_spacing, pf.space_before, pf.space_after = 1.5, Pt(0), Pt(6)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    compact = style("Compact")
    compact.paragraph_format.line_spacing = 1.0
    compact.paragraph_format.space_before = compact.paragraph_format.space_after = Pt(1)
    compact.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    for name, size, centered in (("Title", 14, True), ("Subtitle", 12, True), ("Heading 1", 14, True),
                                 ("Heading 2", 12, False), ("Heading 3", 12, False), ("Heading 4", 12, False),
                                 ("TOC Heading", 14, True)):
        st = style(name)
        st.font.size, st.font.bold, st.font.italic = Pt(size), True, False
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(12), Pt(12)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER if centered else WD_ALIGN_PARAGRAPH.LEFT
    style("Heading 1").paragraph_format.page_break_before = True
    for name in ("Author", "Date"):
        style(name).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for name in ("Table Caption", "Image Caption"):
        st = style(name)
        st.font.italic, st.font.size = False, Pt(12)
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        st.paragraph_format.keep_with_next = name == "Table Caption"
    style("Captioned Figure").paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    try:
        styles["Hyperlink"].font.color.rgb = RGBColor(0, 0, 0)
    except KeyError:
        pass

    # Table style "Table": single-line grid like the PDF.
    tstyle = styles["Table"].element
    tblpr = tstyle.find(qn("w:tblPr"))
    if tblpr is None:
        tblpr = etree.SubElement(tstyle, qn("w:tblPr"))
    for old in tblpr.findall(qn("w:tblBorders")):
        tblpr.remove(old)
    borders = etree.SubElement(tblpr, qn("w:tblBorders"))
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = etree.SubElement(borders, qn(f"w:{side}"))
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "4")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), "000000")
    # pandoc's style also draws a thicker rule under the header row; drop conditional formats.
    for cond in tstyle.findall(qn("w:tblStylePr")):
        tstyle.remove(cond)

    doc.save(path)


# --------------------------------------------------------------------------- main
def refresh_previews(flat: str) -> None:
    for name in re.findall(r"diagrams/preview/([\w-]+)\.png", flat):
        png, yaml = KA / f"diagrams/preview/{name}.png", KA / f"diagrams/{name}.yaml"
        if not png.exists() or yaml.stat().st_mtime > png.stat().st_mtime:
            print(f"  rebuilding diagram preview {name} ...")
            subprocess.run([sys.executable, str(KA / "diagrams/build_diagrams.py"), name, "--preview"],
                           check=True, cwd=REPO, stdout=subprocess.DEVNULL)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--revisi", action="store_true", help="highlight \\rev text and add comments -> thesis-revisi.docx")
    args = ap.parse_args()
    out = KA / ("thesis-revisi.docx" if args.revisi else "thesis.docx")
    BUILD.mkdir(parents=True, exist_ok=True)
    print("flattening LaTeX ...")
    flat, landscape, right_cols = flatten(args.revisi)
    (BUILD / "thesis-flat.tex").write_text(flat)
    (BUILD / "metadata.yaml").write_text(metadata())
    (BUILD / "refs.lua").write_text(LUA_FILTER)
    refresh_previews(flat)
    print("building reference document ...")
    build_reference(BUILD / "reference.docx")
    print("running pandoc ...")
    subprocess.run([
        "docker", "run", "--rm", "-v", f"{KA}:/data", "-w", "/data", PANDOC_IMAGE,
        "word/build/thesis-flat.tex", "--from=latex", "--to=docx", "--output=word/build/body.docx",
        "--metadata-file=word/build/metadata.yaml", "--top-level-division=chapter",
        "--reference-doc=word/build/reference.docx",
        "--lua-filter=word/build/refs.lua", "--citeproc",
        "--bibliography=config/references.bib", "--csl=word/apa.csl", "--resource-path=.",
    ], check=True)
    print("adding front matter, page numbers and landscape pages ...")
    frontmatter.finish(BUILD / "body.docx", out, landscape, right_cols)
    if args.revisi:
        mark_revisions(out)
    print(f"done: {out}")


if __name__ == "__main__":
    main()
