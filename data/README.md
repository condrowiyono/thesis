# Case-study data

Quantitative strand of the Karya Akhir: PMP/Jira exports from the case-study company (XYZ in the
manuscript).

| Path | Committed | Contents |
|---|---|---|
| `raw/` | no | Original exports, never modified. Copied on 2026-10-26 from the earlier workspace (`../thessis/data/raw`, exports dated Jul 2026); the stale `effort_discrepancy_analysis.ipynb` copies were left behind |
| `MANIFEST.sha256` | yes | SHA-256 of every file in `raw/`; check with `cd data && shasum -a 256 -c MANIFEST.sha256` |
| `interim/` | no | Normalised tables written by the analysis notebooks (removed, see below); still hold names, e-mails, project names and Jira keys |
| `derived/` | yes | Pseudonymised analysis datasets (no names, e-mails, project names or Jira keys) |

`raw/` holds `pmp_okr_data/<team_id>_<team>/<quarter>/okr_projects{,_jira}.csv` (19 teams, 2024Q3–2026Q3),
`membership/memberships.csv` (people, team and site) and `leadtime/` (issue lifecycle dates, monthly team
roll-up).

The analysis notebooks (`notebooks/01-ingest` … `10-korelasi-konsistensi`, with `build_09.py`, `build_10.py`,
`figstyle.py` and `twopart.py`) were removed from the working tree on 2026-11-21, after the proposal was
submitted. They remain in git history: commit `039deac` is the last one that holds all of them. The outputs they
wrote (`interim/`, `derived/`) are kept.

`derived/inclusion_flow.csv` is the sample-selection flow (counts per criterion) for the method chapter;
`derived/tables/` holds model results (06 onward); `derived/figures/` the figures, whose Indonesian labels,
captions and descriptions live in `figures/teks-gambar.json` and `figures/keterangan-gambar.md` (written with
naskah-id).

Anything committed here must show counts and team IDs only, never personal or project identifiers.
