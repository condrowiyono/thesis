"""Tiga langkah Tawosi dkk. (2022) dengan proksi waktu dari Jira sebagai aktual.

Notebook 01 dan 02 memakai realisasi PMP (Actual Effort) sebagai aktual. Skrip ini mengulang tiga langkah Tawosi
dengan ukuran waktu dari Jira sebagai aktual, seperti Tawosi memakai In-Progress Time ketika Timespent tidak ada:

  1. Proksi (RQ1)      seberapa dekat setiap proksi Jira dengan realisasi, per tim: rho Spearman, SAE, uji
                       Wilcoxon rank-sum dengan koreksi Bonferroni dan A12 Vargha-Delaney.
  2. Korelasi (RQ2)    estimasi dengan proksi terpilih: rho Spearman, tau Kendall, r Pearson per tim, label Cohen;
                       lalu satu situs lawan lintas situs (P1), uji permutasi di dalam tim.
  3. Konsistensi (RQ3) proksi per kelas estimasi (1, 2, 3, 5, 8, ... orang-hari) terhadap garis ideal Tawosi:
                       nilai kelas x median proksi per orang-hari pada kelas terkecil (paling sedikit 3 proyek) tim
                       itu. Normalitas Shapiro-Wilk, letak kelas terhadap garis, sudut garis regresi kelas kecil
                       (<= 5) lawan semua kelas (selisih > 12,5 derajat = pergeseran). Lalu P2: rasio proksi / garis
                       ideal tim, satu situs lawan lintas situs, uji permutasi di dalam tim.

Proksi per proyek (proyek sampel S1-S5 notebook 02; setiap Epic proyek harus punya nilainya):
  durasi   hari kerja dari Epic pertama masuk Developing sampai Epic terakhir masuk UAT (atau status sesudahnya)
  inprog   In-Progress Time: waktu di Developing, dijumlahkan atas Task semua Epic (hari kerja)
  effort   Effort Time: waktu di Developing, 1st/2nd Review, Integration, Testing, atas Task (hari kerja)
  resol    Resolution Time: Task dibuat sampai pertama masuk UAT Deployment atau sesudahnya, atas Task (hari kerja)
Proyek dengan proksi nol (pembaruan status sekaligus) dibuang: durasi 0 hari, proksi Task di bawah 2 menit.

Sampel dibentuk dengan menjalankan sel penyiapan notebook 02 (sampai sampel U), jadi kriterianya selalu sama.

    .venv/bin/python notebooks/03-tawosi-durasi.py                 # proksi langkah 2-3: durasi
    .venv/bin/python notebooks/03-tawosi-durasi.py --proksi effort
    .venv/bin/python notebooks/03-tawosi-durasi.py --gambar DIR    # boxplot enam tim terbesar ke DIR
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
PROXIES = {'durasi': 'Durasi Developing-UAT', 'inprog': 'In-Progress Time', 'effort': 'Effort Time',
           'resol': 'Resolution Time'}
EPIC_RANK = ['WAITING', 'FEASIBILITY STUDY', 'PRD', 'TECH DESIGN', 'DEVELOPING', 'INTEGRATION', 'TESTING', 'UAT',
             'STAGING', 'REGRESSION', 'DELIVERING', 'LIVE TESTING', 'DONE']
BINS = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, np.inf]
LABELS = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]       # kelas > 89 diberi nilai Fibonacci berikutnya
MIN_TEAM = 10
MIN_CLASS = 3
ANGLE = 12.5


def sample():
    """Jalankan sel penyiapan notebook 02 sampai sampel U terbentuk; kembalikan namespace-nya."""
    nb = json.loads((ROOT / 'notebooks/02-hasil-bab4.ipynb').read_text())
    ns = {'display': lambda *a, **k: None, '__name__': '__nb02__'}
    import os
    os.chdir(ROOT)
    for c in nb['cells']:
        if c['cell_type'] != 'code':
            continue
        src = ''.join(c['source'])
        exec(src, ns)
        if 'U = P[keep]' in src:
            return ns
    raise RuntimeError('sel pembentuk sampel U tidak ditemukan di notebook 02')


def epic_dev_uat():
    """Per Epic: waktu pertama masuk Developing (atau sesudahnya) dan pertama masuk UAT (atau sesudahnya)."""
    ch = pd.read_csv(ROOT / 'data/raw/jira-20261204/3a_epic_changelog.csv', dtype=str, keep_default_na=False)
    ch = ch[(ch['field'] == 'status') & (ch['created'] != '')].copy()
    ch['t'] = pd.to_datetime(ch['created'].str[:19])
    ch['hid'] = pd.to_numeric(ch['history_id'])
    ch = ch.sort_values(['key', 't', 'hid'])
    rank = {s: i for i, s in enumerate(EPIC_RANK)}
    out = {}
    for k, g in ch.groupby('key', sort=False):
        r = g['to'].str.upper().map(rank).to_numpy()
        t = g['t'].to_numpy()
        s = np.flatnonzero(r >= rank['DEVELOPING'])
        if not len(s):
            continue
        e = np.flatnonzero((r >= rank['UAT']) & (t > t[s[0]]))
        out[k] = (t[s[0]], t[e[0]] if len(e) else np.datetime64('NaT'))
    return pd.DataFrame.from_dict(out, orient='index', columns=['dev', 'uat'])


def project_proxies(ns):
    live, U, J = ns['live'], ns['U'], ns['J']
    ek = live[live['is_epic']][['Project ID', 'Jira Key']].drop_duplicates()
    ek = ek[ek['Project ID'].isin(U['pid'])]
    ek = ek.join(epic_dev_uat(), on='Jira Key').join(J.set_index('jira_key')[['inprog', 'effort', 'resol']],
                                                       on='Jira Key')
    g = ek.groupby('Project ID')
    pp = pd.DataFrame({'n_ep': g.size(), 'n_uat': g['uat'].count(), 'dev': g['dev'].min(), 'uat': g['uat'].max()})
    for k in ('inprog', 'effort', 'resol'):
        pp['n_' + k] = g[k].count()
        pp[k] = g[k].sum(min_count=1).where(pp['n_' + k] == pp['n_ep'])
    ok = pp['n_uat'] == pp['n_ep']
    pp['durasi'] = np.nan
    pp.loc[ok, 'durasi'] = np.busday_count(pp.loc[ok, 'dev'].values.astype('datetime64[D]'),
                                           pp.loc[ok, 'uat'].values.astype('datetime64[D]'))
    pp['durasi'] = pp['durasi'].where(pp['durasi'] > 0)
    for k in ('inprog', 'effort', 'resol'):
        pp[k] = pp[k].where(pp[k] >= 2 / 1440)
    return U.join(pp[list(PROXIES)], on='pid')


# ---------------------------------------------------------------- bantu

def fp(p):
    return '<0,001' if p < .001 else f'{p:.3f}'.replace('.', ',')


def a12(x, y):
    """Vargha-Delaney: peluang nilai x lebih besar daripada nilai y."""
    x, y = np.asarray(x), np.asarray(y)
    r = stats.rankdata(np.concatenate([x, y]))[:len(x)].sum()
    return (r / len(x) - (len(x) + 1) / 2) / len(y)


def md(df):
    return df.to_markdown(index=False, floatfmt='.3f')


def teams(D, col):
    n = D.dropna(subset=[col]).groupby('tim').size()
    return sorted(n[n >= MIN_TEAM].index)


# ---------------------------------------------------------------- langkah 1

def step1(V, ns):
    spearman = ns['spearman']
    print('## Langkah 1 Proksi (RQ1)\n')
    rows = []
    for k, lab in PROXIES.items():
        d = V.dropna(subset=[k])
        rows.append((lab, len(d), ns['iqr'](d[k]), round(spearman(d[k], d['act']), 3),
                     round(spearman(d[k], d['est']), 3)))
    print(md(pd.DataFrame(rows, columns=['proksi', 'proyek', 'median (Q1-Q3), hari kerja', 'rho dengan realisasi',
                                         'rho dengan estimasi'])), '\n')

    D = V.dropna(subset=list(PROXIES))
    tt = teams(D, 'act')
    K = len(PROXIES) * len(tt)
    rows, win_sae, win_rho = [], dict.fromkeys(PROXIES, 0), dict.fromkeys(PROXIES, 0)
    for t in tt:
        g = D[D.tim == t]
        sae = {k: (g[k] - g['act']).abs().sum() for k in PROXIES}
        rho = {k: spearman(g[k], g['act']) for k in PROXIES}
        win_sae[min(sae, key=sae.get)] += 1
        win_rho[max(rho, key=lambda k: -np.inf if np.isnan(rho[k]) else rho[k])] += 1
        row = [t, len(g)]
        for k in PROXIES:
            p = stats.mannwhitneyu(g['act'], g[k], alternative='two-sided').pvalue
            row.append(f"{rho[k]:.2f} | {sae[k]:.0f} | {fp(p)}{'*' if p < .05 / K else ''} ({a12(g['act'], g[k]):.2f})")
        rows.append(row)
    print(f'Per tim (paling sedikit {MIN_TEAM} proyek yang punya keempat proksi; n = {len(D)}). '
          f'Isi sel: rho dengan realisasi | SAE | p Wilcoxon (A12 realisasi > proksi); '
          f'* bermakna pada alfa Bonferroni 0,05/{K}.\n')
    print(md(pd.DataFrame(rows, columns=['tim', 'proyek'] + list(PROXIES.values()))), '\n')
    print('rho terbesar per tim:', {PROXIES[k]: v for k, v in win_rho.items()})
    print('SAE terkecil per tim:', {PROXIES[k]: v for k, v in win_sae.items()})
    print('SAE membandingkan hari kerja dengan orang-hari, jadi hanya bermakna untuk proksi Task;\n'
          'proksi dipilih menurut rho terbesar.\n')
    return max(win_rho, key=win_rho.get)


# ---------------------------------------------------------------- langkah 2

def corr3(x, y):
    return [(f(x, y).statistic, f(x, y).pvalue) for f in (stats.spearmanr, stats.kendalltau, stats.pearsonr)]


def step2(V, px, ns):
    print(f'## Langkah 2 Korelasi estimasi dengan {PROXIES[px]} (RQ2, P1)\n')
    D = V.dropna(subset=[px]).assign(act=lambda d: d[px])        # aktual = proksi
    rows, vals = [], []
    for t in teams(D, px):
        g = D[D.tim == t]
        c = corr3(g['est'], g['act'])
        vals.append([v for v, _ in c])
        rows.append([t, len(g)] + [f'{v:.2f} ({fp(p)})' for v, p in c] + [ns['cohen'](c[0][0])])
    v = np.array(vals)
    for name, f in (('Min', np.min), ('Max', np.max), ('Mean', np.mean), ('SD', np.std)):
        rows.append([name, ''] + [f'{x:.2f}' for x in f(v, axis=0)] + [''])
    print(md(pd.DataFrame(rows, columns=['tim', 'proyek', 'rho Spearman', 'tau Kendall', 'r Pearson', 'label rho'])))
    lab = pd.Series([ns['cohen'](x) for x in v[:, 0]]).value_counts().to_dict()
    print(f'\nlabel Cohen (rho): {lab}; Pearson < Spearman pada {int((v[:, 2] < v[:, 0]).sum())}/{len(v)} tim\n')

    rows = []
    for k in ('satu', 'lintas'):
        g = D[D.grp == k]
        r = ns['spearman'](g['est'], g['act'])
        rows.append((ns['GRP'][k], len(g), round(r, 3), ns['cohen'](r)))
    print(md(pd.DataFrame(rows, columns=['kelompok', 'proyek', 'rho', 'label'])))
    o, p, _ = ns['perm_test'](D, ns['d_rho'])
    k, n = ns['p1_dir'](D)
    print(f'\nP1: delta rho = rho_satu - rho_lintas = {o:.3f}; p permutasi = {p:.4f}; '
          f'tim searah {k}/{n} -> {ns["verdict"](o, p, k, n)}\n')


# ---------------------------------------------------------------- langkah 3

def class_stats(g, px):
    """Statistik proksi per kelas estimasi dan garis ideal Tawosi untuk satu tim."""
    rows = []
    for k, h in g.groupby('kelas', observed=True):
        if len(h) >= MIN_CLASS:
            q1, med, q3 = h[px].quantile([.25, .5, .75])
            rows.append(dict(kelas=int(k), n=len(h), q1=q1, med=med, q3=q3, sw_p=stats.shapiro(h[px]).pvalue))
    cs = pd.DataFrame(rows)
    if cs.empty:
        return cs, np.nan
    base = cs.iloc[0]['med'] / cs.iloc[0]['kelas']            # median proksi per orang-hari, kelas terkecil
    cs['ideal'] = cs['kelas'] * base
    return cs, base


def angle(cs):
    if len(cs) < 2:
        return np.nan
    return np.degrees(np.arctan(np.polyfit(cs['kelas'], cs['med'] / (cs['ideal'] / cs['kelas']), 1)[0]))


def step3(V, px, ns, fig_dir=None):
    print(f'## Langkah 3 Konsistensi estimasi dengan {PROXIES[px]} (RQ3, P2)\n')
    D = V.dropna(subset=[px]).copy()
    D['kelas'] = pd.cut(D['est'], BINS, labels=LABELS)
    rows, sw, base_of = [], [], {}
    for t in teams(D, px):
        cs, base = class_stats(D[D.tim == t], px)
        if cs.empty:
            continue
        base_of[t] = base
        sw += list(cs['sw_p'])
        pos = pd.Series(np.select([cs['q1'] > cs['ideal'], cs['q3'] < cs['ideal']], ['di atas', 'di bawah'], 'dekat'))
        cnt = pos.value_counts()
        small = cs[cs['kelas'] <= 5]
        a_s, a_all = angle(small), angle(cs)
        rows.append([t, len(cs), int(cs.iloc[0]['kelas']), round(base, 2), int(cnt.get('dekat', 0)),
                     int(cnt.get('di atas', 0)), int(cnt.get('di bawah', 0)), cnt.idxmax(),
                     round(a_s, 1), round(a_all, 1), round(abs(a_s - a_all), 1)])
    T = pd.DataFrame(rows, columns=['tim', 'kelas', 'kelas dasar', 'hari per orang-hari', 'dekat', 'di atas garis',
                                    'di bawah garis', 'label tim', 'sudut <= 5', 'sudut semua', 'selisih'])
    print('Garis ideal per tim: nilai kelas x (median proksi kelas dasar / nilai kelas dasar). Sudut dihitung\n'
          'setelah proksi dibagi faktor itu, jadi 45 derajat = garis ideal.\n')
    print(md(T), '\n')
    sw = np.array(sw)
    d = T['selisih'].dropna()
    print(f'Shapiro-Wilk: {int((sw < .05).sum())}/{len(sw)} kelas tidak normal (p < 0,05)')
    print('label tim:', T['label tim'].value_counts().to_dict())
    print(f'selisih sudut > {ANGLE} derajat: {(d > ANGLE).sum()}/{len(d)} tim\n')

    # P2: rasio proksi / garis ideal tim; tim tanpa garis ideal tidak ikut
    C = D[D['tim'].isin(base_of)].copy()
    C['ratio'] = C[px] / (C['est'] * C['tim'].map(base_of))
    rows = []
    for k in ('satu', 'lintas'):
        g = C[C.grp == k]
        q1, m, q3 = g['ratio'].quantile([.25, .5, .75])
        rows.append((ns['GRP'][k], len(g), round(m, 3), f'{q1:.2f}-{q3:.2f}', ns['wilson'](int((g.ratio > 1).sum()), len(g))))
    print(md(pd.DataFrame(rows, columns=['kelompok', 'proyek', 'median rasio proksi/ideal', 'Q1-Q3',
                                         'di atas garis ideal (CI 95%)'])))
    o, p, _ = ns['perm_test'](C, ns['d_med'])
    k, n = ns['team_dir'](C)
    print(f'\nP2: delta = median_lintas - median_satu = {o:.3f}; p permutasi = {p:.4f}; '
          f'tim searah {k}/{n} -> {ns["verdict"](o, p, k, n)}')
    print('Garis ideal dibentuk dari kelas terkecil tim itu, jadi rasio 1 berarti "secepat proyek kecil tim itu\n'
          'per orang-hari", bukan "tepat estimasi".\n')

    if fig_dir:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        six = [t for t in D['tim'].value_counts().index if t in base_of][:6]
        fig, axes = plt.subplots(2, 3, figsize=(13, 7.5))
        for ax, t in zip(axes.ravel(), sorted(six)):
            g = D[D.tim == t]
            cs, _ = class_stats(g, px)
            ax.boxplot([g.loc[g.kelas == k, px] for k in cs['kelas']], tick_labels=list(cs['kelas']),
                       showfliers=False)
            ax.plot(range(1, len(cs) + 1), cs['ideal'], 'r-', marker='D', ms=5, lw=1)
            ax.set(title=f'{t} (n = {len(g)})', xlabel='kelas estimasi (orang-hari)',
                   ylabel=f'{PROXIES[px]} (hari kerja)')
        plt.tight_layout()
        Path(fig_dir).mkdir(parents=True, exist_ok=True)
        out = Path(fig_dir) / f'tawosi-konsistensi-{px}.png'
        fig.savefig(out, dpi=150)
        print(f'gambar: {out}\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--proksi', choices=list(PROXIES) + ['terbaik'], default='durasi',
                    help='proksi untuk langkah 2-3 (terbaik = rho terbesar di langkah 1)')
    ap.add_argument('--gambar', metavar='DIR', help='simpan boxplot konsistensi enam tim terbesar')
    a = ap.parse_args()

    ns = sample()
    V = project_proxies(ns)
    print(f'# Tiga langkah Tawosi dengan proksi Jira\n\nsampel notebook 02: {len(ns["U"]):,} proyek; '
          + '; '.join(f'{PROXIES[k]} {V[k].notna().sum():,}' for k in PROXIES) + '\n')
    best = step1(V, ns)
    px = best if a.proksi == 'terbaik' else a.proksi
    print(f'proksi langkah 2-3: {PROXIES[px]}\n')
    step2(V, px, ns)
    step3(V, px, ns, a.gambar)


if __name__ == '__main__':
    main()
