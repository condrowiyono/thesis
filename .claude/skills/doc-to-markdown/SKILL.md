---
name: doc-to-markdown
description: Convert reference documents (PDF, PPTX, DOCX) to Markdown for thesis work, using Docling (layout, tables, LaTeX equations, OCR) with MarkItDown as fallback. Use whenever the user asks to read, extract, convert, summarize, or cite a paper, thesis, technical document, or lecture slides, mentions OCR or a scanned document, or drops files into documents/.
---

# Document → Markdown

Sources live in `documents/`; converted Markdown goes to `documents/md/` (figures in
`documents/md/<name>_artifacts/`). Each output starts with YAML front matter
(`title`, `source`, `type`, `pages`, `converter`, `converted`).

**Always convert first, then read the `.md`** — it is cheaper and more faithful than reading the
PDF directly, and later turns can reuse it. If `documents/md/<name>.md` already exists and is
newer than the source, just read it (the script skips up-to-date files anyway).

## Commands

Run from the repo root with the project venv:

```bash
S=.claude/skills/doc-to-markdown/scripts/convert.py

.venv/bin/python $S documents/paper.pdf              # one file
.venv/bin/python $S documents/                       # everything new/changed (recursive)
.venv/bin/python $S documents/scan.pdf --ocr force   # scanned / photographed document
.venv/bin/python $S documents/kuliah.pdf --profile slides   # slide deck exported to PDF
.venv/bin/python $S documents/x.pdf --engine markitdown     # fallback engine
.venv/bin/python $S --refresh documents/md               # re-apply cleanup to existing .md (seconds)
```

Options: `--profile {auto,paper,thesis,slides,technical}`, `--ocr {auto,off,force}`,
`--ocr-engine {auto,ocrmac,rapidocr,tesseract}`, `--lang en,id`, `--formulas/--no-formulas`,
`--no-images`, `--force`, `--out DIR`, `-v`.

Speed (Apple Silicon, models cached): ~0.7 s/page without formula decoding, ~12 s/page with it.
A 15-page paper takes ~3 min with formulas; run anything long in the background.

## What `auto` decides

- **Profile**: `.pptx` → `slides`; PDF with mostly landscape pages → `slides`; PDF > 60 pages →
  `thesis`; otherwise `paper`. Use `--profile technical` for manuals/specs/API docs (adds code-block
  detection).
- **Formulas**: decoded to LaTeX for `paper`/`technical`; skipped for `thesis`/`slides` (they leave
  a `<!-- formula-not-decoded -->` marker). Force either way with `--formulas` / `--no-formulas`.
- **Headings**: Docling flattens PDF section levels, so depth is rebuilt from numbering — title `#`,
  `BAB I`/`Chapter 1`/`IV.`/unnumbered `##`, `3.2` `###`, `3.2.1` `####`. DOCX keeps its own levels.
- **OCR**: if most pages have no text layer (image-only) the PDF is treated as scanned and every
  page is OCR'd; otherwise only embedded images are OCR'd. DOCX/PPTX are never OCR'd.
- **Fallback**: if Docling raises or returns (near-)empty output, MarkItDown is used automatically.
  The `[...]` note printed per file and the `converter` front-matter field say which engine ran.

## Checking the output (by document type)

After converting, skim the Markdown before relying on it:

- **Papers**: title/authors/abstract present; section hierarchy intact; tables are Markdown tables
  with captions nearby; equations appear as LaTeX (`$$...$$`); references section complete
  (needed for citing — check DOI/years when building BibTeX).
- **Theses / skripsi**: chapter hierarchy (BAB I…V / Chapter 1…, subbab 1.1, 1.1.1) maps to
  headings; front matter (abstrak, kata pengantar, daftar isi) is noise and can be skipped when
  summarizing; *daftar pustaka* / bibliography is at the end.
- **DOCX bibliographies**: Docling can silently drop entries from a Word reference list (seen
  2026-11-13: 5 of 36 missing). To check what a .docx cites or lists, read it with python-docx,
  not the Markdown.
- **Technical documents**: code blocks fenced, tables preserved, numbered steps kept as lists.
- **Slides**: one `## Slide N` section per slide separated by `---`; speaker notes (PPTX) appear as
  `> **Speaker notes:**`. Terse bullet text is expected — don't treat it as a conversion error.

If output looks wrong (garbled text, empty sections, tables collapsed into prose, broken reading
order on multi-column pages), re-run with `--engine markitdown --force` into a different `--out`
and compare; keep the better one. Note MarkItDown's PDF text is plain (no tables/equations, and
words can run together on LaTeX-typeset papers) — it is mainly useful for DOCX/PPTX or when Docling
crashes. For garbled text in a PDF that *does* have a text layer
(bad font encoding), use `--ocr force`.

## Troubleshooting

- **First run** downloads Docling models into `~/.cache/docling` / HuggingFace cache — needs network
  and takes a few minutes once.
- **OCR languages**: English first, Indonesian second (`--lang en,id`; order = preference). Engines
  that read one language at a time (RapidOCR) use English.
- **Indonesian OCR with tesseract** needs language data: `brew install tesseract-lang`
  (then `--ocr-engine tesseract`). The default `auto` engine uses Apple Vision (`ocrmac`) on macOS,
  which already reads English + Indonesian; RapidOCR is the cross-platform fallback.
- **One file runs far longer than ~1 min/page** (seen: 50+ min on a fuzzy-AHP paper): the formula
  model is looping. Stop it and convert that file with `--no-formulas`.
- **Cleanup improved after files were converted** (titles, footers, odd glyphs): `--refresh <md dir>`
  re-applies post-processing to existing outputs without re-running Docling.
- **Equation-heavy thesis**: `--formulas` (slow — run in background), or convert only the chapters
  you need from a split PDF.
- MarkItDown does no OCR — for scanned documents always use Docling.
- **`ERROR docling cannot run: ImportError … libssl.3.dylib`** (or another missing `.dylib`): Homebrew
  upgraded/removed a library the pyenv Python was built against. `brew install openssl@3` restores it;
  otherwise rebuild Python (`pyenv install --force <version>`) and recreate `.venv`. The script stops
  on such errors instead of silently falling back to MarkItDown for every file.
