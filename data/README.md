# Case-study data

Quantitative strand of the Karya Akhir: PMP/Jira exports from the case-study company (XYZ in the
manuscript).

| Path | Committed | Contents |
|---|---|---|
| `raw/` | no | Original exports, never modified. Copied on 2026-10-26 from the earlier workspace (`../thessis/data/raw`, exports dated Jul 2026); the stale `effort_discrepancy_analysis.ipynb` copies were left behind |
| `MANIFEST.sha256` | yes | SHA-256 of every file in `raw/`; check with `cd data && shasum -a 256 -c MANIFEST.sha256` |
| `interim/` | no | Tables written by notebooks 01–03; still hold names, e-mails, project names and Jira keys. `pseudonim.csv` maps the random codes back |
| `derived/` | yes | Pseudonymised analysis datasets (no names, e-mails, project names or Jira keys) |

`raw/` holds `pmp_okr_data/<team_id>_<team>/<quarter>/okr_projects{,_jira}.csv` (19 teams, 2024Q3–2026Q3),
`membership/memberships.csv` (people, team and site) and `leadtime/` (issue lifecycle dates, monthly team
roll-up).

Pipeline (rewritten from the proposal's method on 2026-11-21; the earlier notebooks are in git history at
commit `039deac`). Run in order from the repo root:

```sh
for nb in notebooks/0*.ipynb; do .venv/bin/jupyter nbconvert --to notebook --execute --inplace "$nb"; done
```

| Notebook | Proposal | Writes |
|---|---|---|
| `01-penggabungan-ekspor` | Subbab 3.4.1 Studi Dokumen | `interim/proyek`, `epic`, `assignee`, `orang` (parquet) |
| `02-pencocokan-situs` | Subbab 3.4.2 Indikator Komposisi | `interim/pencocokan`, `proyek_assignee`, `komposisi` (parquet) |
| `03-seleksi-sampel` | Subbab 3.4.3 Kriteria Inklusi S1–S5; penyamaran | `derived/inclusion_flow.csv`, `analysis_dataset.csv`, `codebook.md`; `interim/seleksi.parquet`, `pseudonim.csv` |
| `04-deskripsi-sampel` | Lampiran Ringkasan Effort per Triwulan | `derived/tables/04-*.csv` |
| `05-korelasi-konsistensi` | Subbab 3.5 (sampel pembanding >= 2 assignee; P1, P2 per tim; arah per tim; kelas ukuran dan jumlah orang; jenis estimasi; aturan keputusan, `notes/rework/decision-rule-11.md`) | `derived/tables/05-*.csv`; `derived/figures/05-*.png`, disalin ke `karya-akhir/assets/pics/gambar-4-{1,2}-*.png` |
| `06-ringkasan-wawancara` | Tahap 9: ringkasan temuan untuk wawancara konfirmasi (rule 11: comparison sample >= 2 assignees, numbers from notebook 05; descriptive extras: people-count classes, QA not scheduled, 2024 vs 2025, no tests) | `derived/tables/06-ringkasan-wawancara.json`, `derived/figures/06-*-{id,en}.png` |

`notebooks/umum.py` holds the shared paths, Indonesian number format and Wilson interval. Every number printed
in the proposal is checked with an `assert`; the one exception is the 85,4% Epic-schedule figure in the
Lampiran, which the stated definition does not reproduce (the notebook gives 88,2%, see notebook 04).
`leadtime/` is not used. `derived/figures/teks-gambar.json` and `keterangan-gambar.md` are the Bab 4 figure
texts read by the consistency gate. The interview handout built from notebook 06 lives in
`karya-akhir/ringkasan-wawancara/` (`build.sh` makes the PDF and DOCX, Indonesian and English; `buat_lampiran.py`
adds the K1–K12 interview form, read from the ten-question guide in
`notes/rework/susun-ulang-pertanyaan-konfirmasi.md`, and an appendix with every table in `derived/`).

Anything committed here must show counts and team IDs only, never personal or project identifiers.
