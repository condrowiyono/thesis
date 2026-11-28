# Buku kode `analysis_dataset.csv`

Dibangkitkan oleh `notebooks/03-seleksi-sampel.ipynb`. Satu baris per proyek OKR pada sampel utama (kriteria S1–S5). Satuan effort: orang-hari. Tidak memuat nama, surel, nama proyek, atau kunci Jira.

| Kolom | Arti |
|---|---|
| `pid` | Kode acak proyek OKR (P0001…). |
| `team` | Kode acak tim pemilik halaman OKR (T01…); tim adalah unit uji. |
| `quarter` | Triwulan halaman OKR, misalnya 2025Q3. |
| `est_md` | Estimasi proyek OKR (orang-hari): jumlah estimasi per peran pengembang dan penguji; peran PM dan bisnis tidak dihitung. |
| `act_md` | Realisasi (orang-hari): Actual Effort halaman OKR dikurangi effort QP seluruh Epic proyek. |
| `diff_md` | Realisasi dikurangi estimasi (orang-hari); positif berarti ada effort tambahan. |
| `ratio` | Realisasi dibagi estimasi. |
| `log_ratio` | ln(realisasi / estimasi); hanya untuk gambar, tidak dipakai pada uji. |
| `cross_site` | True bila assignee pengembang dan penguji seluruh Epic proyek berasal dari dua situs atau lebih. |
| `n_assignees` | Jumlah orang berbeda pada daftar pengembang dan penguji seluruh Epic proyek. |
| `n_epics` | Jumlah Epic Jira yang tertaut ke proyek. |
| `epic_schedule_md` | Estimasi pengembangan dan pengujian Epic ditambah integrasi dan code review (orang-hari); hanya untuk deskripsi. |
| `est_qa_md` | Bagian estimasi proyek OKR pada kolom peran penguji (QA), orang-hari; hanya untuk deskripsi. |
| `epic_qa_md` | Estimasi pengujian (QA) yang dijadwalkan pada seluruh Epic proyek, orang-hari; 0 berarti pengujian tidak dijadwalkan di PMP. |
| `epic_int_cr_md` | Effort integrasi ditambah code review pada seluruh Epic proyek, orang-hari; hanya untuk deskripsi. |
