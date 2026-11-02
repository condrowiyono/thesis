# Instructions for the second reviewer (R2)

Thank you for helping with this systematic literature review. You are **reviewer R2**, the human
reviewer. Two AI agents screen the same records separately; your decisions are the human check, so
they must be your own.

## What you receive

| File | Use |
|---|---|
| `sb_ta_R2.xlsx` | The sheet you fill in: 51 records found by snowballing |
| `screening-guide.md` | The criteria and codes (version 2). Read it fully before you start |
| this file | How to work and how to send the sheet back |

Do not use any other file from the project folder. Other files contain the agents' decisions.

## Rules

1. **Decide by hand.** Read each record yourself and type your own decision. Please do not use
   ChatGPT, Claude or any other AI tool to read, decide or fill in the sheet. If you did use one for
   any record, say so when you send the sheet back; that is fine, it just has to be reported.
2. **Work blind.** Do not ask the author or anyone else what the agents decided.
3. **Use only what the record shows:** title, abstract, keywords, venue and year. Do not look the
   paper up online at this stage.
4. **When in doubt, choose `unsure`.** It sends the paper to the full-text stage, where the full
   paper decides. Exclude only when a criterion clearly applies.

## How to fill in the sheet

Each row is one record. Fill in three columns and leave the others unchanged:

| Column | What to type |
|---|---|
| `decision` | `include`, `exclude` or `unsure` (lowercase) |
| `code` | For include or unsure: `I3-A` or `I3-B`. For exclude: the first criterion that fails, in this order: `I1`, `E3`, `I3`, `E2`, `E4`, `E5` |
| `reason` | One short line saying why, naming what you saw in the record |

Quick reminder of the two strands (full definitions in `screening-guide.md`):
- **I3-A**: estimation error, bias or overrun related to **team distribution** (multi-site, global or
  offshore teams, time zones, distributed or virtual teams, cross-team work).
- **I3-B**: **estimated and actual** effort, cost or duration, with the gap measured or analysed, or a
  paper on how such gaps should be measured.

Common exclusions:
- **E2**: a prediction model judged only by accuracy (MMRE, MAE …), with no analysis of why estimates
  deviate.
- **E3**: not IS/SE at all (construction, health, power systems …).
- **I3**: an IS/SE paper that is not about estimation error.
- **E5**: a literature review, mapping study or survey of studies.
- **I1**: not a peer-reviewed journal or conference paper (thesis, preprint, editorial), not
  English, or outside 2021-2026.

About half of the records have no abstract. Decide from the title and venue; if the title looks
on-topic, choose `unsure`.

## Before you start

Do not rename sheets or columns, and do not add or delete rows. The ids in the `id` column must stay
exactly as they are.

## When you are done

1. Save the file as **`sb_ta_R2.xlsx`** (same name).
2. Send it back to the author with one line: "screened by hand by [your name], [date]", and mention any
   record where you used help of any kind.

Estimated time: 30-45 minutes.

## One more request

Earlier you sent a full-text sheet with 22 papers (it arrived as `ft_R1.xlsx`). Please confirm in one
line that you reviewed those papers yourself, or say which parts you had help with. The author needs
this for the method section.

---

# Part 2: full-text review of the snowballing papers

| File | Use |
|---|---|
| `ft_sb_R2.xlsx` | 10 papers to review in full; the `pdf` column gives each PDF's path |
| `fulltext-guide.md` | Inclusion check, quality checklist (QA1-QA10, scored 0/1/2) and extraction fields |
| `screening-guide.md` | The criteria (v2) |

Same rules as Part 1: by hand, blind, no AI tools (or say where you used help). For each paper:
1. `decision`: `include` or `exclude` (no `unsure` at this stage), `code`, and a `reason` citing the
   section or page.
2. For included papers only: score QA1-QA10 and give `qa_total`, then fill the extraction columns.

Save as **`ft_sb_R2.xlsx`** (same name) and send it back with the line "reviewed by hand by [name],
[date]". Estimated time: about 2-3 hours (the 10 papers are 4-55 pages).
