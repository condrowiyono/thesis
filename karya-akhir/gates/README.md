# Quality gates

Three gates every revision of the Karya Akhir passes before it goes to the pembimbing. All run across the
whole document, not one chapter at a time: title, abstract and keywords, Bab 1–5, the appendix and the
generated figures (`diagrams/*.yaml`).

| Gate | Question | Tooling | Report |
|---|---|---|---|
| 1. Telusur (traceability) | Is every claim backed by a source we have actually read, at a page we can show? | `check_traceability.py` with the workbook `notes/traceability/telusur-literatur-pertanyaan-wawancara.xlsx` | `notes/gates/telusur-<date>.md` |
| 2. Konsistensi (consistency) | Does the document say the same thing everywhere: same object, same terms, same facts, same codes? | `check_consistency.py` with rules in `consistency.yaml` | `notes/gates/konsistensi-<date>.md` |
| 3. Keselarasan (alignment) | Do Bab 1, 2 and 3 form one chain: every problem resolved by Bab 2 theory and addressed by a Bab 3 method element, every Bab 2 theory used in Bab 3, every method element and probe answering PP1 or PP2? | `check_alignment.py` with the map in `alignment.yaml` | `notes/gates/keselarasan-<date>.md` |

Run them in this order (traceability first: a consistent document can still be consistently wrong; alignment
last, because it reads the chain that the first two have made trustworthy):

```sh
# repo root
.venv/bin/python karya-akhir/gates/check_traceability.py
.venv/bin/python karya-akhir/gates/check_consistency.py
.venv/bin/python karya-akhir/gates/check_alignment.py
```

Each exits 1 while an `error` remains (`--no-fail` to just write the report). A revision passes when all three
report 0 errors and every remaining warning is explained.

## Gate 1: telusur

- Every cited key exists in `config/references.bib` (biblatex would also fail).
- Every cited key has a full text in `references/md/`; without it the claim cannot be checked (warning; the
  report lists the keys and how often each is cited, so you know which PDFs to fetch first).
- Every reference in the Sumber column of the interview-guide table (tab:panduanKonfirmasi) has a row in the traceability
  workbook with a verdict (checked once the table cites references). "Tidak ditemukan" is an error; "Belum dapat diperiksa" a warning.
- The workbook (sheet `Matriks Telusur`, columns Kode, Kunci Bib, Penilaian Claude, Status Uji: question →
  reference → claim and line in the chapter → verbatim evidence and printed page) is kept by hand after reading
  the PDF.
- Manual part, not automatable: open the source at the cited page and confirm the claim says what the paper
  says (author, company, numbers, direction, scope). Record the result in the workbook's yellow columns.

## Gate 2: konsistensi

- **Term rules** (`consistency.yaml` → `terms`): one canonical wording per concept, e.g. proyek OKR (not
  tiket) as the unit of analysis, triwulan, kerangka teoretis, garis ideal, proposisi (not hipotesis),
  Tiongkok, the hybrid non-Scrum process. Add a rule whenever the author
  settles a term; give the reason in `why`.
- **Cross-document checks** (in the script):
  - title ↔ keywords ↔ research questions ↔ tujuan (one tujuan per question, same concepts, the
    relationship always called keterkaitan);
  - unit of analysis and period stated the same way wherever they appear;
  - every N1-xx code cited exists in the Lampiran transcript, every K-code in the interview-guide table (tab:panduanKonfirmasi), every
    proposition (P1, P2) in Subbab 2.4;
  - chapter names in the Sistematika match the chapter titles;
  - citations in figure specs are also argued in the chapter text;
  - open `% TODO` markers are counted;
  - chapter scope: Bab 2 is literature only, so it may not reference labels defined in Bab 3–5, and the rules
    `bab2-literatur-kasus` / `bab2-literatur-metode` keep case and method terms (PMP/Jira, OKR, XYZ, assignee,
    interview codes, model and test names) out of Bab 2 and Gambar 2.1;
  - section scope (`section_scope`): Bab 1 may not `\ref` Subbab 2.2 (Metode Pemilihan Literatur) or anything in it,
    nor cite a key cited there.
- Manual part: read the chain judul → rumusan masalah → PP → tujuan → kerangka teoretis (P1, P2) → model
  analisis (Bab 3) → kriteria keputusan → (Bab 4 hasil per proposisi) → kesimpulan per PP (Bab 5); the gate
  report prints the first four links so the read starts from the same text.

## Gate 3: keselarasan

- **The map** (`alignment.yaml`) lists the items of the chain with an ID: M (problems of Bab 1: rumusan masalah,
  Tabel perumusan masalah, Gambar 1.1 core and branches), PP1/PP2, T (theory and concepts of Bab 2, one per concept
  of each subsection), C (candidate mechanisms), P1/P2, E (method elements of Bab 3) and K (interview probes K1–K9).
  Each item names its label (`where`, optionally narrowed to paragraphs or table rows by `para`), an `anchor` regex
  that must match there, figure anchors (`fig`), its bib `keys` and `terms`, and its links (`pp`, `resolved_by`,
  `uses`, `tests`, `addresses`, `probes`). Its `why` cites the chapter lines that make each link.
- **Checks**: every item exists where the map says and in the right chapter; every M has a PP, a Bab 2 resolver and
  a Bab 3 element or probe; every PP's concepts appear in the PP and its tujuan, and every PP has a problem and a
  method element; P1 and P2 are defined in Subbab 2.4, derived from cited theory and tested by an element that
  names them; every E and K answers a PP; every K row is mapped, probes an E and traces to Bab 2; every Bab 2/3
  subsection and Bab 2 citation belongs to an item; the six synthesised SLR studies belong to a T.
- **"Used in Bab 3" is read from the text**: a T/C counts only when a Bab 3 element that declares it cites one of its
  keys, uses one of its terms or `\ref`s its label. A T/C with no such evidence anywhere in Bab 3 is an error (orphan
  theory); a declared link without evidence is a warning (`E-T-bukti`), and a key Bab 2 presents but Bab 3 never
  cites is a warning (`T-kunci-Bab3`). Keys cited in Bab 1 or Bab 3 that Bab 2 never presents are warnings too
  (`method_keys` lists pure method references that are exempt).
- `--scenario kuantitatif` drops the qualitative strand (`mixed_only` elements and all probes) to show what would be
  left unanswered.
- Not repeated here: canonical terms, codes, P1/P2 definitions as codes, Bab 2 literature-only and figure citations
  are Gate 2. Gate 2's PP ⇄ tujuan check is symmetric on one global concept list; Gate 3 requires each PP's own
  concept list in both.
- Manual part: read each `why` against the chapter lines it cites. When the text changes the chain, update the map
  to what the text now says; never add a link the text does not make, and never edit a chapter to satisfy the map
  without the author.

## When a gate fails

Fix the manuscript, not the rule. Change a rule only when the author decides a term or fact differently;
record the decision in `DECISIONS.md` and the rule's `why`, stated as the current decision without dates or
history. Indonesian prose fixes go
through the `naskah-id` skill or the `penulis-naskah` agent.

## Alat bantu: sorotan rujukan

`sorot_rujukan.py` menyalin `thesis.pdf` ke `thesis-rujukan.pdf` (git-ignored) dan menyorot setiap sitasi:
kuning untuk rujukan tidak langsung (parafrase), hijau untuk rujukan langsung (ada tanda petik atau nomor
halaman). Catatan setiap sorotan memuat jenis rujukan, bentuk sitasi, letaknya di proposal (Bab dan Subbab
bernomor), identitas sumber, dan bagian sumber yang dirujuk beserta halamannya.

Bagian sumber itu berasal dari `references/annotated/`: `extract_citations.py` mendaftar setiap sitasi
(kalimat, Bab/Subbab, halaman), `quotes-*.json` memuat kutipan verbatim dan putusan (didukung/sebagian/tidak
ditemukan) yang dicocokkan dengan membaca PDF sumber, dan `annotate.py` menyorot kutipan itu di salinan PDF
sumber (`references/rujukan-proposal/` → `references/annotated/<kunci> - ….pdf`). Urutan setelah `./build.sh`:

```sh
.venv/bin/python references/annotated/extract_citations.py
.venv/bin/python references/annotated/annotate.py
.venv/bin/python karya-akhir/gates/sorot_rujukan.py
```

Kalimat naskah yang berubah atau sitasi baru belum punya kutipan: annotate.py mendaftarkannya di halaman
indeks PDF sumber sebagai "belum dicocokkan" sampai `quotes-*.json` dilengkapi.
