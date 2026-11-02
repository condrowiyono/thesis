"""Build notebooks/09-alignment.ipynb from the pre-registered rule (notes/rework/decision-rule-09.md).

    .venv/bin/python notebooks/build_09.py          # writes and executes the notebook
"""
from pathlib import Path

import nbformat as nbf
from nbclient import NotebookClient

HERE = Path(__file__).resolve().parent
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell

cells = [
md("""# 09 — Alignment and bias of the OKR estimate, cross-site vs single-site

Main analysis after the design change of 2026-11-03. It follows the included SLR studies:
alignment as Spearman ρ per team (Tawosi et al. 2022), a within-team comparison with the Wilcoxon
signed-rank test across teams (Ahmed 2026), and bias relative to the estimate, ln(actual/estimate)
(Jørgensen 2023), compared between two groups of projects (Jørgensen & Grov 2021).

The measures, tests and decision rule are pre-registered in `notes/rework/decision-rule-09.md`
(commits c141614 and 7fc305b, both before this notebook was first run). The earlier regression design
(notebooks 06–08) is shown next to the verdict and cannot change it."""),
md("## 1. Setup"),
code("""import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import confint_proportions_2indep, proportions_ztest

ROOT = Path.cwd() if (Path.cwd() / ".python-version").exists() else Path.cwd().parent
DERIVED = ROOT / "data" / "derived"
TAB = DERIVED / "tables"
RULE = ROOT / "notes" / "rework" / "decision-rule-09.md"
rule_commit = subprocess.run(["git", "log", "-1", "--format=%h %ci", "--", str(RULE)],
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
print("decision rule last committed:", rule_commit)
print("rule file modified since commit:",
      bool(subprocess.run(["git", "diff", "--quiet", "--", str(RULE)], cwd=ROOT).returncode))

d = pd.read_csv(DERIVED / "analysis_dataset.csv")
d["cross"] = d["cross_site"].astype(bool)
main = d[d["in_main"]].copy()
print(len(main), "projects,", main["team"].nunique(), "teams,", int(main["cross"].sum()), "cross-site")"""),
md("""## 2. Helpers

- `strength`: Tawosi/Ahmed labels (|ρ| 0.10–0.29 low, 0.30–0.49 medium, ≥ 0.50 strong).
- `paired`: exact Wilcoxon signed-rank (two-sided, zeros dropped), matched-pairs rank-biserial
  r_rb = (T⁺ − T⁻)/(T⁺ + T⁻) on differences oriented so that positive = predicted direction, and
  k of n teams in the predicted direction."""),
code("""def strength(r):
    a = abs(r)
    return "strong" if a >= .5 else "medium" if a >= .3 else "low" if a >= .1 else "none"


def per_team(df, k):
    rows = []
    for t, g in df.groupby("team"):
        s, c = g[~g["cross"]], g[g["cross"]]
        if len(s) < k or len(c) < k:
            continue
        row = {"team": t, "n_single": len(s), "n_cross": len(c)}
        for name, x in (("single", s), ("cross", c)):
            rho, p = stats.spearmanr(x["est_md"], x["act_md"])
            tau, _ = stats.kendalltau(x["est_md"], x["act_md"])
            row |= {f"rho_{name}": rho, f"p_{name}": p, f"tau_{name}": tau, f"label_{name}": strength(rho),
                    f"share_over_{name}": (x["act_md"] > x["est_md"]).mean(),
                    f"share_equal_{name}": (x["act_md"] == x["est_md"]).mean(),
                    f"lnmedratio_{name}": np.log(np.median(x["act_md"] / x["est_md"]))}
        rows.append(row)
    t = pd.DataFrame(rows)
    if len(t):
        t["d_rho"] = t["rho_single"] - t["rho_cross"]                 # P1: positive = predicted
        t["d_tau"] = t["tau_single"] - t["tau_cross"]
        t["d_share"] = t["share_over_cross"] - t["share_over_single"]  # P2: positive = predicted
        t["d_lnratio"] = t["lnmedratio_cross"] - t["lnmedratio_single"]
    return t


def paired(x, zero_method="wilcox"):
    x = np.asarray(x, float)
    nz = x[x != 0] if zero_method == "wilcox" else x
    out = {"n_teams": len(x), "n_zero": int((x == 0).sum()), "median_diff": float(np.median(x)) if len(x) else np.nan,
           "k_predicted": int((x > 0).sum())}
    if len(nz) == 0:
        return out | {"p": np.nan, "r_rb": np.nan}
    ranks = stats.rankdata(np.abs(nz))
    tp, tm = ranks[nz > 0].sum(), ranks[nz < 0].sum()
    res = stats.wilcoxon(x, zero_method=zero_method, alternative="two-sided",
                         method="exact" if zero_method == "wilcox" else "auto")
    return out | {"p": float(res.pvalue), "r_rb": float((tp - tm) / (tp + tm))}"""),
md("## 3. P1 — alignment per team (Tawosi) and within-team comparison (Ahmed)"),
code("""teams10 = per_team(main, 10)
teams5 = per_team(main, 5)
teams20 = per_team(main, 20)
p1 = paired(teams10["d_rho"])
p1_k5 = paired(teams5["d_rho"])
cols = ["team", "n_single", "n_cross", "rho_single", "label_single", "rho_cross", "label_cross", "d_rho",
        "p_single", "p_cross", "tau_single", "tau_cross"]
display(teams10[cols].round(3))
print("P1, n >= 10:", {k: round(v, 3) if isinstance(v, float) else v for k, v in p1.items()})
print("P1, n >= 5 :", {k: round(v, 3) if isinstance(v, float) else v for k, v in p1_k5.items()})
print("P1, n >= 20 (descriptive):", {k: round(v, 3) if isinstance(v, float) else v for k, v in paired(teams20["d_rho"]).items()})
print("P1, Kendall (companion):", {k: round(v, 3) if isinstance(v, float) else v for k, v in paired(teams10["d_tau"]).items()})"""),
md("""### Size classes (Tawosi: does alignment and bias change with estimate size?)

Terciles of the estimate in the main sample (cut points from the estimate only): ≤ 6, 6–13, > 13 orang-hari."""),
code("""main["size_class"] = pd.cut(main["est_md"], [-np.inf, 6, 13, np.inf], labels=["small (≤6)", "medium (6–13)", "large (>13)"])
rows = []
for sc, g in main.groupby("size_class", observed=True):
    for name, x in (("single", g[~g["cross"]]), ("cross", g[g["cross"]])):
        rows.append({"size_class": sc, "group": name, "n": len(x),
                     "rho": stats.spearmanr(x["est_md"], x["act_md"])[0],
                     "share_over": (x["act_md"] > x["est_md"]).mean(),
                     "median_ratio": np.median(x["act_md"] / x["est_md"]),
                     "mean_lnratio": x["log_ratio"].mean()})
size = pd.DataFrame(rows)
wide = size.pivot(index="size_class", columns="group", values=["rho", "share_over", "mean_lnratio"])
size_p1 = int((wide[("rho", "cross")] < wide[("rho", "single")]).sum())
size_p2 = int(((wide[("mean_lnratio", "cross")] > wide[("mean_lnratio", "single")]) &
               (wide[("share_over", "cross")] > wide[("share_over", "single")])).sum())
display(size.round(3))
print("classes with lower rho for cross-site (P1):", size_p1, "of 3")
print("classes with higher bias and share over for cross-site (P2):", size_p2, "of 3")"""),
md("## 4. P2 — bias between groups at project level (Jørgensen & Grov) and within team (Ahmed)"),
code("""c, s = main[main["cross"]], main[~main["cross"]]
w = stats.ttest_ind(c["log_ratio"], s["log_ratio"], equal_var=False)
diff = c["log_ratio"].mean() - s["log_ratio"].mean()
se = np.sqrt(c["log_ratio"].var(ddof=1) / len(c) + s["log_ratio"].var(ddof=1) / len(s))
ci = diff + np.array([-1, 1]) * stats.t.ppf(.975, w.df) * se
mw = stats.mannwhitneyu(c["log_ratio"], s["log_ratio"], alternative="two-sided")
oc, os_ = int((c["act_md"] > c["est_md"]).sum()), int((s["act_md"] > s["est_md"]).sum())
z, pz = proportions_ztest([oc, os_], [len(c), len(s)])
pci = confint_proportions_2indep(oc, len(c), os_, len(s), method="wald")
proj = pd.DataFrame([{
    "n_cross": len(c), "n_single": len(s),
    "mean_lnratio_cross": c["log_ratio"].mean(), "mean_lnratio_single": s["log_ratio"].mean(),
    "diff_lnratio": diff, "ci_low": ci[0], "ci_high": ci[1], "ratio_geomeans": np.exp(diff),
    "ratio_ci_low": np.exp(ci[0]), "ratio_ci_high": np.exp(ci[1]), "welch_t": w.statistic, "welch_df": w.df,
    "welch_p": w.pvalue, "mannwhitney_p": mw.pvalue,
    "share_over_cross": oc / len(c), "share_over_single": os_ / len(s),
    "diff_share": oc / len(c) - os_ / len(s), "share_ci_low": pci[0], "share_ci_high": pci[1], "prop_p": pz,
    "median_ratio_cross": np.median(c["act_md"] / c["est_md"]), "median_ratio_single": np.median(s["act_md"] / s["est_md"]),
    "share_under_cross": (c["act_md"] < c["est_md"]).mean(), "share_under_single": (s["act_md"] < s["est_md"]).mean(),
}])
display(proj.T.round(4))
p2_share, p2_ratio = paired(teams10["d_share"]), paired(teams10["d_lnratio"])
display(teams10[["team", "n_single", "n_cross", "share_over_single", "share_over_cross", "d_share",
                 "lnmedratio_single", "lnmedratio_cross", "d_lnratio"]].round(3))
print("within team, share over:", {k: round(v, 3) if isinstance(v, float) else v for k, v in p2_share.items()})
print("within team, ln median ratio:", {k: round(v, 3) if isinstance(v, float) else v for k, v in p2_ratio.items()})"""),
md("""## 5. Verdict, exactly as pre-registered

Interpretation recorded here, before reading the numbers above: "within-team median differences > 0 in a
majority of eligible teams" is applied to **both** P2 components (Δshare and Δln median ratio), the
stricter reading; "within-team check agrees" for the indikasi branch means both components have median > 0
and r_rb ≥ 0.30. The size-class condition for P2 requires both a higher mean ln ratio and a higher share over
in the class."""),
code("""def verdict_p1():
    if not (p1["median_diff"] > 0) or not (p1["r_rb"] >= .30) or not (p1_k5["median_diff"] > 0):
        return "tidak didukung"
    if p1["p"] < .05 and size_p1 >= 2:
        return "didukung"
    return "indikasi"


def verdict_p2():
    n = p2_share["n_teams"]
    majority = p2_share["k_predicted"] > n / 2 and p2_ratio["k_predicted"] > n / 2
    within_agrees = all(x["median_diff"] > 0 and x["r_rb"] >= .30 for x in (p2_share, p2_ratio))
    proj_dir, proj_sig = diff > 0, w.pvalue < .05
    if proj_dir and proj_sig and proj["diff_share"].iat[0] > 0 and pz < .05 and majority and size_p2 >= 2:
        return "didukung"
    if (proj_dir and proj_sig) or (within_agrees and not proj_sig and proj_dir):
        return "indikasi"
    return "tidak didukung"


verdict = pd.DataFrame([
    {"proposition": "P1 alignment", "verdict": verdict_p1(), "median_diff": p1["median_diff"], "p": p1["p"],
     "r_rb": p1["r_rb"], "k_of_n": f"{p1['k_predicted']} of {p1['n_teams']}", "size_classes": f"{size_p1} of 3",
     "k5_median_diff": p1_k5["median_diff"]},
    {"proposition": "P2 bias", "verdict": verdict_p2(), "median_diff": diff, "p": w.pvalue, "r_rb": p2_ratio["r_rb"],
     "k_of_n": f"share {p2_share['k_predicted']}/{p2_share['n_teams']}, ratio {p2_ratio['k_predicted']}/{p2_ratio['n_teams']}",
     "size_classes": f"{size_p2} of 3", "k5_median_diff": paired(teams5['d_lnratio'])["median_diff"]},
])
verdict["rule_commit"] = rule_commit
display(verdict)"""),
md("## 6. Sensitivity (descriptive; cannot change the verdict)"),
code("""sens = []
samples = {"main": main, **{c: d[d[c]].copy() for c in ["sens_in_development", "sens_delivered_only", "sens_any_site_known",
                                                    "sens_no_name_subset", "sens_no_ratio_rule"]},
           "n_assignees >= 2": main[main["n_assignees"] >= 2], "est_md >= 1": main[main["est_md"] >= 1]}
for name, x in samples.items():
    t = per_team(x, 10)
    cc, ss = x[x["cross"]], x[~x["cross"]]
    sens.append({"sample": name, "projects": len(x), "eligible_teams": len(t),
                 "P1_median_d_rho": paired(t["d_rho"])["median_diff"] if len(t) else np.nan,
                 "P1_r_rb": paired(t["d_rho"])["r_rb"] if len(t) else np.nan,
                 "P2_diff_lnratio": cc["log_ratio"].mean() - ss["log_ratio"].mean(),
                 "P2_welch_p": stats.ttest_ind(cc["log_ratio"], ss["log_ratio"], equal_var=False).pvalue,
                 "P2_diff_share": (cc["act_md"] > cc["est_md"]).mean() - (ss["act_md"] > ss["est_md"]).mean()})
sens.append({"sample": "Pratt zero handling (main)", "projects": len(main), "eligible_teams": len(teams10),
             "P1_median_d_rho": paired(teams10["d_rho"], "pratt")["median_diff"], "P1_r_rb": paired(teams10["d_rho"], "pratt")["r_rb"]})
sens = pd.DataFrame(sens)
loto = pd.DataFrame([{"left_out": t, "P1_median_d_rho": paired(teams10.loc[teams10.team != t, "d_rho"])["median_diff"],
                      "P1_r_rb": paired(teams10.loc[teams10.team != t, "d_rho"])["r_rb"],
                      "P2_r_rb_ratio": paired(teams10.loc[teams10.team != t, "d_lnratio"])["r_rb"]} for t in teams10.team])
display(sens.round(4)); display(loto.round(3))"""),
md("## 7. Side by side with the earlier regression verdict (notebook 07) and outputs"),
code("""old = pd.read_csv(TAB / "07-combined-verdict.csv")
old = old[old["measure"] == "cross_site"][["proposition", "verdict"]].rename(columns={"verdict": "verdict_07_regression"})
old["former_proposition"] = old["proposition"].map({"P1": "occurrence of effort tambahan", "P2": "size of effort tambahan"})
side = pd.DataFrame({"main_09": verdict["proposition"] + ": " + verdict["verdict"]})
display(old); display(side)
teams10.to_csv(TAB / "09-alignment-per-team.csv", index=False)
proj.to_csv(TAB / "09-bias-groups.csv", index=False)
size.to_csv(TAB / "09-size-class.csv", index=False)
verdict.to_csv(TAB / "09-verdict.csv", index=False)
pd.concat([old.reset_index(drop=True), side], axis=1).to_csv(TAB / "09-side-by-side.csv", index=False)
sens.to_csv(TAB / "09-sensitivity.csv", index=False)
loto.to_csv(TAB / "09-leave-one-team-out.csv", index=False)
print("written:", sorted(p.name for p in TAB.glob("09-*.csv")))"""),
]

nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}})
out = HERE / "09-alignment.ipynb"
NotebookClient(nb, timeout=600, resources={"metadata": {"path": str(HERE)}}).execute()
nbf.write(nb, out)
print("wrote", out)
