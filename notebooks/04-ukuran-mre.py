"""Ukuran berbasis MRE per kelompok pada sampel Bab 4 (cadangan sidang, tidak masuk naskah).

Membangun ulang sampel U dari sel kode awal notebooks/02-hasil-bab4.ipynb, lalu menghitung
MdMRE, MMRE, PRED(25), BRE, dan arah kesalahan, dengan uji permutasi di dalam tim yang sama.

Singkatan:
  MRE      magnitude of relative error = |realisasi - estimasi| / realisasi
  MdMRE    median magnitude of relative error (median MRE)
  MMRE     mean magnitude of relative error (rata-rata MRE)
  PRED(25) proporsi proyek dengan kesalahan relatif paling besar 25%
  BRE      balanced relative error = |realisasi - estimasi| / min(realisasi, estimasi)
  MdBRE    median BRE

Jalankan dari akar repositori: .venv/bin/python notebooks/04-ukuran-mre.py
Hasil dan cara membacanya: notes/temuan-ukuran-mre.md
"""
import json
import matplotlib; matplotlib.use('Agg')
nb = json.load(open('notebooks/02-hasil-bab4.ipynb'))
display = lambda *a, **k: None
g = {'display': display}
for i, c in enumerate(nb['cells'][:7]):
    if c['cell_type'] == 'code':
        exec(''.join(c['source']), g)
U, perm_test, np, pd = g['U'], g['perm_test'], g['np'], g['pd']
U = U.copy()
U['mre'] = (U['act'] - U['est']).abs() / U['act']          # MRE klasik, pembagi realisasi
U['mer'] = (U['act'] - U['est']).abs() / U['est']          # pembagi estimasi
U['bre'] = (U['act'] - U['est']).abs() / U[['act', 'est']].min(axis=1)
print(len(U), U.grp.value_counts().to_dict())
rows = []
for k, d in [('satu', U[U.grp == 'satu']), ('lintas', U[U.grp == 'lintas']), ('sampel', U)]:
    rows.append((k, len(d), d.mre.median(), d.mre.mean(), (d.mre <= .25).mean(),
                 d.mer.median(), (d.mer <= .25).mean(), d.bre.median(), (d.bre <= .25).mean()))
print(pd.DataFrame(rows, columns=['kel', 'n', 'MdMRE', 'MMRE', 'PRED25(MRE)', 'Md|e|/est', 'PRED25(est)', 'MdBRE', 'PRED25(BRE)']).round(3).to_string())
tests = {
 'MdMRE': lambda df, lab: df.loc[lab == 'lintas', 'mre'].median() - df.loc[lab == 'satu', 'mre'].median(),
 'MMRE': lambda df, lab: df.loc[lab == 'lintas', 'mre'].mean() - df.loc[lab == 'satu', 'mre'].mean(),
 'PRED25(MRE)': lambda df, lab: (df.loc[lab == 'lintas', 'mre'] <= .25).mean() - (df.loc[lab == 'satu', 'mre'] <= .25).mean(),
 'Md|e|/est': lambda df, lab: df.loc[lab == 'lintas', 'mer'].median() - df.loc[lab == 'satu', 'mer'].median(),
 'PRED25(est)': lambda df, lab: (df.loc[lab == 'lintas', 'mer'] <= .25).mean() - (df.loc[lab == 'satu', 'mer'] <= .25).mean(),
 'MdBRE': lambda df, lab: df.loc[lab == 'lintas', 'bre'].median() - df.loc[lab == 'satu', 'bre'].median(),
 'PRED25(BRE)': lambda df, lab: (df.loc[lab == 'lintas', 'bre'] <= .25).mean() - (df.loc[lab == 'satu', 'bre'] <= .25).mean(),
}
for name, f in tests.items():
    o, p, _ = perm_test(U, f)
    print(f'{name:14s} lintas - satu = {o:+.3f}; p permutasi = {p:.4f}')
# arah per tim untuk MdMRE
both = U.groupby('tim')['grp'].nunique(); both = both[both == 2].index
k = sum(U[(U.tim == t) & (U.grp == 'lintas')].mre.median() > U[(U.tim == t) & (U.grp == 'satu')].mre.median() for t in both)
print('tim dengan MdMRE lintas > satu:', k, 'dari', len(both))
# pemeriksaan: angka Bab 4 terulang
print('median rasio', U.groupby('grp').ratio.median().round(3).to_dict())
print('--- arah')
e = U['ratio'] - 1
for k, d in U.groupby('grp'):
    r = d.ratio
    print(k, 'di atas >=25%%: %.3f; di bawah >=25%%: %.3f; meleset: %.3f; median rasio bila di atas: %.3f; bila di bawah: %.3f'
          % ((r >= 1.25).mean(), (r <= .75).mean(), ((r >= 1.25) | (r <= .75)).mean(), r[r > 1].median(), r[r < 1].median()))
for name, f in {
 'meleset di atas': lambda df, lab: (df.loc[lab == 'lintas', 'ratio'] >= 1.25).mean() - (df.loc[lab == 'satu', 'ratio'] >= 1.25).mean(),
 'meleset di bawah': lambda df, lab: (df.loc[lab == 'lintas', 'ratio'] <= .75).mean() - (df.loc[lab == 'satu', 'ratio'] <= .75).mean(),
 'meleset total': lambda df, lab: ((df.loc[lab == 'lintas', 'ratio'] - 1).abs() >= .25).mean() - ((df.loc[lab == 'satu', 'ratio'] - 1).abs() >= .25).mean(),
}.items():
    o, p, _ = perm_test(U, f)
    print(f'{name:18s} lintas - satu = {o:+.3f}; p = {p:.4f}')
