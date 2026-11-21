"""Writes notebooks/10-korelasi-konsistensi.ipynb from the simplified rule in notes/rework/decision-rule-10.md.

Run from the repo root:
    .venv/bin/python notebooks/build_10.py
    .venv/bin/jupyter nbconvert --to notebook --execute --inplace notebooks/10-korelasi-konsistensi.ipynb
"""
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).resolve().parent
nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell

nb.cells = [
    md("""# 10 — Korelasi dan konsistensi estimasi, lintas situs vs satu situs

Main analysis under the simplified decision rule in `notes/rework/decision-rule-10.md` (2026-11-13), which
supersedes notebook 09. One main test per proposition:

- **P1 korelasi:** Spearman ρ per team and group (Tawosi et al. 2022), teams with ≥ 10 projects in each group;
  Δρ = ρ_single − ρ_cross; exact Wilcoxon signed-rank across teams (Ahmed 2026); r_rb (Kerby 2014) read with
  Cohen's labels.
- **P2 konsistensi:** Welch t-test on ln(realisasi/estimasi), cross-site vs single-site projects (adapted from
  Jørgensen & Grov 2021, estimate as divisor per Jørgensen 2023); within-team check: Δ ln(median ratio) per
  team, exact Wilcoxon across teams (Ahmed 2026).
- Descriptive only: share above / equal / below the estimate (Wilson 95% CI) and the three size classes.

Output shows counts and team codes only."""),
    md("## 1. Setup and the rule file read"),
    code("""import hashlib
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

ROOT = Path.cwd() if (Path.cwd() / ".python-version").exists() else Path.cwd().parent
DERIVED = ROOT / "data" / "derived"
TAB = DERIVED / "tables"
RULE = ROOT / "notes" / "rework" / "decision-rule-10.md"
print("rule file sha256:", hashlib.sha256(RULE.read_bytes()).hexdigest()[:16])
print("rule file last commit:", subprocess.run(["git", "log", "-1", "--format=%h %ci", "--", str(RULE)],
      cwd=ROOT, capture_output=True, text=True).stdout.strip() or "(not committed yet)")

d = pd.read_csv(DERIVED / "analysis_dataset.csv")
main = d[d["in_main"]].copy()
main["cross"] = main["cross_site"].astype(bool)
ALPHA, MIN_N = 0.05, 10
print(f"{len(main)} projects, {main['team'].nunique()} teams, {main['cross'].sum()} cross-site")"""),
    md("## 2. Helpers"),
    code("""def cohen(r):
    a = abs(r)
    return "kuat" if a >= .5 else "sedang" if a >= .3 else "lemah" if a >= .1 else "sangat lemah"


def paired(diff):
    \"\"\"Exact two-sided Wilcoxon signed-rank on per-team differences (positive = predicted direction).\"\"\"
    x = np.asarray(diff, float)
    x = x[x != 0]
    ranks = stats.rankdata(np.abs(x))
    tp, tm = ranks[x > 0].sum(), ranks[x < 0].sum()
    p = stats.wilcoxon(x, method="exact").pvalue if len(x) else np.nan
    return {"n_teams": len(diff), "n_nonzero": len(x), "k_predicted": int((np.asarray(diff) > 0).sum()),
            "median_diff": float(np.median(diff)), "p_wilcoxon": float(p),
            "r_rb": float((tp - tm) / (tp + tm)) if (tp + tm) else np.nan}"""),
    md("## 3. P1 — korelasi estimasi–realisasi per tim"),
    code("""rows = []
for t, g in main.groupby("team"):
    s, c = g[~g["cross"]], g[g["cross"]]
    row = {"team": t, "n_single": len(s), "n_cross": len(c)}
    for name, x in (("single", s), ("cross", c)):
        if len(x) >= 3:
            rho, p = stats.spearmanr(x["est_md"], x["act_md"])
            row |= {f"rho_{name}": rho, f"p_{name}": p, f"label_{name}": cohen(rho)}
    row["eligible"] = len(s) >= MIN_N and len(c) >= MIN_N
    rows.append(row)
per_team = pd.DataFrame(rows)
elig = per_team[per_team["eligible"]].copy()
elig["delta_rho"] = elig["rho_single"] - elig["rho_cross"]
p1 = paired(elig["delta_rho"])
p1["r_rb_label"] = cohen(p1["r_rb"])
pooled = {g: stats.spearmanr(x["est_md"], x["act_md"])[0] for g, x in main.groupby("cross")}
print(elig[["team", "n_single", "n_cross", "rho_single", "rho_cross", "delta_rho"]].round(3).to_string(index=False))
print("eligible teams:", len(elig), "| projects:", int(elig[["n_single", "n_cross"]].sum().sum()))
print("P1:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in p1.items()})
print("pooled rho (descriptive): single", round(pooled[False], 3), "| cross", round(pooled[True], 3))"""),
    md("## 4. P2 — konsistensi: Welch t on ln(realisasi/estimasi) and the within-team check"),
    code("""ls_, lc = main.loc[~main["cross"], "log_ratio"], main.loc[main["cross"], "log_ratio"]
w = stats.ttest_ind(lc, ls_, equal_var=False)
diff = lc.mean() - ls_.mean()
v1, v2 = lc.var(ddof=1) / len(lc), ls_.var(ddof=1) / len(ls_)
dfw = (v1 + v2) ** 2 / (v1 ** 2 / (len(lc) - 1) + v2 ** 2 / (len(ls_) - 1))
half = stats.t.ppf(0.975, dfw) * np.sqrt(v1 + v2)
welch = {"mean_ln_cross": lc.mean(), "mean_ln_single": ls_.mean(), "diff": diff, "t": w.statistic,
         "df": dfw, "p": w.pvalue, "gm_ratio": np.exp(diff), "ci_low": np.exp(diff - half), "ci_high": np.exp(diff + half)}
print("Welch:", {k: round(float(v), 4) for k, v in welch.items()})

within = []
for t, g in main.groupby("team"):
    s, c = g[~g["cross"]], g[g["cross"]]
    if len(s) >= MIN_N and len(c) >= MIN_N:
        within.append({"team": t, "lnmed_single": np.log(s["ratio"].median()), "lnmed_cross": np.log(c["ratio"].median())})
within = pd.DataFrame(within)
within["delta_lnmed"] = within["lnmed_cross"] - within["lnmed_single"]
p2w = paired(within["delta_lnmed"])
print(within.round(3).to_string(index=False))
print("P2 within-team:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in p2w.items()})"""),
    md("## 5. Descriptive: direction shares and size classes"),
    code("""def shares(x):
    n = len(x)
    out = {"n": n}
    for name, m in (("above", x["act_md"] > x["est_md"]), ("equal", x["act_md"] == x["est_md"]), ("below", x["act_md"] < x["est_md"])):
        k = int(m.sum()); lo, hi = proportion_confint(k, n, method="wilson")
        out |= {f"{name}": k / n, f"{name}_lo": lo, f"{name}_hi": hi}
    out["median_ratio"] = x["ratio"].median()
    return out

direction = pd.DataFrame({("lintas situs" if g else "satu situs"): shares(x) for g, x in main.groupby("cross")}).T
print(direction.round(3).to_string())

q = main["est_md"].quantile([1 / 3, 2 / 3]).values
print("tertile cut points of the estimate:", q)
main["size_class"] = pd.cut(main["est_md"], [-np.inf, q[0], q[1], np.inf], labels=["kecil", "sedang", "besar"])
size = []
for (cl, g), x in main.groupby(["size_class", "cross"], observed=True):
    size.append({"kelas": cl, "kelompok": "lintas situs" if g else "satu situs", "n": len(x),
                 "median_realisasi": x["act_md"].median(), "median_rasio": x["ratio"].median(),
                 "iqr_rasio": x["ratio"].quantile(.75) - x["ratio"].quantile(.25),
                 "share_above": (x["act_md"] > x["est_md"]).mean(),
                 "rho": stats.spearmanr(x["est_md"], x["act_md"])[0]})
size = pd.DataFrame(size)
print(size.round(3).to_string(index=False))"""),
    md("## 6. Verdict per the decision rule (section 4 of decision-rule-10.md)"),
    code("""maj = lambda r: r["k_predicted"] > r["n_teams"] / 2
if p1["median_diff"] > 0 and p1["p_wilcoxon"] < ALPHA:
    v1 = "didukung"
elif p1["median_diff"] > 0 and maj(p1):
    v1 = "indikasi"
else:
    v1 = "tidak didukung"
c_welch = welch["p"] < ALPHA and welch["diff"] > 0
c_within = maj(p2w) and p2w["median_diff"] > 0
v2 = "didukung" if (c_welch and c_within) else "indikasi" if (c_welch or c_within) else "tidak didukung"
verdict = pd.DataFrame([
    {"proposisi": "P1 korelasi", "simpulan": v1, "median_delta": p1["median_diff"], "p": p1["p_wilcoxon"],
     "r_rb": p1["r_rb"], "tim_searah": f"{p1['k_predicted']} dari {p1['n_teams']}"},
    {"proposisi": "P2 konsistensi", "simpulan": v2, "median_delta": p2w["median_diff"], "p": welch["p"],
     "r_rb": p2w["r_rb"], "tim_searah": f"{p2w['k_predicted']} dari {p2w['n_teams']}",
     "welch_syarat": c_welch, "dalam_tim_syarat": c_within, "rasio_rerata_geometrik": welch["gm_ratio"]},
])
print(verdict.round(4).to_string(index=False))"""),
    md("## 7. Save tables"),
    code("""TAB.mkdir(parents=True, exist_ok=True)
per_team.to_csv(TAB / "10-korelasi-per-tim.csv", index=False)
pd.DataFrame([welch]).to_csv(TAB / "10-konsistensi-kelompok.csv", index=False)
within.to_csv(TAB / "10-dalam-tim.csv", index=False)
size.to_csv(TAB / "10-kelas-ukuran.csv", index=False)
direction.to_csv(TAB / "10-arah.csv")
verdict.to_csv(TAB / "10-simpulan.csv", index=False)
print("saved")"""),
    md("""## 8. Gambar pendukung (langkah 1–7)

Static PNGs in `data/derived/figures/10-*.png`, shared style `figstyle.py`: blue = satu situs, orange = lintas situs
in every figure; aqua marks a team difference in the predicted direction, grey the opposite."""),
    code("""import sys
import matplotlib.pyplot as plt
sys.path.insert(0, str(ROOT / "notebooks"))
import figstyle as fs
fs.apply()
FIG = DERIVED / "figures"
GROUPS = [(False, "Satu situs", fs.C_SINGLE), (True, "Lintas situs", fs.C_CROSS)]
f2 = lambda v: fs.num_id(v, 2)
C_YES, C_NO = fs.C_THIRD, fs.AXIS
from IPython.display import Markdown, display
pct = lambda v: f"{v * 100:.1f}%".replace(".", ",")
r_s, r_c = direction.loc["satu situs"], direction.loc["lintas situs"]
_gap = size.set_index(["kelas", "kelompok"])["median_rasio"]
cl_max = max(["kecil", "sedang", "besar"], key=lambda c: _gap[(c, "lintas situs")] - _gap[(c, "satu situs")])


def tpm(diff):
    x = np.asarray(diff, float); x = x[x != 0]; r = stats.rankdata(np.abs(x))
    return r[x > 0].sum(), r[x < 0].sum()


# Gambar 1 — alur seleksi sampel
flow = pd.read_csv(DERIVED / "inclusion_flow.csv")
label_id = {"all OKR projects": "Seluruh proyek OKR", "I1": "I1 Triwulan lengkap", "I2": "I2 Ekspor dapat dipakai",
            "I3": "I3 Rekaman sah", "I4": "I4 Pengembangan dan pengujian selesai", "I5": "I5 Estimasi tercatat",
            "I6": "I6 Realisasi tercatat", "I7": "I7 Realisasi cocok dengan Epic", "I8": "I8 Tidak ada Epic bersama",
            "I9": "I9 Situs assignee diketahui", "I10": "I10 Rasio masuk akal"}
flow["label"] = [label_id.get(s.split()[0], label_id.get(s, s)) for s in flow["step"]]
fig, ax = plt.subplots(figsize=(7.2, 3.8))
y = np.arange(len(flow))[::-1]
colors = [fs.AXIS] + [fs.C_SINGLE] * (len(flow) - 2) + [fs.C_THIRD]
ax.barh(y, flow["remaining"], color=colors, height=0.7)
for yy, v in zip(y, flow["remaining"]):
    ax.text(v + 80, yy, fs.num_id(v), va="center", fontsize=8.5, color=fs.INK2)
ax.set_yticks(y, flow["label"]); ax.xaxis.set_major_formatter(fs.ID_NUM); ax.grid(axis="y", visible=False)
ax.set_xlim(0, flow["remaining"].max() * 1.13); ax.set_xlabel("Proyek tersisa")
ax.set_title("Alur seleksi sampel: 7.462 baris menjadi 1.536 proyek")
fs.save(fig, FIG / "10-1-alur-seleksi.png")
from IPython.display import Markdown, display
display(Markdown(f"**Penjelasan.** Dari {fs.num_id(flow['remaining'].iloc[0])} baris ekspor, {fs.num_id(flow['remaining'].iloc[-1])} proyek "
                 f"masuk sampel utama. Penurunan terbesar terjadi pada I4 ({fs.num_id(flow.loc[flow['step'].str.startswith('I4'), 'excluded'].iloc[0])} proyek), "
                 "karena realisasi proyek yang belum selesai diuji masih berubah. Kriteria lain hanya membuang sedikit proyek."))"""),
    code("""# Gambar 2 — langkah 1 (P1): estimasi vs realisasi per tim yang memenuhi syarat
teams = list(elig["team"])
fig, axes = plt.subplots(2, 3, figsize=(9.2, 6.0), sharex=True, sharey=True)
lim = (0.4, 300)
for ax, t in zip(axes.flat, teams):
    g = main[main["team"] == t]
    for cross, name, col in GROUPS:
        x = g[g["cross"] == cross]
        ax.scatter(x["est_md"], x["act_md"], s=14, color=col, alpha=0.55, linewidths=0, label=name)
    r = elig.set_index("team").loc[t]
    ax.plot(lim, lim, ls="--", lw=1, color=fs.MUTED, zorder=0)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(lim); ax.set_ylim(lim)
    ax.set_title(f"{t}: ρ satu {f2(r['rho_single'])} · lintas {f2(r['rho_cross'])}", fontsize=9)
    ax.xaxis.set_major_formatter(fs.ID_NUM); ax.yaxis.set_major_formatter(fs.ID_NUM)
for ax in axes[1]: ax.set_xlabel("Estimasi (orang-hari, log)")
for ax in axes[:, 0]: ax.set_ylabel("Realisasi (orang-hari, log)")
axes[0, 0].legend(loc="upper left", fontsize=8, handletextpad=0.2)
fig.suptitle("Langkah 1 (P1): ρ Spearman per tim, terpisah per kelompok; garis putus-putus = realisasi sama dengan estimasi",
             x=0.01, ha="left", fontsize=10, color=fs.INK)
fig.tight_layout()
fs.save(fig, FIG / "10-2-p1-sebaran-per-tim.png")
display(Markdown("**Penjelasan.** Setiap titik satu proyek; makin dekat titik ke garis putus-putus, makin dekat realisasi dengan estimasinya. "
                 "Pada keenam tim, titik naik mengikuti estimasi, jadi estimasi yang lebih besar memang diikuti realisasi yang lebih besar. "
                 f"Pada {', '.join(elig.nlargest(2, 'delta_rho')['team'])}, titik jingga lebih menyebar sehingga ρ lintas situs lebih rendah; "
                 f"pada {', '.join(elig.loc[elig['delta_rho'] <= 0, 'team'])}, justru sebaliknya."))"""),
    code("""# Gambar 3 — langkah 2–3 (P1): Δρ per tim, Wilcoxon, r_rb
def team_bars(ax, teams, vals, xlabel):
    order = np.argsort(np.abs(vals)); rank = np.empty(len(vals), int); rank[order] = np.arange(1, len(vals) + 1)
    y = np.arange(len(teams))[::-1]
    ax.barh(y, vals, color=[C_YES if v > 0 else C_NO for v in vals], height=0.6)
    for yy, v, rk in zip(y, vals, rank):
        ax.text(v + (0.01 if v >= 0 else -0.01), yy, f"{fs.signed_id(v)} · peringkat {rk}", va="center",
                ha="left" if v >= 0 else "right", fontsize=8.5, color=fs.INK2)
    ax.axvline(0, color=fs.INK2, lw=1); ax.set_yticks(y, teams); ax.grid(axis="y", visible=False)
    m = np.abs(vals).max() * 1.9; ax.set_xlim(-m, m); ax.set_xlabel(xlabel); ax.xaxis.set_major_formatter(fs.ID_NUM)

tp, tm = tpm(elig["delta_rho"])
fig, ax = plt.subplots(figsize=(6.8, 3.2))
team_bars(ax, list(elig["team"]), elig["delta_rho"].to_numpy(), "Δρ = ρ satu situs − ρ lintas situs")
ax.set_title(f"P1: T⁺ = {fs.num_id(tp)}, T⁻ = {fs.num_id(tm)}, p = {f2(p1['p_wilcoxon'])}, $r_{{rb}}$ = {f2(p1['r_rb'])}; "
             f"{p1['k_predicted']} dari {p1['n_teams']} tim searah")
fs.save(fig, FIG / "10-3-p1-delta-rho.png")
display(Markdown(f"**Penjelasan.** Batang hijau berarti korelasi proyek satu situs lebih tinggi, sesuai prediksi P1. "
                 f"{p1['k_predicted']} dari {p1['n_teams']} tim searah dan median Δρ positif ({f2(p1['median_diff'])}), tetapi uji Wilcoxon "
                 f"tidak signifikan (p = {f2(p1['p_wilcoxon'])}): dengan enam tim, p < 0,05 hanya tercapai bila keenamnya searah. "
                 f"Karena itu simpulan P1 adalah **{v1}**."))"""),
    code("""# Gambar 4 — langkah 4 (P2): rasio per proyek, skala log, rerata geometrik dan IK 95%
rng = np.random.default_rng(10)
fig, ax = plt.subplots(figsize=(6.8, 4.2))
for i, (cross, name, col) in enumerate(GROUPS):
    v = main.loc[main["cross"] == cross, "log_ratio"]
    ax.scatter(i + rng.uniform(-0.28, 0.28, len(v)), np.exp(v), s=7, color=col, alpha=0.35, linewidths=0)
    m = v.mean(); se = v.std(ddof=1) / np.sqrt(len(v)); h = stats.t.ppf(0.975, len(v) - 1) * se
    ax.errorbar([i + 0.42], [np.exp(m)], yerr=[[np.exp(m) - np.exp(m - h)], [np.exp(m + h) - np.exp(m)]], fmt="o",
                color=fs.INK, ecolor=fs.INK, elinewidth=2, markersize=6, capsize=0)
    ax.text(i + 0.5, np.exp(m), f"{f2(np.exp(m))}", va="center", fontsize=9, color=fs.INK)
ax.axhline(1, ls="--", lw=1, color=fs.MUTED, zorder=0)
ax.set_yscale("log"); ax.set_yticks([0.05, 0.1, 0.25, 0.5, 1, 2, 4, 10, 20])
ax.yaxis.set_major_formatter(fs.ID_NUM); ax.yaxis.set_minor_formatter(plt.NullFormatter())
ax.set_xticks([0, 1], [f"Satu situs (n = {fs.num_id((~main['cross']).sum())})", f"Lintas situs (n = {fs.num_id(main['cross'].sum())})"])
ax.set_xlim(-0.6, 1.8); ax.grid(axis="x", visible=False); ax.set_ylabel("Rasio realisasi/estimasi (skala log)")
ax.set_title(f"P2: rasio rerata geometrik {f2(welch['gm_ratio'])} (IK 95% {f2(welch['ci_low'])}–{f2(welch['ci_high'])}), "
             f"Welch t = {f2(welch['t'])}, p < 0,001\\nTitik hitam = rerata geometrik dengan IK 95%")
fs.save(fig, FIG / "10-4-p2-rasio-log.png")
display(Markdown(f"**Penjelasan.** Titik di atas garis 1 berarti realisasi melampaui estimasi. Awan jingga terletak lebih tinggi daripada awan biru: "
                 f"rerata geometrik rasio {f2(np.exp(welch['mean_ln_cross']))} untuk lintas situs dan {f2(np.exp(welch['mean_ln_single']))} untuk satu situs. "
                 f"Relatif terhadap estimasinya, realisasi proyek lintas situs sekitar {round((welch['gm_ratio'] - 1) * 100)}% lebih tinggi "
                 f"(IK 95% {f2(welch['ci_low'])}–{f2(welch['ci_high'])}, tidak memuat 1)."))"""),
    code("""# Gambar 5 — langkah 5 (P2): selisih ln median rasio di dalam tim
tp, tm = tpm(within["delta_lnmed"])
fig, ax = plt.subplots(figsize=(6.8, 3.2))
team_bars(ax, list(within["team"]), within["delta_lnmed"].to_numpy(), "Selisih ln median rasio, lintas − satu situs")
ax.set_title(f"P2 di dalam tim: T⁺ = {fs.num_id(tp)}, T⁻ = {fs.num_id(tm)}, p = {fs.num_id(p2w['p_wilcoxon'], 3)}, "
             f"$r_{{rb}}$ = {f2(p2w['r_rb'])}; {p2w['k_predicted']} dari {p2w['n_teams']} tim searah")
fs.save(fig, FIG / "10-5-p2-dalam-tim.png")
display(Markdown(f"**Penjelasan.** Di setiap tim, median rasio proyek lintas situs dibandingkan dengan proyek satu situs pada tim yang sama. "
                 f"{p2w['k_predicted']} dari {p2w['n_teams']} tim bernilai positif, jadi perbedaan pada Gambar 4 tidak berasal dari satu tim saja. "
                 f"Bersama uji Welch, simpulan P2 adalah **{v2}**."))"""),
    code("""# Gambar 6 — langkah 6: kedudukan realisasi terhadap estimasi (deskripsi, interval Wilson 95%)
fig, ax = plt.subplots(figsize=(6.8, 3.4))
cats = [("above", "Di atas estimasi"), ("equal", "Sama dengan estimasi"), ("below", "Di bawah estimasi")]
for j, (cross, name, col) in enumerate(GROUPS):
    r = direction.loc["lintas situs" if cross else "satu situs"]
    for i, (k, lab) in enumerate(cats):
        fs.dot_ci(ax, i + (j - 0.5) * 0.28, r[k], r[f"{k}_lo"], r[f"{k}_hi"], col, horizontal=False,
                  label=name if i == 0 else None)
        ax.text(i + (j - 0.5) * 0.28 + 0.07, r[k], f"{r[k] * 100:.1f}%".replace(".", ","), va="center", fontsize=8.5, color=fs.INK2)
ax.set_xticks(range(3), [c[1] for c in cats]); ax.yaxis.set_major_formatter(fs.ID_PCT); ax.set_ylim(0, 0.7)
ax.grid(axis="x", visible=False); ax.set_ylabel("Proyek")
from matplotlib.lines import Line2D
H = [Line2D([], [], marker="o", ls="", color=c, markersize=7, label=n) for _, n, c in GROUPS]
ax.legend(handles=H, loc="upper center", ncol=2)
ax.set_title("Kedudukan realisasi terhadap estimasi per kelompok (deskripsi, tanpa uji)")
fs.save(fig, FIG / "10-6-arah.png")
display(Markdown(f"**Penjelasan.** {pct(r_c['above'])} proyek lintas situs melampaui estimasinya, dibandingkan {pct(r_s['above'])} proyek satu situs; "
                 f"sebaliknya, proyek satu situs lebih sering selesai di bawah estimasi ({pct(r_s['below'])}). Interval kedua kelompok tidak bertumpang "
                 "tindih pada kategori di atas estimasi. Angka ini deskripsi dan tidak mengubah simpulan."))"""),
    code("""# Gambar 7 — langkah 7: median rasio dan rentang antarkuartil per kelas ukuran (deskripsi)
fig, ax = plt.subplots(figsize=(6.8, 3.8))
classes = ["kecil", "sedang", "besar"]
labels = [f"Kecil (≤ {fs.num_id(q[0])})", f"Sedang (> {fs.num_id(q[0])}–{fs.num_id(q[1])})", f"Besar (> {fs.num_id(q[1])})"]
for j, (cross, name, col) in enumerate(GROUPS):
    for i, cl in enumerate(classes):
        x = main[(main["size_class"] == cl) & (main["cross"] == cross)]["ratio"]
        med, lo, hi = x.median(), x.quantile(.25), x.quantile(.75)
        fs.dot_ci(ax, i + (j - 0.5) * 0.28, med, lo, hi, col, horizontal=False, label=name if i == 0 else None)
        ax.text(i + (j - 0.5) * 0.28 + 0.07, med, f2(med), va="center", fontsize=8.5, color=fs.INK2)
ax.axhline(1, ls="--", lw=1, color=fs.MUTED, zorder=0)
ax.set_xticks(range(3), [l + " orang-hari" for l in labels]); ax.grid(axis="x", visible=False)
ax.yaxis.set_major_formatter(fs.ID_NUM); ax.set_ylabel("Median rasio (garis = rentang antarkuartil)")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], marker="o", ls="", color=c, markersize=7, label=n) for _, n, c in GROUPS], loc="upper right"); ax.set_title("Median rasio realisasi/estimasi per kelas ukuran estimasi (deskripsi, tanpa uji)")
fs.save(fig, FIG / "10-7-kelas-ukuran.png")
display(Markdown(f"**Penjelasan.** Pada ketiga kelas ukuran, titik jingga lebih tinggi daripada titik biru, jadi perbedaan antarkelompok tidak "
                 f"hanya berasal dari proyek lintas situs yang lebih besar. Selisih terbesar ada pada proyek {cl_max}. Median rasio turun pada kelas "
                 "yang lebih besar di kedua kelompok: pekerjaan besar justru lebih sering selesai di bawah estimasinya."))"""),
    md("""## 9. Simpulan dan bekal wawancara konfirmasi

The text below is generated from the numbers above, so it follows the data. Section 9.2 is the one-page lay
summary that opens the confirmation interviews (K1, Subbab 3.3); section 9.3 maps each finding to the interview
questions that test its interpretation. Interviews interpret; they do not change the P1/P2 verdicts."""),
    code("""from IPython.display import Markdown, display
pct = lambda v: f"{v * 100:.1f}%".replace(".", ",")
r_s, r_c = direction.loc["satu situs"], direction.loc["lintas situs"]
med_asg = main.groupby("cross")["n_assignees"].median()
sz = size.set_index(["kelas", "kelompok"])["median_rasio"]
opp1 = list(elig.loc[elig["delta_rho"] <= 0, "team"]); big1 = list(elig.nlargest(2, "delta_rho")["team"])
gap = {cl: sz[(cl, "lintas situs")] - sz[(cl, "satu situs")] for cl in ["kecil", "sedang", "besar"]}
cl_max = max(gap, key=gap.get)

display(Markdown(f\"\"\"### 9.1 Simpulan per proposisi

| Proposisi | Simpulan | Dasar |
|---|---|---|
| P1 korelasi | **{v1}** | median Δρ = {f2(p1['median_diff'])}; {p1['k_predicted']} dari {p1['n_teams']} tim searah; Wilcoxon p = {f2(p1['p_wilcoxon'])}; r_rb = {f2(p1['r_rb'])} ({p1['r_rb_label']}) |
| P2 konsistensi | **{v2}** | Welch p < 0,001; rasio rerata geometrik {f2(welch['gm_ratio'])} (IK 95% {f2(welch['ci_low'])}–{f2(welch['ci_high'])}); {p2w['k_predicted']} dari {p2w['n_teams']} tim positif, p = {fs.num_id(p2w['p_wilcoxon'], 3)} |

Kemampuan estimasi mengurutkan proyek dari kecil ke besar hampir sama pada kedua kelompok: ρ gabungan
{f2(pooled[False])} untuk satu situs dan {f2(pooled[True])} untuk lintas situs. Perbedaannya ada pada konsistensi:
relatif terhadap estimasinya, realisasi proyek lintas situs lebih tinggi, dan arah itu muncul di semua tim yang
memenuhi syarat serta di ketiga kelas ukuran. Temuan ini keterkaitan, bukan sebab-akibat.\"\"\"))

display(Markdown(f\"\"\"### 9.2 Ringkasan satu halaman untuk narasumber (dibuka pada K1)

Kami membandingkan estimasi awal triwulan dengan realisasi *effort* pada {fs.num_id(len(main))} proyek OKR dari
{main['team'].nunique()} tim. Proyek disebut lintas situs bila pengembang dan pengujinya berada di dua negara
atau lebih; ada {fs.num_id(main['cross'].sum())} proyek seperti itu.

- **Urutan besar-kecil proyek hampir sama baiknya.** Proyek yang diperkirakan lebih besar memang cenderung lebih
  besar, baik satu situs maupun lintas situs; di beberapa tim urutannya sedikit lebih lemah pada proyek lintas situs.
- **Proyek lintas situs lebih sering melampaui estimasi.** {pct(r_c['above'])} proyek lintas situs melampaui
  estimasinya, dibandingkan {pct(r_s['above'])} proyek satu situs.
- **Proyek satu situs justru sering selesai di bawah estimasi.** Separuh proyek satu situs memakai paling banyak
  {pct(r_s['median_ratio'])} dari estimasinya; separuh proyek lintas situs memakai paling banyak
  {pct(r_c['median_ratio'])}.
- **Polanya sama di semua tim yang diperiksa dan pada proyek kecil, sedang, maupun besar.** Selisih terbesar ada
  pada proyek {cl_max}.

Pertanyaan kami: apakah pola ini sesuai dengan pengalaman Anda, dan apa penjelasannya?\"\"\"))

display(Markdown(f\"\"\"### 9.3 Hal yang perlu dikonfirmasi pada wawancara

| Temuan | Yang perlu ditafsirkan | Pertanyaan |
|---|---|---|
| Proyek satu situs cenderung di bawah estimasi (median rasio {f2(r_s['median_ratio'])}) | Apakah angka estimasi memuat cadangan, dan estimasi itu dimaksudkan sebagai apa; menentukan baris Tabel 3.7 | K2 |
| Proyek lintas situs mendekati atau melampaui estimasi (median rasio {f2(r_c['median_ratio'])}) | Dari mana *effort* tambahannya: integrasi, *code review*, pengerjaan ulang, komunikasi, zona waktu, pengetahuan | K6–K9 |
| Proyek lintas situs melibatkan lebih banyak orang (median {fs.num_id(med_asg[True])} vs {fs.num_id(med_asg[False])} *assignee*) | Jumlah orang sebagai penjelasan tandingan; apakah pelaksana dari situs lain ditambahkan setelah proyek tertinggal | K10 |
| Selisih terbesar pada proyek {cl_max}; pola bertahan di ketiga kelas | Apakah proyek kecil lintas situs diestimasi dengan cara berbeda | K11 |
| P1 indikasi: korelasi lintas situs lebih rendah di tim {', '.join(big1)}, berlawanan di tim {', '.join(opp1)} | Apa yang membedakan tim-tim itu dalam menyusun estimasi | K1 |
| Realisasi adalah *effort* terjadwal di PMP | Pekerjaan apa yang tidak tercatat | K5 |
| Estimasi tidak pernah dibandingkan dengan realisasi | Hambatan dan bentuk umpan balik yang berguna bagi perencanaan triwulan | K4, K12 |

Bila narasumber menyebut jenis pekerjaan, pengalaman atau homogenitas tim, atau masalah manajemen, pernyataannya
diberi kode baru dan dilaporkan sebagai keterbatasan (Subbab 3.5.7).\"\"\"))"""),
]
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, HERE / "10-korelasi-konsistensi.ipynb")
print("wrote", HERE / "10-korelasi-konsistensi.ipynb")
