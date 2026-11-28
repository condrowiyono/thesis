# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A thesis-writing workspace for a Karya Akhir (master's final project) at MTI Fasilkom Universitas
Indonesia. The manuscript is in Indonesian; conversation with the author is usually in English.
There is no application code: the "product" is the LaTeX manuscript in `karya-akhir/` plus the
reference library and notes that feed it.

Research framing (confirmed by the author, 2026-10-26): a mixed-methods case study at a
digital-wallet company, anonymised as **XYZ** in the manuscript (keep it anonymised). Teams are
spread over Indonesia, Singapore and Shenzhen (one-hour time-zone gap) under a hybrid,
non-Scrum process. Quantitative strand: Jira/PMP export of estimated vs actual effort per OKR
project, analysed as in the included SLR studies: korelasi estimasi–realisasi (Spearman per team,
Tawosi 2022; within-team Wilcoxon, Ahmed 2026) and konsistensi estimasi including its direction
(median actual/estimate per team against the ideal line, Tawosi 2022 and Jørgensen 2023; cross-site vs
single-site within team, Wilcoxon adapted from Ahmed 2026). The only decision rule is `notes/rework/decision-rule-11.md`
(comparison on projects with >= 2 assignees, team as the single test unit as in Tawosi, no project-level test, no log),
implemented by notebooks 05 and 06 and the interview summary (`karya-akhir/ringkasan-wawancara/buat_lampiran.py`);
earlier rules were deleted (author, 2026-11-28), and the manuscript must not claim the rule was set before the analysis.
Qualitative strand: confirmation interviews with a
Tech Lead, Senior Engineer, Project Manager and Product Manager. The proposal was
submitted to the penguji and is treated as final (author, 2026-11-21); sidang targeted for December 2026.
Bab 2 is being rebuilt around a new SLR (2021–2026, IS/SE only); plan in `notes/slr-metode/plan.md`.

## Environment and commands

Python is pinned by `.python-version` (pyenv 3.12.15) with a plain venv in `.venv/`:

```sh
python -m venv .venv && .venv/bin/pip install -r requirements.txt
```

No kernelspec is registered; VS Code picks up `.venv` directly (see `.vscode/settings.json`).
There are no tests or linters.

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

**Build the manuscript** (no local TeX; uses Docker image `texlive/texlive:latest`):

```sh
cd karya-akhir && ./build.sh          # -> thesis.pdf
./build.sh clean                      # remove aux files
grep -a -c '^! ' thesis.log           # 0 = no errors
grep -a 'Overfull' thesis.log         # table/figure width problems
grep -iE 'WARN|ERROR' thesis.blg      # biber (bibliography) problems
```

A build takes about a minute. Run it in the background or with a long timeout, then read
`thesis.log` rather than streaming output.

**Export to Word** (after a PDF build, whose `.aux`/`.lot`/`.lof` supply every number; Pandoc in Docker;
details in the docstring of `karya-akhir/word/build_docx.py`):

```sh
.venv/bin/python karya-akhir/word/build_docx.py      # -> karya-akhir/thesis.docx (git-ignored)
```

**Run the quality gates** before a revision goes to the pembimbing (both cover the whole document; details in
`karya-akhir/gates/README.md`):

```sh
.venv/bin/python karya-akhir/gates/check_traceability.py   # Gate 1 telusur: every claim traceable to a read source
.venv/bin/python karya-akhir/gates/check_consistency.py    # Gate 2 konsistensi: same object, terms, facts, codes everywhere
```

When the author settles a term or fact, add it to `karya-akhir/gates/consistency.yaml` with the reason.

**Edit a manuscript diagram** (Gambar 1.1 mindmap, Gambar 2.1 kerangka teoretis and Gambar 3.1 alur penelitian
are TikZ generated from YAML; never edit the generated `.tex` or swap in an image):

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
| `references/classified/` + `references/md/classified/` | The curated papers (66 as of 2026-10-28; PDF git-ignored) and their Markdown (committed, with `_artifacts/` figure folders) |
| `references/candidates/` + `references/md/candidates/` | Papers found later and not yet vetted by the author; keep separate until promoted |
| `guide/` + `guide/md/` | Writing guideline, course slides and five example Karya Akhir ("other-works"); use these for house-style questions |
| `notes/literature/` | Per-paper notes by cluster (A task allocation, B GSD/PM, C teams/culture, D context, E candidate estimation papers), each ending in a group synthesis |
| `notes/comparison/` | Proposal vs example theses |
| `notes/traceability/` | Literature traceability workbook for the interview guide (Tabel 3.15): question → reference → claim → quoted evidence with page |
| `notes/gates/` | Dated reports of the two quality gates (telusur, konsistensi) |
| `karya-akhir/` | The LaTeX manuscript (copied from `latex-ta-ui/example/`) |
| `karya-akhir/ringkasan-wawancara/` | Lay summary of the findings for the confirmation interviews (id + en) with the K1–K10 interview form and a data appendix generated by `buat_lampiran.py`, plus the Tahap 8 readability-test form (`uji-keterbacaan-{id,en}.tex`, reusing `isi-ringkasan-*.tex`) and the K1–K10 question list with references (`daftar-pertanyaan-{id,en}.tex`, biblatex from `config/references.bib`); questions K1–K10 come from `notes/rework/susun-ulang-pertanyaan-konfirmasi.md` (evidence in `matriks-sumber-pertanyaan.md`), standalone LaTeX; `./build.sh` → PDF and DOCX (git-ignored) |
| `latex-ta-ui/` | Git submodule of the upstream `uithesis` class. Never edit it; copy from it |
| `documents/` | Default drop folder and conversion target for ad-hoc documents |
| `data/` | Case-study exports: `raw/` and `interim/` git-ignored (personal data), `derived/` pseudonymised; see `data/README.md` |
| `notebooks/` | Quantitative pipeline rewritten from the proposal's method (2026-11-21): `01-penggabungan-ekspor` → `02-pencocokan-situs` → `03-seleksi-sampel` → `04-deskripsi-sampel` → `05-korelasi-konsistensi` → `06-ringkasan-wawancara`, helpers in `umum.py`; order and outputs in `data/README.md`. Older notebooks are in git history (commit `039deac`) |

PDFs and other source documents are git-ignored everywhere; the converted Markdown is what gets
committed.

## Manuscript conventions (`karya-akhir/`)

- `thesis.tex` only wires things together; metadata, chapter titles and the AI-use declaration
  (`\aiplatform`, `\tujuanai`) live in `config/settings.tex`. Front matter is generated by
  `\makefrontmatter`, so there are no files for cover, pengesahan or orisinalitas pages.
- Chapters are `src/01-body/bab1.tex` … `bab5.tex`, each starting with `\chapter{\babSatu}` etc.
  and `\label{bab:N}`; sections are wrapped in `%----%` separator lines with camelCase labels
  (`sec:modelAnalisis`, `tab:narasumber`, `fig:akarMasalah`, `appendix:wawancara`).
- Markup: `\f{}` for foreign terms (italic), `\bo{}` for bold, `\textcite{}` for narrative and
  `\parencite{}` for parenthetical citations (biblatex APA via biber; "dkk." and "dan" are set in
  `settings.tex`). Bib keys are `authorYYYY`.
- Tables: caption above, `P{x\linewidth}` columns for text, `UIlongtable` when a table may break
  across pages, `UIlandscape` for wide ones. Column widths must leave room for `\tabcolsep`:
  sums of about 0.90 (3 columns), 0.86 (4), 0.92 (2) in portrait and 0.87 for the 6-column
  landscape table, or the build logs overfull boxes.
- Do not reintroduce `\UseRawInputEncoding` from the template: biber writes accented author
  names as UTF-8 and the class's inputenc must decode them.
- Markers: `\todo{…}` is unfilled content that renders in the PDF; `% TODO (konversi): …` notes
  an oddity carried over from the original DOCX; `% TODO (isi): …` is a decision the author
  still has to make; `% TODO (revisi): …` is a decision already made whose prose has not been
  rewritten yet (each names the decision and the notebook to cite). Grep for them before claiming
  a chapter is finished.
- Terminology already decided with the author: "*effort* tambahan" (not "tidak terestimasi";
  the longer "di luar estimasi awal" was dropped everywhere, title included, on 2026-10-28; its meaning, the part
  of actual effort above the initial estimate, is stated in the definitions in Bab 1, Subbab 2.4 and 3.2.2); effort unit is orang-hari, glossed once as *man-day* in Subbab 3.2.2;
  "lintas situs" for cross-site; keep *effort* / *effort estimation* as italic English terms;
  Global Software Development is rendered "pengembangan perangkat lunak global".
  Since 2026-11-12 (author, option B, following Tawosi 2022 exactly): two properties of the estimate,
  "korelasi estimasi–realisasi" (Tawosi RQ2) and "konsistensi estimasi" (Tawosi RQ3); the direction of
  misestimation (estimate too low or too high) is read inside konsistensi, as Tawosi did, and is measured
  relative to the estimate following Jørgensen 2023; *effort* tambahan is realisasi above the estimate.
  P1 = korelasi, P2 = konsistensi; tests and thresholds are unchanged from the 2026-11-03 rule (no disclosure
  sentence in the manuscript, author's call). Retired: "keselarasan", "tiga sifat estimasi", "bias estimasi"
  as a construct (the word "bias" stays for Jørgensen's bias measures), "kemunculan dan besaran", two-part
  jargon.
  Roles at XYZ (2026-11-03), one term each, italic English titles: *Tech Lead* (= "Dev lead" in the process
  documentation; never "lead pengembang"), *QA Lead*, *Project Manager*, *Product Manager*, *Senior Engineer*.
- **Bab 2 is literature only** (author, 2026-10-28): theory, SLR, previous studies, synthesis and a literature-only
  Kerangka Teoretis (constructs, propositions P1/P2, candidate mechanisms). Case and method material (PMP/Jira, OKR,
  XYZ, assignee, interview codes, model and tests, references to Bab 3–5) belongs in Bab 3 onward; the consistency
  gate enforces it.
- **Write lugas, jelas, tuntas** (author, 2026-11-12): the style rules live in the `penulis-naskah` agent
  (`.claude/agents/penulis-naskah.md`, section "Gaya"): the voice of the MTI UI Karya Akhir in
  `guide/md/other-works/`, short sentences, plain words, one fact once, confusing text deleted or simplified
  rather than explained. Follow them for every piece of manuscript prose, also when writing without the agent.
- **Always invoke the `naskah-id` skill before writing or editing any manuscript prose** in
  `karya-akhir/` (new paragraphs, rewrites, titles, captions, interview questions), not only when
  asked to proofread. It enforces EYD V and KBBI, must not change numbers, results or citations,
  and does not write bibliographies from memory. Pure LaTeX plumbing (labels, table widths,
  build fixes) does not need it.
- **Model rule.** Indonesian manuscript prose is written by the **Fable** model; everything else
  (LaTeX plumbing, conversions, analysis, notes, literature search) runs on Opus or Sonnet.
  Claude cannot switch the session model, so when the session is not on Fable, delegate the
  writing to the project agent `penulis-naskah` (`.claude/agents/penulis-naskah.md`: `model:
  fable`, `naskah-id` preloaded, builds and reports sebelum → sesudah). For a long interactive
  writing session the user can run `/model fable` instead.

## Pending inputs (facts the author will supply later)

Penguji names (cover shows placeholders) and the work sites of interviewees N2, N3 and N4
(Tabel narasumber shows "akan dikonfirmasi"). Fill them in `config/settings.tex` and
`src/01-body/bab3.tex`; nothing else depends on them.
