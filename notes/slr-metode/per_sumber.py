"""Hitung Tabel Alur Seleksi Literatur (Bab 2) per sumber dan per tahap.

Rekaman yang ditemukan di beberapa sumber dihitung pada sumber pertama menurut urutan Bab 2
(ACM, AIS eLibrary, IEEE Xplore, ScienceDirect, Scopus, Semantic Scholar), sehingga baris menjumlah ke total.
Baris penelusuran sitasi diambil dari results.md (248 rujukan + 34 pensitasi; 51 rekaman baru; 11 ke teks
lengkap; 2 lolos; 1 dengan QA >= 12, yaitu Pasuksmit 2022).

Jalankan dari akar repo: .venv/bin/python notes/slr-metode/per_sumber.py
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
SRC = ["acm", "aisel", "ieee", "sciencedirect", "scopus", "semanticscholar"]
RETRIEVED = {"acm": 82, "aisel": 3424, "ieee": 765, "sciencedirect": 343, "scopus": 559, "semanticscholar": 482}
SYNTH = {"tawosi2022relation", "ahmed2026when", "jrgensen2022when", "jrgensen2023improved", "jorgensen2025analyzin"}

ta = pd.read_excel(HERE / "screening.xlsx", "ta")
ft = pd.read_excel(HERE / "screening.xlsx", "ft")
passed_ta = set(ta[ta.final == "include"].id)
passed_ft = set(ft[ft.final == "include"].id)
ta["src"] = ta.databases.apply(lambda s: next(x for x in SRC if x in s))

rows = []
for s in SRC:
    m = ta.src == s
    rows.append({"sumber": s, "identifikasi": RETRIEVED[s], "screening_1": int(m.sum()),
                 "screening_2": int((m & ta.id.isin(passed_ta)).sum()),
                 "screening_3": int((m & ta.id.isin(passed_ft)).sum()),
                 "included": int((m & ta.id.isin(SYNTH)).sum())})
rows.append({"sumber": "penelusuran sitasi", "identifikasi": 248 + 34, "screening_1": 51,
             "screening_2": 11, "screening_3": 2, "included": 1})
t = pd.DataFrame(rows)
t.loc[len(t)] = ["total", *t.iloc[:, 1:].sum()]
print(t.to_string(index=False))
assert t.iloc[-1, 1:].tolist() == [5937, 770, 43, 9, 6]
