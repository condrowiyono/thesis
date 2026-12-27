# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A thesis-writing workspace for a Karya Akhir (master's final project) at MTI Fasilkom Universitas
Indonesia. The manuscript is in Indonesian; conversation with the author is in plain, baku Indonesian.
There is no application code: the "product" is the LaTeX manuscript in `karya-akhir/` plus the
reference library and SLR data that feed it.

The workspace has three parts that govern all work:

| Part | File | Role |
|---|---|---|
| Rules | this file, `.claude/agents/`, `.claude/skills/` | How to work: commands, conventions, who writes what |
| Decisions | `DECISIONS.md` | What the study is: case, problem chain, PP, propositions, data, decision rule, interviews, SLR, terms. The only source; confirmed decisions only, no history |
| Gates | `karya-akhir/gates/` | Checks every revision must pass: telusur, konsistensi, keselarasan |

Read `DECISIONS.md` before any work on the manuscript, the method or the data. When the author settles
a new point, change `DECISIONS.md` in place (no dates, no superseded versions) and, for a term or fact the
manuscript must keep, add or change the rule in `karya-akhir/gates/consistency.yaml`.

## Environment and commands

Python is pinned by `.python-version` (pyenv 3.12.15) with a plain venv in `.venv/`:

```sh
python -m venv .venv && .venv/bin/pip install -r requirements.txt
```

VS Code picks up `.venv` directly (see `.vscode/settings.json`). There are no tests or linters.

**Convert a document to Markdown** (Docling, MarkItDown fallback; details in
`.claude/skills/doc-to-markdown/SKILL.md`):

```sh
S=.claude/skills/doc-to-markdown/scripts/convert.py
.venv/bin/python $S references/candidates --out references/md/candidates --no-formulas
.venv/bin/python $S --refresh references/md/classified   # re-apply cleanup only, seconds
```

Use `--no-formulas` for papers that are not equation-heavy (12 s/page with formulas vs 0.7 s/page
without). Name source PDFs `Author et al. - YYYY - Title.pdf` (two authors: `A and B - YYYY - …`,
one author: `A - YYYY - …`); the Markdown inherits the name and gets YAML front matter.

**Build the manuscript** (no local TeX; uses Docker image `texlive/texlive:latest`, so Docker must be running):

```sh
cd karya-akhir && ./build.sh          # -> thesis.pdf
./build.sh clean                      # remove aux files
grep -a -c '^! ' thesis.log           # 0 = no errors
grep -a 'Overfull' thesis.log         # table/figure width problems
grep -iE 'WARN|ERROR' thesis.blg      # biber (bibliography) problems
```

**Revision copy** (seminar-hasil revisions): changed sentences are wrapped in `\rev{R-xx}{…}` and new blocks marked
with `\revtanda{R-xx}` (macros in `thesis.tex`; `\rev` holds one sentence, never a `\label`, an environment or a
blank line). `./build.sh revisi` gives `thesis-revisi.pdf` with yellow highlight; `build_docx.py --revisi` gives
`thesis-revisi.docx` with highlight and one Word comment per change. The normal build prints the same text plain.

A build takes about a minute. Run it in the background or with a long timeout, then read
`thesis.log` rather than streaming output.

**Export to Word** (after a PDF build, whose `.aux`/`.lot`/`.lof` supply every number; Pandoc in Docker;
details in the docstring of `karya-akhir/word/build_docx.py`):

```sh
.venv/bin/python karya-akhir/word/build_docx.py      # -> karya-akhir/thesis.docx (git-ignored)
```

**Run the quality gates** before a revision goes to the pembimbing, in this order, across the whole document
(details in `karya-akhir/gates/README.md`; reports go to `notes/gates/`):

```sh
.venv/bin/python karya-akhir/gates/check_traceability.py   # Gate 1 telusur: every claim traceable to a read source
.venv/bin/python karya-akhir/gates/check_consistency.py    # Gate 2 konsistensi: same object, terms, facts, codes everywhere
.venv/bin/python karya-akhir/gates/check_alignment.py      # Gate 3 keselarasan: Bab 1 -> 2 -> 3 form one chain
```

Gate 3 reads the map in `karya-akhir/gates/alignment.yaml`; add its items as Bab 1–3 are written.

**Edit a manuscript diagram** (Gambar 1.1 analisis akar masalah, Gambar 2.1 kerangka teoretis, Gambar 3.1
alur penelitian and Gambar 3.2 penyusunan rekomendasi are TikZ generated from YAML; never edit the generated `.tex` or swap in an image):

```sh
.venv/bin/python karya-akhir/diagrams/build_diagrams.py kerangka-teoretis --preview   # ~10 s, PNG in diagrams/preview/
```

Spec format and rules: `karya-akhir/diagrams/README.md` and the docstring of `build_diagrams.py`.

**Verify a reference** before adding it to the bibliography: query Crossref
(`https://api.crossref.org/works?query.bibliographic=…`) with a plain User-Agent, or the
Consensus/alphaXiv MCP tools from the `naskah-id` plugin. Never write bibliographic data from
memory; entries in `karya-akhir/config/references.bib` were all Crossref-checked.

## Layout

| Path | Role |
|---|---|
| `DECISIONS.md` | Confirmed decisions of the study |
| `karya-akhir/` | The LaTeX manuscript (copied from `latex-ta-ui/example/`); chapters are a skeleton of sections and labels to be written |
| `karya-akhir/gates/` | The three gates, their rules (`consistency.yaml`) and map (`alignment.yaml`) |
| `karya-akhir/diagrams/` | YAML specs and generator of the manuscript figures |
| `notes/slr-metode/` | SLR protocol, search strings, exports, screening data and results |
| `notes/gates/` | Gate reports (generated) |
| `data/wawancara/` | Interview instruments: readability form, masked transcripts and the masking map `peta-samaran.md` (git-ignored, they hold interviewees' words; coding is manual in ATLAS.ti Web, DECISIONS.md §6), and the traceability workbook for the interview guide (`telusur-literatur-pertanyaan-wawancara.xlsx`, committed, kept by hand, read by Gate 1) |
| `references/classified/` + `references/md/classified/` | The curated papers (PDF git-ignored) and their Markdown (committed, with `_artifacts/` figure folders) |
| `references/candidates/` + `references/md/candidates/` | Papers not yet vetted by the author; keep separate until promoted |
| `guide/` + `guide/md/` | Writing guideline, course slides and example Karya Akhir (`other-works/`); `guide/gaya-other-works.md` summarises their style for Bab 1–3; the skill `gaya-ka-mti` covers all chapters |
| `data/` | Case-study exports: `raw/` and `interim/` git-ignored (personal data), `derived/` pseudonymised; see `data/README.md` |
| `documents/` | Default drop folder and conversion target for ad-hoc documents |
| `latex-ta-ui/` | Git submodule of the upstream `uithesis` class. Never edit it; copy from it |

PDFs and other source documents are git-ignored everywhere; the converted Markdown is what gets
committed. The repository is public: never commit material that names the company or comes from its internal
documents.

## Manuscript conventions (`karya-akhir/`)

- `thesis.tex` only wires things together; metadata, chapter titles and the AI-use declaration
  (`\aiplatform`, `\tujuanai`) live in `config/settings.tex`. Front matter is generated by
  `\makefrontmatter`, so there are no files for cover, pengesahan or orisinalitas pages.
- Chapters are `src/01-body/bab1.tex` … `bab5.tex`, each starting with `\chapter{\babSatu}` etc.
  and `\label{bab:N}`; sections are wrapped in `%----%` separator lines with camelCase labels
  (`sec:modelAnalisis`, `tab:narasumber`, `fig:akarMasalah`, `appendix:wawancara`). Appendices are
  `lampiranBab` environments in `src/99-backMatter/lampiran.tex`; Lampiran 1 is the verbatim transcript of
  the problem-identification interview.
- Markup: `\f{}` for foreign terms (italic), `\bo{}` for bold, `\textcite{}` for narrative and
  `\parencite{}` for parenthetical citations (biblatex APA via biber; "dkk." and "dan" are set in
  `settings.tex`). Bib keys are `authorYYYY`.
- Tables: caption above, `P{x\linewidth}` columns for text, `UIlongtable` when a table may break
  across pages, `UIlandscape` for wide ones. Column widths must leave room for `\tabcolsep`:
  sums of about 0.90 (3 columns), 0.86 (4), 0.92 (2) in portrait and 0.87 for the 6-column
  landscape table, or the build logs overfull boxes.
- Do not reintroduce `\UseRawInputEncoding` from the template: biber writes accented author
  names as UTF-8 and the class's inputenc must decode them.
- Markers: `\todo{…}` is unfilled content that renders in the PDF; `% TODO (isi): …` is a decision the author
  still has to make. Grep for them before claiming a chapter is finished.
- Research decisions, terms and manuscript rules (voice, Bab 2 literature only, no dates or commit claims,
  the rule is never said to be set before the analysis) are in `DECISIONS.md`.
- **Write lugas, jelas, tuntas**: the style rules live in the `penulis-naskah` agent
  (`.claude/agents/penulis-naskah.md`, section "Gaya"): short sentences, plain words, one fact once, confusing
  text deleted or simplified rather than explained. Follow them for every piece of manuscript prose, also when
  writing without the agent. The patterns of the passed MTI Karya Akhir per chapter (Bab 1–5, abstract, title,
  table and figure narration) are in the project skill `gaya-ka-mti` (`.claude/skills/gaya-ka-mti/`), preloaded
  in `penulis-naskah`; invoke it with `naskah-id` when writing without the agent.
- **Always invoke the `naskah-id` skill before writing or editing any manuscript prose** in
  `karya-akhir/` (new paragraphs, rewrites, titles, captions, interview questions), not only when
  asked to proofread. It enforces EYD V and KBBI, must not change numbers, results or citations,
  and does not write bibliographies from memory. Pure LaTeX plumbing (labels, table widths,
  build fixes) does not need it.
- **Model rule.** Indonesian manuscript prose is written by the **Fable** model; everything else
  (LaTeX plumbing, conversions, analysis, literature search) runs on Opus or Sonnet.
  Claude cannot switch the session model, so when the session is not on Fable, delegate the
  writing to the project agent `penulis-naskah` (`.claude/agents/penulis-naskah.md`, `naskah-id`
  preloaded, builds and reports sebelum → sesudah). For a long interactive writing session the user can run
  `/model fable` instead.
- **Interviews** are transcribed and coded by the author by hand; do not offer AI transcription or coding.

## Pending inputs (facts the author will supply later)

Penguji names (cover shows placeholders, `config/settings.tex`).
