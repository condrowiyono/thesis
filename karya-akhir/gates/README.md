# Quality gates

Two gates every revision of the Karya Akhir passes before it goes to the pembimbing. Both run across the
whole document, not one chapter at a time: title, abstract and keywords, Bab 1–5, the appendix, the
generated figures (`diagrams/*.yaml`) and the Bab 4 figure texts (`data/derived/figures/teks-gambar.json`).

| Gate | Question | Tooling | Report |
|---|---|---|---|
| 1. Telusur (traceability) | Is every claim backed by a source we have actually read, at a page we can show? | `check_traceability.py`, workbook from `traceability/build_workbook.py` | `notes/gates/telusur-<date>.md`, `notes/traceability/*.xlsx` |
| 2. Konsistensi (consistency) | Does the document say the same thing everywhere: same object, same terms, same facts, same codes? | `check_consistency.py` with rules in `consistency.yaml` | `notes/gates/konsistensi-<date>.md` |

Run them in this order (traceability first: a consistent document can still be consistently wrong):

```sh
# repo root
.venv/bin/python karya-akhir/gates/check_traceability.py
.venv/bin/python karya-akhir/gates/check_consistency.py
```

Each exits 1 while an `error` remains (`--no-fail` to just write the report). A revision passes when both
report 0 errors and every remaining warning is explained.

## Gate 1: telusur

- Every cited key exists in `config/references.bib` (biblatex would also fail).
- Every cited key has a full text in `references/md/`; without it the claim cannot be checked (warning; the
  report lists the keys and how often each is cited, so you know which PDFs to fetch first).
- Every reference in the Referensi column of Tabel 3.15 (interview guide) has a row in the traceability
  workbook with a verdict. "Tidak ditemukan" is an error; "Belum dapat diperiksa" a warning.
- The workbook itself (question → reference → claim and line in the chapter → verbatim evidence and printed
  page) is rebuilt with `traceability/build_workbook.py`; the evidence table in that script and
  `traceability/temuan.json` are updated by hand after reading the PDF. Close the `.xlsx` in Excel before
  rebuilding.
- Manual part, not automatable: open the source at the cited page and confirm the claim says what the paper
  says (author, company, numbers, direction, scope). Record the result in the workbook's yellow columns.

## Gate 2: konsistensi

- **Term rules** (`consistency.yaml` → `terms`): one canonical wording per concept, e.g. proyek OKR (not
  tiket) as the unit of analysis, triwulan, kerangka teoretis, effort tambahan di luar estimasi awal, entropi
  situs, proposisi (not hipotesis), Tiongkok, the hybrid non-Scrum process. Add a rule whenever the author
  settles a term; give the reason in `why`.
- **Cross-document checks** (in the script):
  - title ↔ keywords ↔ research questions ↔ tujuan (one tujuan per question, same concepts, the
    relationship always called keterkaitan);
  - unit of analysis and period stated the same way wherever they appear;
  - every N1-xx code cited exists in the Lampiran transcript, every K-code in Tabel 3.15, every
    proposition (P1, P2) in Subbab 2.4;
  - chapter names in the Sistematika match the chapter titles;
  - citations in figure specs are also argued in the chapter text;
  - open `% TODO` markers are counted;
  - chapter scope: Bab 2 is literature only, so it may not reference labels defined in Bab 3–5, and the rules
    `bab2-literatur-kasus` / `bab2-literatur-metode` keep case and method terms (PMP/Jira, OKR, XYZ, assignee,
    interview codes, model and test names) out of Bab 2 and Gambar 2.1.
- Manual part: read the chain judul → rumusan masalah → PP → tujuan → kerangka teoretis (P1, P2) → model
  analisis (Bab 3) → kriteria keputusan → (Bab 4 hasil per proposisi) → kesimpulan per PP (Bab 5); the gate
  report prints the first four links so the read starts from the same text.

## When a gate fails

Fix the manuscript, not the rule. Change a rule only when the author decides a term or fact differently;
record that decision in `why` (and in CLAUDE.md if it is a project-wide convention). Indonesian prose fixes go
through the `naskah-id` skill or the `penulis-naskah` agent.
