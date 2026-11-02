# Search strings per database (v1, 2026-11-02)

Ready-to-paste queries for the new Bab 2 SLR (plan: `plan.md`). Each strand is written out in full for
each database. Record every run in the **Search log** at the bottom and every syntax change in the
**Pilot log**.

## Concept blocks

The same four blocks are used in every database; only the syntax changes.

| Block | Terms |
|---|---|
| **E** estimation deviation | "effort estimation", "cost estimation", "estimation error", "estimation accuracy", "estimation bias", "effort overrun", "cost overrun", "actual effort" |
| **D** domain | software, "information system(s)" |
| **G** distribution (strand A) | "global software", distributed, offshore, "multi-site", multisite, "time zone", "cross-team", "virtual team(s)", "geographically dispersed" |
| **M** measurement and analysis (strand B) | regression, correlation, "statistical model(s)", "mixed-effects", multilevel, "error measure(s)", "accuracy measure(s)", "bias measure(s)", "estimation bias" |

- **Strand A** = E AND D AND G (team distribution and estimation error/overrun)
- **Strand B** = E AND D AND M (how studies measure and analyse estimate vs actual)
- Filters everywhere: 2021-2026, English, journal articles and conference papers.
- Model-specific jargon ("two-part", "hurdle", "zero-inflated") is left out on purpose: "regression"
  already retrieves those papers, and the printed string in Bab 2 stays free of model jargon.

## Export file names

Save every export in `notes/slr-metode/exports/` as `<database>_<strand>[n].<ext>`:

| Database | Strand A | Strand B | Format |
|---|---|---|---|
| Scopus | `scopus_A.csv` | `scopus_B.csv` | CSV, all fields (abstract + keywords) |
| IEEE Xplore | `ieee_A.csv` | `ieee_B.csv` | CSV |
| ACM DL | `acm_A.bib`, `acm_A2.bib`, `acm_A3.bib` | `acm_B.bib`, `acm_B2.bib`, `acm_B3.bib` | BibTeX |
| ScienceDirect | `sciencedirect_A1.ris` … `sciencedirect_A6.ris` | `sciencedirect_B1.ris` … `sciencedirect_B7.ris` | RIS |
| AIS eLibrary | `aisel_A.ris`, `aisel_A2.ris` | `aisel_B.ris`, `aisel_B2.ris` | RIS (or saved result pages) |

Then run `.venv/bin/python notes/slr-metode/slr.py ingest`.

---

## 1. Scopus (Advanced search)

**Strand A**
```
TITLE-ABS-KEY ( "effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort" ) AND TITLE-ABS-KEY ( software OR "information system*" ) AND TITLE-ABS-KEY ( "global software" OR distributed OR offshore OR "multi-site" OR multisite OR "time zone" OR "cross-team" OR "virtual team*" OR "geographically dispersed" ) AND PUBYEAR > 2020 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND LIMIT-TO ( LANGUAGE , "English" )
```

**Strand B**
```
TITLE-ABS-KEY ( "effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort" ) AND TITLE-ABS-KEY ( software OR "information system*" ) AND TITLE-ABS-KEY ( regression OR correlation OR "statistical model*" OR "mixed-effects" OR multilevel OR "error measure*" OR "accuracy measure*" OR "bias measure*" OR "estimation bias" ) AND PUBYEAR > 2020 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND LIMIT-TO ( LANGUAGE , "English" )
```

Notes:
- No SUBJAREA filter: IS venues are spread over COMP, BUSI and DECI; the IS/SE domain is enforced at
  screening (I2/E3).
- Export: CSV with all fields, including abstract and author keywords.

## 2. IEEE Xplore (Advanced Search → Command Search)

**Strand A**
```
("All Metadata":"effort estimation" OR "All Metadata":"cost estimation" OR "All Metadata":"estimation error" OR "All Metadata":"estimation accuracy" OR "All Metadata":"estimation bias" OR "All Metadata":"effort overrun" OR "All Metadata":"cost overrun" OR "All Metadata":"actual effort") AND ("All Metadata":software OR "All Metadata":"information system*") AND ("All Metadata":"global software" OR "All Metadata":distributed OR "All Metadata":offshore OR "All Metadata":"multi-site" OR "All Metadata":multisite OR "All Metadata":"time zone" OR "All Metadata":"cross-team" OR "All Metadata":"virtual team*" OR "All Metadata":"geographically dispersed")
```

**Strand B**
```
("All Metadata":"effort estimation" OR "All Metadata":"cost estimation" OR "All Metadata":"estimation error" OR "All Metadata":"estimation accuracy" OR "All Metadata":"estimation bias" OR "All Metadata":"effort overrun" OR "All Metadata":"cost overrun" OR "All Metadata":"actual effort") AND ("All Metadata":software OR "All Metadata":"information system*") AND ("All Metadata":regression OR "All Metadata":correlation OR "All Metadata":"statistical model*" OR "All Metadata":"mixed-effects" OR "All Metadata":multilevel OR "All Metadata":"error measure*" OR "All Metadata":"accuracy measure*" OR "All Metadata":"bias measure*" OR "All Metadata":"estimation bias")
```

Notes:
- Filters: Year 2021-2026; Conferences + Journals. Export: CSV.
- "All Metadata" covers title, abstract and index terms (not full text). Record this as a deviation
  from strict title/abstract/keywords.
- If IEEE rejects the query for too many terms or wildcards (check), remove the `*` and use
  "information systems" and "virtual teams" as separate phrases, or split block G into two queries.

## 3. ACM Digital Library (Advanced Search, query box)

**Strand A**
```
Abstract:("effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort") AND Abstract:(software OR "information system" OR "information systems") AND Abstract:("global software" OR distributed OR offshore OR "multi-site" OR multisite OR "time zone" OR "cross-team" OR "virtual team" OR "geographically dispersed")
```

**Strand B**
```
Abstract:("effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort") AND Abstract:(software OR "information system" OR "information systems") AND Abstract:(regression OR correlation OR "statistical model" OR "mixed-effects" OR multilevel OR "error measure" OR "accuracy measure" OR "bias measure" OR "estimation bias")
```

Notes:
- Run each query three times: with `Abstract:`, then with every `Abstract:` replaced by `Title:`, then
  by `Keyword:`. Export each run (`acm_A.bib`, `acm_A2.bib`, `acm_A3.bib`; same for B); the pipeline
  unions and deduplicates them. ACM may accept all three fields in one query (check).
- Filters: 2021-2026; Research Article; "ACM Full-Text Collection" (avoids duplicate IEEE/Elsevier
  records from the ACM Guide). Export: BibTeX.

## 4. ScienceDirect (Advanced Search → Show all fields → "Title, abstract or keywords")

Leave "Find articles with these terms" empty (that box searches full text). ScienceDirect limits
Boolean connectors per field and rejected the first, longer split (v1, 7 connectors each, with hyphens).
v2 keeps every query at 6 connectors or fewer and avoids hyphens: ScienceDirect ignores punctuation,
so "multi site" matches "multi-site" and "mixed effects" matches "mixed-effects". No wildcards (it
stems plurals itself). Paste only the text after the label.

**Strand A** (6 queries)
```
A1: ("effort estimation" OR "cost estimation") AND ("global software" OR distributed OR offshore)
A2: ("effort estimation" OR "cost estimation") AND ("multi site" OR "time zone" OR "virtual team")
A3: ("estimation error" OR overrun) AND software AND ("global software" OR distributed OR offshore)
A4: ("estimation error" OR overrun) AND software AND ("multi site" OR "time zone" OR "virtual team")
A5: ("estimation accuracy" OR "estimation bias" OR "actual effort") AND (distributed OR "global software" OR "multi site")
A6: ("effort estimation" OR "estimation error" OR overrun) AND "information system" AND (distributed OR offshore OR "virtual team")
```

**Strand B** (7 queries)
```
B1: ("effort estimation" OR "cost estimation") AND software AND (regression OR "statistical model")
B2: ("effort estimation" OR "cost estimation") AND software AND (correlation OR multilevel OR "mixed effects")
B3: ("estimation error" OR overrun) AND software AND (regression OR correlation OR "statistical model")
B4: ("estimation accuracy" OR "estimation bias" OR "actual effort") AND software AND (regression OR correlation)
B5: ("effort estimation" OR "estimation error") AND software AND ("error measure" OR "accuracy measure" OR "bias measure")
B6: "estimation bias" AND software
B7: ("effort estimation" OR "estimation error" OR overrun) AND "information system" AND (regression OR correlation)
```

Notes:
- Year(s): `2021-2026`. On the results page tick Article type → Research articles (plus conference
  papers/proceedings if listed; not reviews). Subject area filter: Computer Science, Decision Sciences,
  Business, because A1, A2 and A5 have no "software" block.
- Export: 100 results per page → select all → Export → Export citation to RIS. One file per query
  (`sciencedirect_A1.ris` … `sciencedirect_A6.ris`, `sciencedirect_B1.ris` … `sciencedirect_B7.ris`);
  more than 100 results → `sciencedirect_A1_p2.ris` etc.
- Adaptation recorded: E is split into pairs; "effort overrun"/"cost overrun" are covered by
  `overrun`; the domain block is dropped from A1, A2 and A5 (where the E terms are already
  software-specific) and enforced by the subject filter and at screening.
- Quasi-gold check (local, titles + abstracts): Iqbal 2022 and Khan 2021 via A1; Tawosi 2022 via B2;
  Jørgensen 2022 and 2025 via B5; Jørgensen 2023 via B6.

## 5. AIS eLibrary (aisel.aisnet.org → Advanced Search)

**Strand A**
```
abstract:("effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort") AND abstract:(distributed OR offshore OR "global software" OR "multi-site" OR "time zone" OR "cross-team" OR "virtual team" OR "geographically dispersed")
```

**Strand B**
```
abstract:("effort estimation" OR "cost estimation" OR "estimation error" OR "estimation accuracy" OR "estimation bias" OR "effort overrun" OR "cost overrun" OR "actual effort") AND abstract:(regression OR correlation OR "statistical model" OR multilevel OR "error measure" OR "accuracy measure" OR "bias measure" OR "estimation bias")
```

Notes:
- Run each again with every `abstract:` replaced by `title:` (`aisel_A2.ris`, `aisel_B2.ris`).
- Date filter 2021-2026. Block D is left out: everything in AIS eLibrary is IS.
- If there is no RIS export for result lists (check), save the result pages; Claude builds the records.

---

## Search log

One row per query run. Fill in during the search.

| Date | Database | Query | Field / variant | Hits | Export file | Notes |
|---|---|---|---|---|---|---|
| | Scopus | A | TITLE-ABS-KEY | | scopus_A.csv | |
| | Scopus | B | TITLE-ABS-KEY | | scopus_B.csv | |
| | IEEE Xplore | A | All Metadata | | ieee_A.csv | |
| | IEEE Xplore | B | All Metadata | | ieee_B.csv | |
| | ACM DL | A | Abstract | | acm_A.bib | |
| | ACM DL | A | Title | | acm_A2.bib | |
| | ACM DL | A | Keyword | | acm_A3.bib | |
| | ACM DL | B | Abstract | | acm_B.bib | |
| | ACM DL | B | Title | | acm_B2.bib | |
| | ACM DL | B | Keyword | | acm_B3.bib | |
| | ScienceDirect | A1 | TAK | | sciencedirect_A1.ris | |
| | ScienceDirect | A2 | TAK | | sciencedirect_A2.ris | |
| | ScienceDirect | A3 | TAK | | sciencedirect_A3.ris | |
| | ScienceDirect | A4 | TAK | | sciencedirect_A4.ris | |
| | ScienceDirect | A5 | TAK | | sciencedirect_A5.ris | |
| | ScienceDirect | A6 | TAK | | sciencedirect_A6.ris | |
| | ScienceDirect | B1 | TAK | | sciencedirect_B1.ris | |
| | ScienceDirect | B2 | TAK | | sciencedirect_B2.ris | |
| | ScienceDirect | B3 | TAK | | sciencedirect_B3.ris | |
| | ScienceDirect | B4 | TAK | | sciencedirect_B4.ris | |
| | ScienceDirect | B5 | TAK | | sciencedirect_B5.ris | |
| | ScienceDirect | B6 | TAK | | sciencedirect_B6.ris | |
| | ScienceDirect | B7 | TAK | | sciencedirect_B7.ris | |
| | AIS eLibrary | A | abstract | | aisel_A.ris | |
| | AIS eLibrary | A | title | | aisel_A2.ris | |
| | AIS eLibrary | B | abstract | | aisel_B.ris | |
| | AIS eLibrary | B | title | | aisel_B2.ris | |
| 2026-11-02 | Semantic Scholar (supplementary, bulk API) | A | title + abstract | 94 | semanticscholar_A.csv | run by Claude; no key needed |
| 2026-11-02 | Semantic Scholar (supplementary, bulk API) | B | title + abstract | 388 | semanticscholar_B.csv | run by Claude; 58 records without abstract |

Semantic Scholar is not one of the five protocol databases. It was run because it is the only index
reachable without a login or API key (Scopus, IEEE, ACM and ScienceDirect need institutional access;
AIS eLibrary returned 403 to automated requests). Status (author to decide): sixth source, or
pilot/supplement only. Query used (its Boolean syntax: `+` AND, `|` OR):

```
A: (E) + (software | "information system" | "information systems") + ("global software" | distributed | offshore | "multi-site" | multisite | "time zone" | "cross-team" | "virtual team" | "virtual teams" | "geographically dispersed")
B: (E) + (software | "information system" | "information systems") + (regression | correlation | "statistical model" | "statistical models" | "mixed-effects" | multilevel | "error measure" | "error measures" | "accuracy measure" | "accuracy measures" | "bias measure" | "bias measures" | "estimation bias")
E = ("effort estimation" | "cost estimation" | "estimation error" | "estimation accuracy" | "estimation bias" | "effort overrun" | "cost overrun" | "actual effort"); year filter 2021-2026
```

## Pilot log

| Date | Database | Strand | Hits | Quasi-gold found | Change made |
|---|---|---|---|---|---|
| 2026-11-02 | local Boolean check on titles + abstracts (APIs) | A | n/a | 2/2 (Iqbal 2022, Khan 2021) | none |
| 2026-11-02 | local Boolean check on titles + abstracts (APIs) | B | n/a | 0/4 with the first M block | Jørgensen 2022 and 2023 (measure papers) and Tawosi 2022 (correlation) missed |
| 2026-11-02 | same | B | n/a | 4/4 after the change | added correlation, "error/accuracy/bias measure(s)" and "estimation bias" to M |
| 2026-11-02 | ScienceDirect | A and B | n/a | n/a | v1 split (7 connectors, hyphens) rejected: "Use fewer boolean connectors (max 8 per field)"; v2 split into 13 queries of at most 6 connectors, no hyphens |
| 2026-11-02 | Semantic Scholar | A and B | 94 / 388 | 6/6 (A 2/2, B 4/4) | none |
| 2026-11-02 | OpenAlex proxy | B | 448 (first M block) | not reliable | OpenAlex free tier rate-limited (429); counts not used |

**Quasi-gold standard** after the pilot:
- Strand A: Iqbal 2022 (EASE, 10.1145/3530019.3531331); Khan et al. 2021 (IEEE Access,
  10.1109/access.2021.3055858).
- Strand B: Jørgensen 2022 (IST, 10.1016/j.infsof.2021.106784); Jørgensen 2023 (IST,
  10.1016/j.infsof.2023.107157); Jørgensen 2025 (WSESE, 10.1109/wsese66602.2025.00007);
  Tawosi et al. 2022 (ESEM, 10.1145/3544902.3546238).
- Removed: Rosa et al. 2022 (prediction models, exclusion E2, not a true inclusion); Delise 2023
  (IJPM, project management, outside IS/SE).
- Jørgensen 2022/2023 had no abstract in the open APIs and were checked on title only. The Scopus run
  confirms them: check that both appear in `scopus_B.csv`.

## Post-search check on title, abstract and keywords (2026-11-02)

After export, every record is checked against the full strand string (E AND D AND G, or E AND D AND M;
for AIS eLibrary E AND G or E AND M) on **title, abstract and author keywords only**, implemented in
`slr.py` (`strands_matched`). Each record is assigned to every strand whose string it meets.

Why: the databases did not all search the same fields. IEEE "All Metadata" also matches index terms and
venue names; the ScienceDirect split drops the domain block in A1, A2 and A5; AIS eLibrary ignored the
Boolean query. The calibration batch drawn before this check (50 records) contained no candidate at all:
the assistant screener excluded 37 as off-domain (radar, batteries, power systems, clinical). That
batch was discarded (`blind/ta_calib0_AI_discarded.csv`) and redrawn after the check.

Effect: 5,655 exported → 4,390 removed by the check (aisel 3,421, ieee 606, sciencedirect 282,
semanticscholar 61, acm 12, scopus 8) → 73 outside 2021-2026 → 526 duplicates → **719 unique records**.
All six quasi-gold papers survive. Raw exports are untouched, so the check can be switched off.

## AIS eLibrary and ACM exports kept as is (author decision, 2026-11-02)

The author confirmed both exports were run as intended and will not be re-run. What the data show,
reported as-is in the method section:
- **AIS eLibrary:** 3,424 exported records (a.txt 426, b.txt 2,998); 3 meet the full string on
  title/abstract/keywords; after the year check and deduplication none is unique. AIS therefore adds
  no record beyond Scopus and Semantic Scholar. Report as: searched; the engine's handling of
  nested Boolean terms returned a broad list, filtered on title/abstract/keywords.
- **ACM DL:** 82 exported records, 63 before 2021 (removed), 9 remain after the check. Iqbal 2022
  (EASE, an ACM paper whose abstract meets strand A) is not in the ACM export but is retrieved via
  Scopus and Semantic Scholar. Report as: ACM coverage complemented by Scopus, which indexes ACM
  proceedings.
