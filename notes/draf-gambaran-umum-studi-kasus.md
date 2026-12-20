# Draf: Subbab Gambaran Umum Studi Kasus

Draf untuk ditimbang. Belum dimasukkan ke naskah. Tempat yang diusulkan: subbab pertama Bab 4, sebelum
Pengolahan Data. Semua fakta diambil dari naskah yang ada; sumbernya tercantum di bawah draf.

## Teks LaTeX

```latex
%-----------------------------------------------------------------------------%
\section{Gambaran Umum Studi Kasus}
\label{sec:gambaranStudiKasus}
%-----------------------------------------------------------------------------%
Subbab ini menggambarkan perusahaan XYZ sebagai kasus penelitian, yaitu situs kerjanya, proses estimasinya, dan pencatatan datanya.

XYZ adalah perusahaan dompet digital, dan namanya disamarkan.
Tim pengembangnya bekerja di tiga situs, yaitu Indonesia, Singapura, dan Tiongkok.
Pekerjaan satu proyek dapat terbagi di beberapa situs.
Sebagai contoh, \f{back end} dikerjakan di Tiongkok dan \f{front end} dikerjakan di Indonesia (N1-09).
Perbedaan zona waktu antarsitus dinilai tidak signifikan (N1-07).

Pekerjaan pengembangan dikelola dalam proyek OKR per triwulan.
Sebelum triwulan dimulai, \f{Tech Lead} dan \f{QA Lead} mengestimasi setiap proyek OKR dalam orang-hari melalui penilaian ahli.
Estimasi itu dikunci dalam rapat \f{OKR Alignment} dan menjadi dasar alokasi tenaga kerja pada triwulan tersebut.
Dokumen proses memuat dua estimasi lanjutan, yaitu pada studi kelayakan dan pada penjadwalan tugas.
Hanya estimasi pertama yang dikunci, sehingga estimasi itulah yang dianalisis.

Data proyek dicatat pada dua sistem.
Jira mencatat pekerjaan proyek, yang dirinci menjadi \f{Epic}, beserta \f{assignee}-nya.
PMP, sistem manajemen proyek internal yang dibangun di atas Jira, mencatat estimasi dan realisasi \f{effort} setiap proyek.
XYZ tidak memiliki \f{timesheet}, sehingga realisasi di PMP merupakan proksi \f{effort} yang terpakai.

Dalam kasus ini, sebuah proyek disebut proyek lintas situs bila \f{assignee}-nya berasal dari dua situs atau lebih.
Proyek lainnya disebut proyek satu situs.
Sebaran proyek menurut situs disajikan pada Tabel~\ref{tab:kombinasiSitus}.
```

## Sumber setiap fakta

| Fakta | Sumber di naskah |
|---|---|
| Perusahaan dompet digital, nama samaran | bab1.tex, Subbab 1.1 |
| Tiga situs; pekerjaan satu proyek terbagi; contoh back end dan front end (N1-09) | bab1.tex, Subbab 1.1 |
| Zona waktu dinilai tidak signifikan (N1-07) | bab1.tex:136 |
| Proyek OKR per triwulan; estimasi oleh Tech Lead dan QA Lead; dikunci pada OKR Alignment; dasar alokasi | bab1.tex, Subbab 1.1; bab3.tex:236-238 |
| Dua estimasi lanjutan; hanya yang pertama dikunci | bab1.tex, Subbab 1.1; bab3.tex:236 |
| Jira, PMP, tidak ada timesheet, realisasi sebagai proksi | bab1.tex, Subbab 1.1; bab3.tex:243-246 |
| Batasan proyek lintas situs dan satu situs | bab3.tex:256-257 |
| Sebaran proyek menurut situs | Tabel kombinasiSitus, Subbab Deskripsi Sampel |

## Bila draf ini dipakai

- Paragraf kedua Subbab 1.1 (mulai "XYZ mengelola pekerjaan pengembangan") memuat fakta yang sama. Agar satu
  fakta ditulis satu kali, paragraf itu perlu dipendekkan dan merujuk ke subbab ini, atau draf ini yang
  dipendekkan.
- Nomor subbab Bab 4 bergeser satu. Rujukan dengan `\ref` ikut otomatis; penyebutan nomor subbab di slide dan
  skrip presentasi perlu diperiksa.
- Sitasi untuk penilaian ahli (Jørgensen, 2004) sengaja tidak diulang karena sudah ada di Bab 1 dan Bab 3.
