# Case-study data

Quantitative strand of the Karya Akhir: PMP/Jira exports from the case-study company (XYZ in the
manuscript).

| Path | Committed | Contents |
|---|---|---|
| `raw/` | no | Original exports, never modified. Copied on 2026-10-26 from the earlier workspace (`../thessis/data/raw`, exports dated Jul 2026); the stale `effort_discrepancy_analysis.ipynb` copies were left behind |
| `MANIFEST.sha256` | yes | SHA-256 of every file in `raw/`; check with `cd data && shasum -a 256 -c MANIFEST.sha256` |
| `interim/` | no | Normalised tables written by `notebooks/01-ingest.ipynb` and later notebooks; still hold names, e-mails, project names and Jira keys |
| `derived/` | yes | Pseudonymised analysis datasets (no names, e-mails, project names or Jira keys) |

`raw/` holds `pmp_okr_data/<team_id>_<team>/<quarter>/okr_projects{,_jira}.csv` (19 teams, 2024Q3–2026Q3),
`membership/memberships.csv` (people, team and site) and `leadtime/` (issue lifecycle dates, monthly team
roll-up).

Pipeline, run in order from the repo root (`.venv/bin/jupyter nbconvert --to notebook --execute --inplace
notebooks/<nb>.ipynb`): `01-ingest` → `02-assignee-site-matching` → `03-inclusion-criteria` →
`04-analysis-dataset` → `05-descriptive` → `06-two-part-model` → `07-robustness` → `08-multiverse`.
`08-multiverse` is a post-hoc robustness description after Cassee and Feldt (2026): 432 analysis paths × 4 claims,
outcome classes and specification curves (`derived/tables/08-multiverse-*.csv`); it does not change the 07 verdicts.
`03b-data-overview` sits between 03 and 04 but is not a step: it reads `interim/` after 03 and draws dashboards
of the whole export and its metadata (completeness, pipeline stage, effort, Epics, people and sites, lead time,
sample vs excluded). It writes nothing; rerun it after 01–03 change.

`derived/inclusion_flow.csv` is the sample-selection flow (counts per criterion) for the method chapter;
`derived/tables/` holds model results (06 onward); `derived/figures/` the figures, whose Indonesian labels,
captions and descriptions live in `figures/teks-gambar.json` and `figures/keterangan-gambar.md` (written with
naskah-id). Shared chart style: `notebooks/figstyle.py`.

Notebook outputs are committed, so they must show counts and team IDs only, never personal or project
identifiers.
