# Analysis plan and decision rule for notebook 09 (pre-registered)

Written 2026-11-03, **before notebook 09 is run**. Based on `plan-bab3.md` §2, adapted to the author's
principle "follow the included references as closely as possible" (`context.md`). Status: draft until the
author approves it; then it is committed to git and notebook 09 prints the commit hash it read.

**What is already known (disclosed).** The earlier regression design (notebooks 06-08) was estimated and its
verdict ("indikasi" for both former propositions) is known. While planning, one planning agent printed the
pooled Spearman ρ per group (not per team, no test). No per-team correlation, paired difference, group test
or size-class result has been computed.

**Addendum (2026-11-03, before running).** The pooled share of projects with actual > estimate and the
pooled median actual/estimate per group (cross-site vs single-site) were already reported by notebook 05.
The project-level P2 comparison is therefore not blind for those two summaries; only its test statistics
(Welch, two-proportion test, CIs), the within-team check and the size-class check are new. Bab 3 states
this, and the P2 verdict leans on the within-team and size-class conditions for exactly that reason. The design below was chosen after the regression results and after
the SLR; Bab 3 says so.

## 1. Sample, unit, groups

- Unit: OKR project. Sample: the existing main sample (`in_main`, criteria I1-I10 of notebook 03):
  1,536 projects, 17 teams, 383 cross-site. No new inclusion criterion.
- Groups: `cross_site` (≥ 2 sites among Dev ∪ QA assignees) vs single-site.
- Estimate `est_md` = initial OKR estimate (orang-hari); actual `act_md` = actual effort (orang-hari).

## 2. Measures (each from an included study)

| Measure | Definition | Source |
|---|---|---|
| Alignment | Spearman ρ between `est_md` and `act_md`, tie-corrected; Kendall τ-b as companion | Tawosi et al. 2022; Ahmed 2026 |
| Strength label | \|ρ\| 0.10-0.29 low, 0.30-0.49 medium, ≥ 0.50 strong | Tawosi et al. 2022; Ahmed 2026 |
| Bias (signed, relative) | RelEstBias = (actual − estimate)/estimate; analysed as ln(actual/estimate) | Jørgensen 2023 (estimate in the denominator; never actual in the denominator) |
| Direction | share with actual > estimate (*effort tambahan*), = and < (three-way) | Tawosi et al. 2022 |
| Median ratio | median(actual/estimate) = 1 + median RelEstBias | Jørgensen 2023 |

Not used: MMRE (Jørgensen et al. 2022) and mean (actual − estimate)/actual (Jørgensen 2023).

## 3. Tests

**P1 (alignment: lower in cross-site projects)** — Tawosi + Ahmed
- Per team and group: ρ, n, p, strength label (Tawosi). Eligible teams: n ≥ 10 projects in each group
  (6 teams); sensitivity n ≥ 5 (8 teams) and n ≥ 20 (4 teams, descriptive).
- Paired difference per eligible team Δρ = ρ_single − ρ_cross; exact Wilcoxon signed-rank across teams,
  two-sided, α = 0.05; matched-pairs rank-biserial r_rb; "k of n teams in the predicted direction" (Ahmed).
- Stated before results: with 6 teams p < 0.05 is reachable only if all 6 differences share a sign
  (minimum p = 0.031). A non-significant result is not evidence of no difference.

**P2 (bias: more and stronger under-estimation in cross-site projects)** — Jørgensen & Grov + Tawosi + Ahmed
- Primary, project level (Jørgensen & Grov 2021 compare bias between two groups of projects): compare
  ln(actual/estimate) between cross-site and single-site projects with Welch's t-test, two-sided, α = 0.05,
  with the difference in means and its 95% CI (reported back-transformed as a ratio of geometric means);
  Mann-Whitney U as the rank-based companion. Share with actual > estimate compared with a two-proportion
  test (difference with 95% CI).
- Within-team check (Ahmed 2026): per eligible team, Δshare and Δln(median ratio) (cross − single); exact
  Wilcoxon signed-rank across teams, r_rb, k of n.
- Size-class check (Tawosi: larger items under-estimated more often): estimate terciles (≤ 6 / 6-13 / > 13
  orang-hari); per class and group n, share over, median ratio, ρ.

## 4. Decision rule

**P1**
- Didukung: median Δρ > 0, Wilcoxon p < 0.05, r_rb ≥ 0.30, the same sign at n ≥ 5, and pooled ρ lower for
  cross-site in ≥ 2 of 3 size classes.
- Indikasi: median Δρ > 0 and r_rb ≥ 0.30, but p ≥ 0.05 or one robustness condition fails.
- Tidak didukung: median Δρ ≤ 0, or r_rb < 0.30, or the sign reverses at n ≥ 5.

**P2**
- Didukung: project-level Welch p < 0.05 with the mean ln(actual/estimate) higher for cross-site, the share
  over higher for cross-site (two-proportion p < 0.05), the within-team median differences > 0 in a majority
  of eligible teams, and the project-level direction holds in ≥ 2 of 3 size classes.
- Indikasi: project-level difference in the predicted direction with p < 0.05 but the within-team check or the
  size-class check does not agree; or the within-team check agrees (median > 0, r_rb ≥ 0.30) while the
  project-level test has p ≥ 0.05.
- Tidak didukung: project-level difference ≤ 0, or in the predicted direction with p ≥ 0.05 and the
  within-team check not in the predicted direction.

**For both:** the estimate type (interviews) changes how the **level** of bias is read for PP2 (median,
mean, most likely or budget estimate; Jørgensen 2023), not the P1/P2 verdict, which compares groups. The
supplementary regression (notebooks 06-08), Kendall τ, leave-one-team-out and the sensitivity samples are
reported next to the verdict but cannot raise it.

## 5. Sensitivity (descriptive)

Five sensitivity samples of notebook 03; ≥ 2 assignees only; `est_md ≥ 1`; Kendall instead of Spearman;
Pratt zero handling; leave-one-team-out (sign and r_rb only).

## 6. Outputs

`data/derived/tables/09-alignment-per-team.csv`, `09-bias-groups.csv`, `09-size-class.csv`,
`09-verdict.csv`, `09-side-by-side.csv` (main verdict next to the 07 regression verdict).
