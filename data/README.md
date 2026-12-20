# Case-study data

Quantitative strand of the Karya Akhir: PMP/Jira exports from the case-study company (XYZ in the
manuscript). What the data are used for, the inclusion criteria and the decision rule are in `DECISIONS.md`.

| Path | Committed | Contents |
|---|---|---|
| `raw/` | no | Original export (4 December 2026), never modified |
| `MANIFEST.sha256` | yes | SHA-256 of every file in `raw/`; check with `cd data && shasum -a 256 -c MANIFEST.sha256` |
| `build_interim.py` | yes | Builds the working tables in `interim/` from `raw/` (stages and rules in its docstring) |
| `build_replikasi.py` | yes | Writes the pseudonymised datasets of the replication repository (`Dataset/` there) from the data-preparation cells of `notebooks/02-hasil-bab4.ipynb`; codes and numbers only |
| `interim/` | no | Working tables that still hold names, e-mails, project names or Jira keys |
| `wawancara/` | no, except the traceability workbook | Interview instruments and working files: the readability form `borang-uji-keterbacaan.docx`, the manual coding workbook `pengodean-wawancara.xlsx` (holds verbatim quotes), the transcripts, and the literature traceability workbook `telusur-literatur-pertanyaan-wawancara.xlsx` (committed, read by Gate 1) |
| `derived/` | yes | Pseudonymised analysis datasets only (random team and project codes; no names, e-mails, project names or Jira keys) |

`raw/export-20261204/` holds the pristine export, all cycles 2024/Q3–2027/Q1:

| File | Contents |
|---|---|
| `1_okr_epic.csv` | One row per project × *Epic*: record status, *Epic* status, assignee e-mails, effort fields, estimate columns per role |
| `1b_okr_estimate_long.csv` | The estimates in long format, with role and type (TECH/BUSINESS) |
| `1c_okr_estimate_history.csv` | Changes to the estimates, recorded from 5 August 2025 |
| `2_membership.csv` | People, team, site and `is_active` |
| `meta.txt` | Export time |

The export has no project workflow status, no original cycle for carried-over projects, and almost no assignees
before 2025/Q4. `raw/status-pmp-20261204/1_status_pmp.csv` holds the current PMP project status of the 2,730 projects
with an estimate and a realisasi (queried December 2026). The status of other projects and the missing assignees come
from the July 2026 export, kept only as `interim/pivot_ekspor_lama.csv` (built by `build_interim.py pivot`).
`raw/jira-20261204/` holds the Jira pull for the 4,108 *Epic*s of those projects: the *Epic* changelog (status, Total and
Estimate effort fields, Dev/QA dates), the child issues and the status changelog of every *Task*; `build_interim.py jira`
turns it into `interim/jira_epic.csv` (one row per *Epic*: the three time proxies of Tawosi et al. 2022 summed over its
*Task*s, the *Epic* span, and whether realisasi changed after development started). `raw/jira-uji-coba/` holds the earlier pilot (60 *Epic*s of one team) and is not read by any script. The main working table is
`interim/okr_epic_2024Q3_2026Q2.csv`; `interim/status_belum_ada.csv` lists the projects whose status is still to
be queried.

The code map from random codes back to real identities stays outside the repository.
