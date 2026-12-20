"""Bangun dataset tersamar untuk repositori replikasi (struktur seperti Tawosi dkk., 2022).

Pemakaian:
    .venv/bin/python data/build_replikasi.py <folder-repositori-replikasi>

Skrip ini menjalankan sel penyiapan data notebooks/02-hasil-bab4.ipynb (pembacaan data, tabel proyek, fungsi
bantu, kriteria S1-S5, estimasi ulang Epic), lalu menulis tiga kelompok berkas CSV ke <folder>/Dataset:

    Penyaringan sampel/proyek.csv     satu baris per proyek sampai 2026/Q2 (kriteria S1-S5, proksi realisasi)
    P1 dan P2/Txx.csv                 satu baris per proyek sampel, satu berkas per tim
    Estimasi ulang Epic/Txx.csv       satu baris per Epic proyek sampel, satu berkas per tim

Keluaran hanya memuat kode acak (tim Txx, proyek Pxxxx atau Xxxxx, Epic Exxxxx) dan angka. Nama orang, e-mail,
nama tim, nama proyek, Project ID, Jira Key, tanggal, dan situs per negara tidak ditulis. Peta kode tidak disimpan.
"""
import json
import os
import shutil
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve() / 'Dataset'
os.chdir(ROOT)

nb = json.load(open(ROOT / 'notebooks/02-hasil-bab4.ipynb'))
cells = [''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code']
ns = {'display': lambda *a, **k: None}
for mark in ('E = pd.read_csv(', 'P = pd.DataFrame(rows)', 'def perm_test(', 'crit = [', 'def reestimate('):
    (src,) = [c for c in cells if mark in c]
    exec(src, ns)
    ns['simpan'] = lambda *a, **k: None          # gambar naskah tidak ditulis ulang

P, U, crit, J, SEED = ns['P'], ns['U'], ns['crit'], ns['J'], ns['SEED']
GRP = ns['GRP']

# ---- kode acak -------------------------------------------------------------------------------------------------
pcode = {p: f'P{i + 1:04d}' for i, p in enumerate(np.random.default_rng(SEED + 1).permutation(U['pid'].to_numpy()))}
rest = P.loc[~P['pid'].isin(U['pid']), 'pid'].to_numpy()
xcode = {p: f'X{i + 1:04d}' for i, p in enumerate(np.random.default_rng(SEED + 2).permutation(rest))}
kode = {**xcode, **pcode}

# ---- 1. penyaringan sampel -------------------------------------------------------------------------------------
s1, s2 = crit[0][1], crit[1][1]
S = pd.DataFrame({
    'Kode_Proyek': P['pid'].map(kode),
    'S1_Data_Dapat_Dipakai': s1.astype(int),
    'S2_Proyek_Selesai': s2.astype(int),
    'Estimasi': P['est'], 'Realisasi': P['act'], 'Jumlah_Epic': P['n_epic'],
    'Jumlah_Effort_Epic': P['epic_sum'], 'Epic_Bersama': P['shared'].astype(int),
    'Jumlah_Assignee': P['n_people'],
})
num_cols = ['Estimasi', 'Realisasi', 'Jumlah_Epic', 'Jumlah_Effort_Epic', 'Epic_Bersama', 'Jumlah_Assignee']
S[num_cols] = S[num_cols].astype(object).where(s1 & s2)       # angka hanya untuk proyek yang lolos S1-S2
S = S.sort_values('Kode_Proyek')

# ---- 2. sampel P1 dan P2 ---------------------------------------------------------------------------------------
D = pd.DataFrame({
    'Urutan': np.arange(1, len(U) + 1),
    'Kode_Proyek': U['pid'].map(pcode).to_numpy(),
    'Tim': U['tim'].to_numpy(),
    'Triwulan': U['cycle'].to_numpy(),
    'Kelompok': U['grp'].map(GRP).to_numpy(),
    'Jumlah_Assignee': U['n_people'].to_numpy(),
    'Estimasi': U['est'].to_numpy(),
    'Realisasi': U['act'].to_numpy(),
    'Realisasi_Tidak_Diubah': U['fixed'].astype('Int64').to_numpy(),
})

# ---- 3. estimasi ulang Epic ------------------------------------------------------------------------------------
ekey, tot_events = ns['ekey'], ns['tot_events']
ee = ekey[ekey['Project ID'].isin(U['pid'])].set_index('Jira Key')
assert ee.index.is_unique
for tag, nama, field in (('dev', 'Dev', 'Estimate Dev Effort (Days)'), ('qa', 'QA', 'Estimate QA Effort (Days)')):
    r, post = ns['reestimate'](field)
    ee[f'Estimasi_{nama}_Saat_Mulai'] = r['at']
    ee[f'Estimasi_{nama}_Akhir'] = r['last'].where(r['changed'], r['at'])
    ee[f'Jumlah_Perubahan_{nama}'] = r['n'].fillna(0).astype(int)
    ee[f'Perubahan_{nama}_Bersama_Total'] = (post.assign(b=post['history_id'].isin(tot_events)).groupby('key')['b'].sum()
                                             .reindex(r.index).fillna(0).astype(int))
    ee[f'Hari_Ke_Perubahan_Pertama_{nama}'] = r['days'].round(4)
ee['In_Progress_Time'] = J.set_index('jira_key')['inprog'].reindex(ee.index)
ecode = {k: f'E{i + 1:05d}' for i, k in enumerate(np.random.default_rng(SEED + 3).permutation(ee.index.to_numpy()))}
tim_of = U.set_index('pid')['tim']
Ep = ee.reset_index()
Ep.insert(0, 'Kode_Epic', Ep['Jira Key'].map(ecode))
Ep.insert(1, 'Kode_Proyek', Ep['Project ID'].map(pcode))
Ep.insert(2, 'Tim', Ep['Project ID'].map(tim_of))
Ep = Ep.drop(columns=['Jira Key', 'Project ID']).sort_values('Kode_Epic')
for c in Ep.columns:
    if c.startswith(('Jumlah_Perubahan', 'Perubahan_')):
        Ep[c] = Ep[c].astype('Int64')

# ---- tulis -----------------------------------------------------------------------------------------------------
if OUT.exists():
    shutil.rmtree(OUT)
for sub in ('Penyaringan sampel', 'P1 dan P2', 'Estimasi ulang Epic'):
    (OUT / sub).mkdir(parents=True)
kw = dict(index=False, na_rep='NULL', encoding='utf-8')
S.to_csv(OUT / 'Penyaringan sampel/proyek.csv', **kw)
for t, g in D.groupby('Tim'):
    g.to_csv(OUT / f'P1 dan P2/{t}.csv', **kw)
for t, g in Ep.groupby('Tim'):
    g.to_csv(OUT / f'Estimasi ulang Epic/{t}.csv', **kw)
print(f'proyek: {len(S):,}; sampel: {len(D):,} proyek, {D["Tim"].nunique()} tim; Epic sampel: {len(Ep):,}')
print('kolom Epic:', list(Ep.columns))
