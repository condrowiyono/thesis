---
title: "EVALUASI USABILITY DAN REKOMENDASI DESAIN PERBAIKAN ANTARMUKA CHATBOT SOVIA: STUDI KASUS PT ASURANSI JIWA SEQUIS LIFE"
source: "guide/other-works/Contoh KA tentang UI UX - Corry Elsa Noviyanti.pdf"
type: "thesis"
pages: 223
converter: "docling, ocr=regions"
converted: "2026-10-25"
---

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000000_cb84b3f78520da884ed9771e18a8798814c2067c19c0badab659878ff0022bd3.png)

## UNIVERSITAS INDONESIA

# EVALUASI USABILITY DAN REKOMENDASI DESAIN PERBAIKAN ANTARMUKA CHATBOT SOVIA: STUDI KASUS PT ASURANSI JIWA SEQUIS LIFE

## KARYA AKHIR

## CORRY ELSA NOVIYANTI 1906438374

## FAKULTAS ILMU KOMPUTER PROGRAM STUDI MAGISTER TEKNOLOGI INFORMASI JAKARTA JULI 2021

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000001_d83d4924c6347d3d3ff310c3fa2f4eefefeacf8e41cca1b5251b8907327342ed.png)

## UNIVERSITAS INDONESIA

## EVALUASI USABILITY DAN REKOMENDASI DESAIN PERBAIKAN ANTARMUKA CHATBOT SOVIA: STUDI KASUS PT ASURANSI JIWA SEQUIS LIFE

## KARYA AKHIR

## Diajukan sebagai salah satu syarat untuk memperoleh gelar Magister Teknologi Informasi

## CORRY ELSA NOVIYANTI 1906438374

## FAKULTAS ILMU KOMPUTER PROGRAM STUDI MAGISTER TEKNOLOGI INFORMASI JAKARTA

## HALAMAN PERNYATAAN ORISINALITAS

## Karya Akhir ini adalah hasil karya sendiri, dan semua sumber baik yang dikutip maupun dirujuk telah saya nyatakan dengan benar.

## Nama : Corry Elsa Noviyanti NPM : 1906438374 Tanda Tangan : Tanggal :

## HALAMAN PENGESAHAN

Karya Akhir ini diajukan oleh: Nama : Corry Elsa Noviyanti NPM : 1906438374 Program Studi : Magister Teknologi Informasi Judul Karya Akhir : Evaluasi Usability dan Rekomendasi Desain Perbaikan Antarmuka Chatbot SOVIA: Studi Kasus PT Asuransi Jiwa Sequis Life

Telah berhasil dipertahankan di hadapan Dewan Penguji dan diterima sebagai bagian persyaratan yang diperlukan untuk memperoleh gelar Magister Teknologi Informasi pada Program Studi Magister Teknologi Informasi, Fakultas Ilmu Komputer, Universitas Indonesia.

## DEWANG PENGUJI

Pembimbing : Harry B. Santoso, S.Kom., M.Kom., Ph.D. ( )

Pembimbing : Dr. Panca Oktavia Hadi Putra B.Sc., M.Bus ( )

Penguji :

Penguji :

Ditetapkan di : Jakarta Tanggal :

## ABSTRAK

Nama

Program Studi

: Corry Elsa Noviyanti

: Magister Teknologi Informasi

Judul

Pembimbing

: Evaluasi Usability dan Rekomendasi Desain Perbaikan Antarmuka Chatbot SOVIA: Studi Kasus PT Asuransi Jiwa Sequis Life

: 1. Harry B. Santoso, S.Kom., M.Kom., Ph.D.

2. Dr. Panca Oktavia Hadi Putra B.Sc., M.Bus

Perkembangan industri asuransi di Indonesia mendorong PT Asuransi Sequis Life meluncurkan inovasi website Super You untuk memberikan akses asuransi ke masyarakat Indonesia. Hasil riset internal tim Super You menunjukkan bahwa pengguna website membutuhkan pendampingan saat pembelian produk asuransi dan ada pihak yang dapat ditanya mengenai asuransi. Oleh karena itu, Sequis Life meluncurkan sebuah chatbot yang bernama SOVIA. Namun, kondisi saat ini menunjukkan bahwa sesi yang mengakses SOVIA hingga ke pembayaran selesai mengalami penurunan. Hal tersebut juga didukung oleh hasil wawancara dengan Head of Digital Super You. Tujuan dari penelitian ini adalah melakukan evaluasi usability dari chatbot SOVIA kemudian menyusun perancangan rekomendasi perbaikan chatbot SOVIA. Penelitian ini menggunakan pendekatan user-centered design untuk memastikan perancangan sesuai dengan kebutuhan pengguna. Penelitian ini merupakan mixed methods research dengan pengumpulan data kuantitatif dilakukan menggunakan kuesioner dari yang terdiri dari User Experience Questionnaire (UEQ) dan Chatbot Usability Questionnaire (CUQ) dan menghasilkan 17 kelompok isu. Pada penelitian ini juga dilakukan adaptasi CUQ ke dalam Bahasa Indonesia dengan pendekatan cross-cultural adaptation. Metode kualitatif dilakukan dengan usability testing kepada 16 responden yang dipilih dari 100 responden kuesioner daring dan menghasilkan 40 kelompok isu. Hasil dari penggabungan dan eliminasi kelompok adalah 25 kelompok permasalahan yang telah dipetakan ke dalam prinsip heuristic evaluation of conversational design dan menghasilkan 25 rekomendasi solusi perbaikan yang dipetakan ke prinsip Shneiderman's eight golden rules. Hasil solusi perbaikan kemudian dievaluasi oleh 16 responden usability testing dengan wawancara kontekstual dan kuesioner daring yang terdiri UEQ dan CUQ. Hasil evaluasi menunjukkan peningkatan signifikan pada skor CUQ dari 55,8 ± 11.4 menjadi 75,5 ± 10,3. Hasil evaluasi UEQ menunjukkan peningkatan untuk setiap skala UEQ menjadi baik dan di atas rata-rata. Untuk meningkatkan usability dari chatbot SOVIA ke level yang lebih baik atau sempurna, manajemen PT Asuransi Sequis Life dapat menyusun proses transisi dari fitur Tanya SOVIA dalam chatbot SOVIA ke tim customer service yang lebih memudahkan pengguna.

Kata kunci: usability testing, conversational UX design, chatbot, User Experience Questionnaire (UEQ), Chatbot Usability Questionnaire (CUQ), heuristic evaluation of conversational design, Shneiderman's Eight Golden Rules

Universitas Indonesia

## ABSTRACT

Name

: Corry Elsa Noviyanti

Study Program : Master of Information Technology

Title

Counsellor

: Usability Evaluation and Interface Design Improvement Recommendation of Chatbot SOVIA: A Case Study of PT Asuransi Jiwa Sequis Life

: 1. Harry B. Santoso, S.Kom., M.Kom., Ph.D. 2. Dr. Panca Oktavia Hadi Putra B.Sc., M.Bus

The development of the insurance industry in Indonesia prompted PT Asuransi Sequis Life to launch the innovation of Super You website to provide insurance access to the people of Indonesia. The results of the Super You team's internal research show that website users need assistance when purchasing insurance products and there are parties who can be asked about insurance. Therefore, Sequis Life launched a chatbot called SOVIA. However, current conditions indicate that sessions accessing SOVIA until completed payment have decreased. This is also supported by the results of an interview with the Head of Digital Super You. The purpose of this study is to evaluate the usability of the SOVIA chatbot and then develop a design recommendation for the improvement of the SOVIA. This study uses a user-centered design approach to ensure that the design meets the user's needs. This research is a mixed methods research with quantitative data collection carried out using a questionnaire consisting of the User Experience Questionnaire (UEQ) and the Chatbot Usability Questionnaire (CUQ) and resulted in 17 issue groups. In this study, adaptation of CUQ into Indonesian was also carried out using a cross-cultural adaptation approach. The qualitative method was carried out by usability testing on 16 respondents who were selected from 100 online questionnaire respondents and produced 40 issue groups. The results of combining and eliminating groups are 25 groups of problems that have been mapped into the heuristic evaluation of conversational design principles and resulted in 25 recommendations for improvement solutions that are mapped to the principle of Shneiderman's eight golden rules. The results of the improvement solutions were then evaluated by 16 usability testing respondents with contextual interviews and online questionnaires consisting of UEQ and CUQ. The evaluation results showed a significant increase in the CUQ score from 55.8 ± 11.4 to 75.5 ± 10.3. The results of the UEQ evaluation show an increase for each UEQ scale to be good and above average. To improve the usability of the SOVIA to a better or excellent level, management of PT Asuransi Sequis Life can arrange the transition processes from the Ask SOVIA feature in the SOVIA chatbot to a customer service team that makes it easier for users.

Keyword: usability testing, conversational UX design, chatbot, User Experience Questionnaire (UEQ), Chatbot Usability Questionnaire (CUQ), heuristic evaluation of conversational design, Shneiderman's eight golden rules

## DAFTAR ISI

| HALAMAN PERNYATAAN ORISINALITAS ............................................................                                                                                                          | HALAMAN PERNYATAAN ORISINALITAS ............................................................                                                                                                          | HALAMAN PERNYATAAN ORISINALITAS ............................................................                                                                                                          | iii                                                                                                                                                                                                   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HALAMAN PENGESAHAN .........................................................................................                                                                                          | HALAMAN PENGESAHAN .........................................................................................                                                                                          | HALAMAN PENGESAHAN .........................................................................................                                                                                          | iv                                                                                                                                                                                                    |
| ABSTRAK .......................................................................................................................                                                                       | ABSTRAK .......................................................................................................................                                                                       | ABSTRAK .......................................................................................................................                                                                       | v                                                                                                                                                                                                     |
| ABSTRACT ....................................................................................................................                                                                         | ABSTRACT ....................................................................................................................                                                                         | ABSTRACT ....................................................................................................................                                                                         | vi                                                                                                                                                                                                    |
| DAFTAR ISI ..................................................................................................................                                                                         | DAFTAR ISI ..................................................................................................................                                                                         | DAFTAR ISI ..................................................................................................................                                                                         | vii                                                                                                                                                                                                   |
| DAFTAR GAMBAR .......................................................................................................                                                                                 | DAFTAR GAMBAR .......................................................................................................                                                                                 | DAFTAR GAMBAR .......................................................................................................                                                                                 | ix                                                                                                                                                                                                    |
| DAFTAR TABEL ...........................................................................................................                                                                              | DAFTAR TABEL ...........................................................................................................                                                                              | DAFTAR TABEL ...........................................................................................................                                                                              | xi                                                                                                                                                                                                    |
| DAFTAR LAMPIRAN .................................................................................................                                                                                     | DAFTAR LAMPIRAN .................................................................................................                                                                                     | DAFTAR LAMPIRAN .................................................................................................                                                                                     | xiii                                                                                                                                                                                                  |
| BAB I PENDAHULUAN .............................................................................................                                                                                       | BAB I PENDAHULUAN .............................................................................................                                                                                       | BAB I PENDAHULUAN .............................................................................................                                                                                       | 14                                                                                                                                                                                                    |
| 1.1                                                                                                                                                                                                   | Latar Belakang .................................................................................................                                                                                      | Latar Belakang .................................................................................................                                                                                      | 14                                                                                                                                                                                                    |
| 1.2                                                                                                                                                                                                   | Rumusan Masalah ............................................................................................                                                                                          | Rumusan Masalah ............................................................................................                                                                                          | 18                                                                                                                                                                                                    |
| 1.3                                                                                                                                                                                                   | Pertanyaan Penelitian .......................................................................................                                                                                         | Pertanyaan Penelitian .......................................................................................                                                                                         | 26                                                                                                                                                                                                    |
| 1.4                                                                                                                                                                                                   | Tujuan Penelitian .............................................................................................                                                                                       | Tujuan Penelitian .............................................................................................                                                                                       | 26                                                                                                                                                                                                    |
| 1.5                                                                                                                                                                                                   | Manfaat Penelitian ...........................................................................................                                                                                        | Manfaat Penelitian ...........................................................................................                                                                                        | 27                                                                                                                                                                                                    |
| 1.6                                                                                                                                                                                                   | Ruang Lingkup Penelitian ...............................................................................                                                                                              | Ruang Lingkup Penelitian ...............................................................................                                                                                              | 27                                                                                                                                                                                                    |
| 1.7                                                                                                                                                                                                   | Sistematika Penulisan Penelitian .....................................................................                                                                                                | Sistematika Penulisan Penelitian .....................................................................                                                                                                | 27                                                                                                                                                                                                    |
| BAB II                                                                                                                                                                                                | TINJAUAN PUSTAKA ...................................................................................                                                                                                  | TINJAUAN PUSTAKA ...................................................................................                                                                                                  | 28                                                                                                                                                                                                    |
| 2.1                                                                                                                                                                                                   | Metodologi Pemilihan Literatur .......................................................................                                                                                                | Metodologi Pemilihan Literatur .......................................................................                                                                                                | 28                                                                                                                                                                                                    |
| 2.1.1 Pertanyaan Penelitian pada Systematic Literature Review .......................                                                                                                                 | 2.1.1 Pertanyaan Penelitian pada Systematic Literature Review .......................                                                                                                                 | 2.1.1 Pertanyaan Penelitian pada Systematic Literature Review .......................                                                                                                                 | 28                                                                                                                                                                                                    |
| 2.1.2                                                                                                                                                                                                 | Pencarian Database Penelitian dan Kata                                                                                                                                                                | Kunci                                                                                                                                                                                                 | ....................................... 28                                                                                                                                                            |
| 2.1.3 Kriteria Pencarian .....................................................................................                                                                                        | 2.1.3 Kriteria Pencarian .....................................................................................                                                                                        | 2.1.3 Kriteria Pencarian .....................................................................................                                                                                        | 29                                                                                                                                                                                                    |
| 2.1.4 Hasil Pencarian .........................................................................................                                                                                       | 2.1.4 Hasil Pencarian .........................................................................................                                                                                       | 2.1.4 Hasil Pencarian .........................................................................................                                                                                       | 30                                                                                                                                                                                                    |
| 2.2                                                                                                                                                                                                   | Digital Personal Assistant ................................................................................                                                                                           | Digital Personal Assistant ................................................................................                                                                                           | 34                                                                                                                                                                                                    |
| 2.3                                                                                                                                                                                                   | Desain Interaksi ...............................................................................................                                                                                      | Desain Interaksi ...............................................................................................                                                                                      | 37                                                                                                                                                                                                    |
| 2.4                                                                                                                                                                                                   | User-Centered Design ......................................................................................                                                                                           | User-Centered Design ......................................................................................                                                                                           | 39                                                                                                                                                                                                    |
| 2.5                                                                                                                                                                                                   | Conversational UX Design ..............................................................................                                                                                               | Conversational UX Design ..............................................................................                                                                                               | 41                                                                                                                                                                                                    |
| 2.6                                                                                                                                                                                                   | Heuristic Evaluation of Conversational Design ...............................................                                                                                                         | Heuristic Evaluation of Conversational Design ...............................................                                                                                                         | 46                                                                                                                                                                                                    |
| 2.7                                                                                                                                                                                                   | Analisis Tugas ..................................................................................................                                                                                     | Analisis Tugas ..................................................................................................                                                                                     | 49                                                                                                                                                                                                    |
| 2.8                                                                                                                                                                                                   | Shneiderman's Eight Golden Rules of Interface Design ..................................                                                                                                               | Shneiderman's Eight Golden Rules of Interface Design ..................................                                                                                                               | 50                                                                                                                                                                                                    |
| 2.9                                                                                                                                                                                                   | Evaluasi Usability ............................................................................................                                                                                       | Evaluasi Usability ............................................................................................                                                                                       | 51                                                                                                                                                                                                    |
| 2.9.1 Usability Testing .......................................................................................                                                                                       | 2.9.1 Usability Testing .......................................................................................                                                                                       | 2.9.1 Usability Testing .......................................................................................                                                                                       | 51                                                                                                                                                                                                    |
| 2.9.2 Usability Questionnaire ............................................................................                                                                                            | 2.9.2 Usability Questionnaire ............................................................................                                                                                            | 2.9.2 Usability Questionnaire ............................................................................                                                                                            | 52                                                                                                                                                                                                    |
|                                                                                                                                                                                                       |                                                                                                                                                                                                       | Cross-Cultural Adaptation                                                                                                                                                                             | 55                                                                                                                                                                                                    |
| 2.10 ...............................................................................                                                                                                                  | 2.10 ...............................................................................                                                                                                                  | 2.10 ...............................................................................                                                                                                                  | 56                                                                                                                                                                                                    |
| 2.11 Penelitian Sebelumnya .....................................................................................                                                                                      | 2.11 Penelitian Sebelumnya .....................................................................................                                                                                      | 2.11 Penelitian Sebelumnya .....................................................................................                                                                                      | .............. 56                                                                                                                                                                                     |
| 2.11.1                                                                                                                                                                                                | 2.11.1                                                                                                                                                                                                | Penelitian Evaluasi Usability dari Chatbot Layanan Kesehatan                                                                                                                                          |                                                                                                                                                                                                       |
| 2.11.2                                                                                                                                                                                                | 2.11.2                                                                                                                                                                                                | Penelitian Usability Test dari Chatbot Kesehatan Mental ........................                                                                                                                      | 57                                                                                                                                                                                                    |
| 2.11.3 Penelitian Perancangan, Implementasi dan Evaluasi Chatbot untuk                                                                                                                                | 2.11.3 Penelitian Perancangan, Implementasi dan Evaluasi Chatbot untuk                                                                                                                                | 2.11.3 Penelitian Perancangan, Implementasi dan Evaluasi Chatbot untuk                                                                                                                                | 2.11.3 Penelitian Perancangan, Implementasi dan Evaluasi Chatbot untuk                                                                                                                                |
| Penyebaran Berita ................................................................................................... 58 2.11.4 Penelitian Pengembangan dan Evaluasi Usability dari Chatbot Pelatihan | Penyebaran Berita ................................................................................................... 58 2.11.4 Penelitian Pengembangan dan Evaluasi Usability dari Chatbot Pelatihan | Penyebaran Berita ................................................................................................... 58 2.11.4 Penelitian Pengembangan dan Evaluasi Usability dari Chatbot Pelatihan | Penyebaran Berita ................................................................................................... 58 2.11.4 Penelitian Pengembangan dan Evaluasi Usability dari Chatbot Pelatihan |
| Kesehatan Gaya Hidup ............................................................................................                                                                                     | Kesehatan Gaya Hidup ............................................................................................                                                                                     | Kesehatan Gaya Hidup ............................................................................................                                                                                     | 59                                                                                                                                                                                                    |
| 2.11.5 Penelitian Pengembangan dan Evaluasi dari Personalized Chatbot ........                                                                                                                        | 2.11.5 Penelitian Pengembangan dan Evaluasi dari Personalized Chatbot ........                                                                                                                        | 2.11.5 Penelitian Pengembangan dan Evaluasi dari Personalized Chatbot ........                                                                                                                        | 59                                                                                                                                                                                                    |
| 2.11.6                                                                                                                                                                                                | 2.11.6                                                                                                                                                                                                | Penelitian Perancangan dan Evaluasi Agen Percakapan untuk Peningkatan                                                                                                                                 |                                                                                                                                                                                                       |
| Kesadaran Kesehatan ..............................................................................................                                                                                    | Kesadaran Kesehatan ..............................................................................................                                                                                    | Kesadaran Kesehatan ..............................................................................................                                                                                    | 60                                                                                                                                                                                                    |
| 2.12 Kerangka Teoretis ............................................................................................                                                                                   | 2.12 Kerangka Teoretis ............................................................................................                                                                                   | 2.12 Kerangka Teoretis ............................................................................................                                                                                   | 61                                                                                                                                                                                                    |

Universitas Indonesia

| BAB III METODOLOGI PENELITIAN ......................................................................                                                      | BAB III METODOLOGI PENELITIAN ......................................................................                                                      | BAB III METODOLOGI PENELITIAN ......................................................................                                                      | 64                                                                                                 |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| 3.1                                                                                                                                                       | Desain Penelitian .............................................................................................                                           | Desain Penelitian .............................................................................................                                           | 64                                                                                                 |
| 3.2                                                                                                                                                       | Tahapan Penelitian ...........................................................................................                                            | Tahapan Penelitian ...........................................................................................                                            | 66                                                                                                 |
| 3.3                                                                                                                                                       | Instrumen Penelitian                                                                                                                                      | Instrumen Penelitian                                                                                                                                      | ........................................................................................ 70        |
| 3.3.1                                                                                                                                                     | 3.3.1                                                                                                                                                     | User Experience Questionnaire (UEQ) ....................................................                                                                  | 71                                                                                                 |
| 3.3.2                                                                                                                                                     | 3.3.2                                                                                                                                                     | Chatbot Usability Questionnaire (CUQ) ..................................................                                                                  | 71                                                                                                 |
| 3.3.3                                                                                                                                                     | 3.3.3                                                                                                                                                     | Open-ended Question                                                                                                                                       | ............................................................................... 74                 |
| 3.3.4                                                                                                                                                     | 3.3.4                                                                                                                                                     | Skenario Tugas                                                                                                                                            | ......................................................................................... 75       |
| 3.4 Metode Pengumpulan Data                                                                                                                               | 3.4 Metode Pengumpulan Data                                                                                                                               | 3.4 Metode Pengumpulan Data                                                                                                                               | .............................................................................. 76                  |
| 3.5                                                                                                                                                       | Metode Pengolahan Data .................................................................................                                                  | Metode Pengolahan Data .................................................................................                                                  | 77                                                                                                 |
| 3.6                                                                                                                                                       | Jadwal Penelitian .............................................................................................                                           | Jadwal Penelitian .............................................................................................                                           | 79                                                                                                 |
| BAB IV PROFIL PERUSAHAAN ...............................................................................                                                  | BAB IV PROFIL PERUSAHAAN ...............................................................................                                                  | BAB IV PROFIL PERUSAHAAN ...............................................................................                                                  | 80                                                                                                 |
| 4.1                                                                                                                                                       | PT Asuransi Jiwa Sequis Life                                                                                                                              | PT Asuransi Jiwa Sequis Life                                                                                                                              | .......................................................................... 80                      |
| 4.2                                                                                                                                                       | Chatbot Sequis Online Virtual Assistant (SOVIA) .........................................                                                                 | Chatbot Sequis Online Virtual Assistant (SOVIA) .........................................                                                                 | 83                                                                                                 |
| BAB                                                                                                                                                       | V ANALISIS DAN PEMBAHASAN ..................................................................                                                              | V ANALISIS DAN PEMBAHASAN ..................................................................                                                              | 88                                                                                                 |
| 5.1                                                                                                                                                       | Pengumpulan Data ...........................................................................................                                              | Pengumpulan Data ...........................................................................................                                              | 88                                                                                                 |
| 5.2 Deskripsi Responden .......................................................................................                                           | 5.2 Deskripsi Responden .......................................................................................                                           | 5.2 Deskripsi Responden .......................................................................................                                           | 89                                                                                                 |
| 5.2.1 Responden Kuesioner Usability ...............................................................                                                       | 5.2.1 Responden Kuesioner Usability ...............................................................                                                       | 5.2.1 Responden Kuesioner Usability ...............................................................                                                       | 89                                                                                                 |
| 5.2.2 Responden Usability Testing ....................................................................                                                    | 5.2.2 Responden Usability Testing ....................................................................                                                    | 5.2.2 Responden Usability Testing ....................................................................                                                    | 92                                                                                                 |
| 5.3 Analisis Hasil Kuesioner UEQ dan CUQ ........................................................                                                         | 5.3 Analisis Hasil Kuesioner UEQ dan CUQ ........................................................                                                         | 5.3 Analisis Hasil Kuesioner UEQ dan CUQ ........................................................                                                         | 95                                                                                                 |
| 5.3.1 Responden Kuesioner Usability ...............................................................                                                       | 5.3.1 Responden Kuesioner Usability ...............................................................                                                       | 5.3.1 Responden Kuesioner Usability ...............................................................                                                       | 96                                                                                                 |
| 5.3.2 Responden Usability Testing ....................................................................                                                    | 5.3.2 Responden Usability Testing ....................................................................                                                    | 5.3.2 Responden Usability Testing ....................................................................                                                    | 98                                                                                                 |
| 5.4                                                                                                                                                       | Analisis Hasil Usability Testing ....................................................................                                                     | Analisis Hasil Usability Testing ....................................................................                                                     | 100                                                                                                |
| 5.5                                                                                                                                                       | Identifikasi Masalah SOVIA                                                                                                                                | Identifikasi Masalah SOVIA                                                                                                                                | ......................................................................... 102                      |
| 5.6                                                                                                                                                       | Perancangan Rekomendasi Perbaikan Desain Antarmuka ............................                                                                           | Perancangan Rekomendasi Perbaikan Desain Antarmuka ............................                                                                           | 105                                                                                                |
| 5.7 Perancangan Alur Percakapan Perbaikan ......................................................                                                          | 5.7 Perancangan Alur Percakapan Perbaikan ......................................................                                                          | 5.7 Perancangan Alur Percakapan Perbaikan ......................................................                                                          | 114                                                                                                |
| 5.8 Perancangan Purwarupa Perbaikan ................................................................                                                      | 5.8 Perancangan Purwarupa Perbaikan ................................................................                                                      | 5.8 Perancangan Purwarupa Perbaikan ................................................................                                                      | 118                                                                                                |
| 5.8.1 Skenario Tugas 1                                                                                                                                    | 5.8.1 Skenario Tugas 1                                                                                                                                    | 5.8.1 Skenario Tugas 1                                                                                                                                    | .................................................................................... 118           |
| 5.8.2 Skenario Tugas 2 ....................................................................................                                               | 5.8.2 Skenario Tugas 2 ....................................................................................                                               | 5.8.2 Skenario Tugas 2 ....................................................................................                                               | 126                                                                                                |
| 5.8.3 Skenario Tugas 3 dan 9                                                                                                                              | 5.8.3 Skenario Tugas 3 dan 9                                                                                                                              | 5.8.3 Skenario Tugas 3 dan 9                                                                                                                              | ......................................................................... 128                      |
| 5.8.4 Skenario Tugas 4 dan 10 .......................................................................                                                     | 5.8.4 Skenario Tugas 4 dan 10 .......................................................................                                                     | 5.8.4 Skenario Tugas 4 dan 10 .......................................................................                                                     | 131                                                                                                |
| 5.8.5 Skenario Tugas 5 ....................................................................................                                               | 5.8.5 Skenario Tugas 5 ....................................................................................                                               | 5.8.5 Skenario Tugas 5 ....................................................................................                                               | 138                                                                                                |
| 5.8.6 Skenario Tugas 6 dan 11 ........................................................................                                                    | 5.8.6 Skenario Tugas 6 dan 11 ........................................................................                                                    | 5.8.6 Skenario Tugas 6 dan 11 ........................................................................                                                    | 142                                                                                                |
| 5.8.7 Skenario Tugas 7 ....................................................................................                                               | 5.8.7 Skenario Tugas 7 ....................................................................................                                               | 5.8.7 Skenario Tugas 7 ....................................................................................                                               | 145                                                                                                |
| 5.8.8 Skenario Tugas 12 dan 13 ......................................................................                                                     | 5.8.8 Skenario Tugas 12 dan 13 ......................................................................                                                     | 5.8.8 Skenario Tugas 12 dan 13 ......................................................................                                                     | 147                                                                                                |
| 5.9 Evaluasi Purwarupa .....................................................................................................                              | 5.9 Evaluasi Purwarupa .....................................................................................................                              | Perbaikan                                                                                                                                                 | ...................................................................... 152                         |
| BAB VI PENUTUP                                                                                                                                            | BAB VI PENUTUP                                                                                                                                            | BAB VI PENUTUP                                                                                                                                            | 155                                                                                                |
| 6.1 Kesimpulan ....................................................................................................                                       | 6.1 Kesimpulan ....................................................................................................                                       | 6.1 Kesimpulan ....................................................................................................                                       | 155                                                                                                |
| 6.2 Saran ..............................................................................................................                                  | 6.2 Saran ..............................................................................................................                                  | 6.2 Saran ..............................................................................................................                                  | 157                                                                                                |
| 6.2.1 Saran untuk Pengembang Chatbot 6.2.2                                                                                                                | 6.2.1 Saran untuk Pengembang Chatbot 6.2.2                                                                                                                | SOVIA Saran untuk Manajemen PT Asuransi                                                                                                                   | ............................................ 157 Sequis Life ................................. 157 |
|                                                                                                                                                           |                                                                                                                                                           |                                                                                                                                                           | ............................................................ 158                                   |
| 6.2.3 Saran untuk Peneliti Selanjutnya DAFTAR PUSTAKA ................................................................................................... | 6.2.3 Saran untuk Peneliti Selanjutnya DAFTAR PUSTAKA ................................................................................................... | 6.2.3 Saran untuk Peneliti Selanjutnya DAFTAR PUSTAKA ................................................................................................... | 159                                                                                                |

## DAFTAR GAMBAR

| Gambar 1.1 Pertumbuhan Fintech di Indonesia .............................................................             | 14                                                                                         |
|-----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| Gambar 1.2 Penggunaan Produk Fintech di Indonesia ..................................................                  | 15                                                                                         |
| Gambar 1.3 Persentase Inklusi Keuangan Berdasarkan Sektor Jasa Keuangan .............                                 | 16                                                                                         |
| Gambar 1.4 Penetrasi dan Densitas Asuransi Indonesia                                                                  | ................................................ 17                                        |
| Gambar 1.5 Hasil Customer Research PT. Asuransi Jiwa Sequis Life ..........................                           | 20                                                                                         |
| Gambar 1.6 Diagram Ishikawa untuk Perumusan Akar Masalah Chatbot SOVIA........                                        | 23                                                                                         |
| Gambar 2.1 Hasil Pencarian dengan Kata Kunci Pertama .............................................                    | 29                                                                                         |
| Gambar 2.2 Pencarian dengan Kata Kunci Kedua (IEEE Xplore) .................................                          | 30                                                                                         |
| Gambar 2.3 Pencarian dengan Kata Kunci Kedua (Scopus) ..........................................                      | 31                                                                                         |
| Gambar 2.4 Tahapan Hasil Pencarian Dokumen Sesuai SLR ........................................                        | 32                                                                                         |
| Gambar 2.5 Siklus Hidup Desain Interaksi                                                                              | .................................................................... 37                    |
| Gambar 2.6 Proses User-centered design.......................................................................         | 40                                                                                         |
| Gambar 2.7 Contoh Alur Percakapan Pro-active Dialogue                                                                 | ........................................... 45                                             |
| Gambar 2.8 Daftar Pertanyaan UEQ ..............................................................................       | 53                                                                                         |
| Gambar 2.9 Kerangka Teoretis                                                                                          | ....................................................................................... 63 |
| Gambar 3.1 Tahapan Penelitian......................................................................................   | 69                                                                                         |
| Gambar 3.2 Jadwal Penelitian ........................................................................................ | 79                                                                                         |
| Gambar 4.1 Contoh Screen As-Is Modul Pengisian Informasi Awal .............................                           | 84                                                                                         |
| Gambar 4.2 Contoh Screen As-Is Modul Pemilihan Produk Asuransi ...........................                            | 85                                                                                         |
| Gambar 4.3 Contoh Screen As-Is Modul Pengisian Informasi Tambahan ....................                                | 86                                                                                         |
| Gambar 4.4 Contoh Screen As-Is Modul Verifikasi dan Pembayaran ...........................                            | 87                                                                                         |
| Gambar 5.1 Persentase Jenis Kelamin Responden Kuesioner .......................................                       | 90                                                                                         |
| Gambar 5.2 Persentase Usia Responden Kuesioner                                                                        | ....................................................... 90                                 |
| Gambar 5.3 Persentase Profesi Responden Kuesioner                                                                     | ................................................... 91                                     |
| Gambar 5.4 Persentase Kepemilikan Asuransi Responden Kuesioner ..........................                             | 92                                                                                         |
| Gambar 5.5 Persentase Pembelian Asuransi Online Responden Kuesioner ..................                                | 92                                                                                         |
| Gambar 5.6 Persentase Jenis Kelamin Responden Usability Testing ............................                          | 93                                                                                         |
| Gambar 5.7 Persentase Usia Responden Usability Testing ............................................                   | 94                                                                                         |
| Gambar 5.8 Persentase Profesi Responden Usability Testing ........................................                    | 94                                                                                         |
| Gambar 5.9 Persentase Kepemilikan Asuransi Responden Usability Testing ...............                                | 95                                                                                         |
| Gambar 5.10 Persentase Pembelian Asuransi Online Responden Usability Testing                                          | ..... 95                                                                                   |
| Gambar 5.11 Nilai Benchmark dari Responden Kuesioner Usability ............................                           | 96                                                                                         |
| Gambar 5.12 Skor CUQ dari Responden Kuesioner Usability                                                               | ...................................... 98                                                  |
| Gambar 5.13 Nilai Benchmark dari Responden Usability Testing ................................                         | 99                                                                                         |
| Gambar 5.14 Skor CUQ dari Responden Usability Testing .........................................                       | 100                                                                                        |
| Gambar 5.15 Persentase Permasalahan yang ditemukan dari Open-Ended Questions                                          | 102                                                                                        |
| Gambar 5.16 Persentase Permasalahan yang ditemukan dari Usability Testing ..........                                  | 103                                                                                        |
| Gambar 5.17 Alur Awal Percakapan Chatbot SOVIA Setelah Perbaikan ...................                                  | 115                                                                                        |
| Gambar 5.18 As-Is Screen Tugas 1 ..............................................................................       | 120                                                                                        |
| Gambar 5.19 To-Be Screen Awal Percakapan Chatbot SOVIA ..................................                             | 121                                                                                        |
| Gambar 5.20 To-Be Screen Fitur Tanya SOVIA ..........................................................                 | 123                                                                                        |
| Gambar 5.21 As-is Screen Pertanyaan Tanggal Lahir ..................................................                  | 125                                                                                        |

Universitas Indonesia

| Gambar 5.22 As-is Screen Pengisian Tanggal Lahir ....................................................        |   125 |
|--------------------------------------------------------------------------------------------------------------|-------|
| Gambar 5.23 To-Be Screen Pengisian Tanggal Lahir ..................................................          |   126 |
| Gambar 5.24 As-Is Screen Pengisian Tujuan Perlindungan Asuransi ..........................                   |   127 |
| Gambar 5.25 To-Be Screen Pengisian Tujuan Perlindungan Asuransi ........................                     |   128 |
| Gambar 5.26 As-Is Screen Rekomendasi Produk Asuransi ..........................................              |   130 |
| Gambar 5.27 To-Be Screen Rekomendasi Produk Asuransi ........................................                |   130 |
| Gambar 5.28 As-Is Screen Pilihan Aksi Rekomendasi Produk ....................................                |   133 |
| Gambar 5.29 To-Be Screen Pilihan Aksi Rekomendasi dan Penjelasan Produk .........                            |   134 |
| Gambar 5.30 As-Is Screen Sebelum Pemilihan Opsi Rekomendasikan Produk Lain ..                                |   136 |
| Gambar 5.31 As-Is Screen Setelah Pemilihan Opsi Rekomendasikan Produk Lain ....                              |   136 |
| Gambar 5.32 To-Be Screen Pemilihan Opsi Rekomendasikan Produk Lain ...............                           |   137 |
| Gambar 5.33 As-Is Screen Pengisian Alamat ...............................................................    |   139 |
| Gambar 5.34 As-Is Screen Setelah Melanjutkan Pengisian Alamat .............................                  |   140 |
| Gambar 5.35 To-Be Screen Pengisian Alamat .............................................................      |   141 |
| Gambar 5.36 As-Is Screen Pengisian Nomor KTP .......................................................         |   143 |
| Gambar 5.37 As-Is Screen Pesan Validasi Nomor KTP ...............................................            |   144 |
| Gambar 5.38 To-Be Screen Pengisian Nomor KTP .....................................................           |   144 |
| Gambar 5.39 As-Is Screen Sebelum Login ...................................................................   |   146 |
| Gambar 5.40 As-Is Screen Setelah Login ..................................................................... |   146 |
| Gambar 5.41 To-Be Screen Sebelum dan Setelah Login..............................................             |   147 |
| Gambar 5.42 As-Is Screen Verifikasi dan Pembayaran ................................................          |   150 |
| Gambar 5.43 To-Be Screen Verifikasi dan Pembayaran ..............................................            |   151 |
| Gambar 5.44 Grafik Benchmark Mean Score UEQ untuk Purwarupa Perbaikan ........                               |   153 |
| Gambar 5.45 Skor CUQ untuk Purwarupa Perbaikan ..................................................            |   154 |

## DAFTAR TABEL

| Tabel 1.1 Realisasi Return on Ad Spend Website Super You .........................................                                                                                                                        | 19                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Tabel 1.2 Konversi Visitor ke Halaman SOVIA ............................................................                                                                                                                  | 19                                                       |
| Tabel 1.3 Perumusan Masalah dari Chatbot SOVIA                                                                                                                                                                            | ..................................................... 21 |
| Tabel 2.1 Daftar Kandidat Dokumen Sesuai Pertanyaan Penelitian ..............................                                                                                                                             | 32                                                       |
| Tabel 2.2 Contoh Alur Percakapan User-Initiated Dialogue .........................................                                                                                                                        | 43                                                       |
| Tabel 2.3 Contoh Alur Percakapan Slot-filling Dialogue...............................................                                                                                                                     | 46                                                       |
| Tabel 2.4 Daftar Pertanyaan CUQ ..................................................................................                                                                                                        | 54                                                       |
| Tabel 3.1 Desain Penelitian ............................................................................................                                                                                                  | 65                                                       |
| Tabel 3.2 Kodifikasi Kelompok Isu As-is Digital Assistant dari Kuesioner..................                                                                                                                                | 67                                                       |
| Tabel 3.3 Kodifikasi Kelompok Isu As-is Digital Assistant dari Usability Testing ...... Tabel 3.4 Kodifikasi Pemetaan Isu dengan Prinsip Heuristic Evaluation of                                                          | 67                                                       |
| Conversational Design ................................................................................................... Tabel 3.5 Kodifikasi Pemetaan Perbaikan dengan Shneiderman's Eight Golden                       | 67                                                       |
| Rules Tabel 3.6 Daftar Pertanyaan Demografi .........................................................................                                                                                                     | 68 70                                                    |
| Tabel 3.7 Instrumen Kuesioner User Experience Questionnaire ...................................                                                                                                                           | 71                                                       |
| Tabel 3.8 Hasil Uji Reliabilitas Kuesioner CUQ ...........................................................                                                                                                                | 73                                                       |
| Tabel 3.9 Instrumen Kuesioner Chatbot Usability Questionnaire .................................                                                                                                                           | 73                                                       |
| Tabel 3.10 Daftar Open-ended Question ........................................................................                                                                                                            | 75                                                       |
| Tabel 3.11 Daftar Tugas Chatbot SOVIA ......................................................................                                                                                                              | 75                                                       |
| Tabel 3.12 Rencana Rekrutment Kategori Responden Kuesioner dan Usability Testing ........................................................................................................................................ | 76                                                       |
| Tabel 4.1 Daftar Produk yang ditawarkan Sequis Life                                                                                                                                                                       | .................................................. 81    |
| Tabel 5.1 Komposisi Pertanyaan Kuesioner Usability                                                                                                                                                                        | ................................................... 88   |
| Tabel 5.2 Total Responden .............................................................................................                                                                                                   | 89 89                                                    |
| Tabel 5.3 Realisasi Rekrutmen Responden Kuesioner Usability ...................................                                                                                                                           |                                                          |
| Tabel 5.4 Realisasi Rekrutmen Responden Usability Testing .......................................                                                                                                                         | 93                                                       |
| Tabel 5.5 Nilai Mean Skala UEQ dari Responden Kuesioner Usability ........................                                                                                                                                | 96                                                       |
| Tabel 5.6 Skor CUQ dari Setiap Responden Kuesioner Usability .................................                                                                                                                            | 97                                                       |
| Tabel 5.7 Nilai Mean Skala UEQ dari Responden Usability Testing ............................                                                                                                                              | 98                                                       |
| Tabel 5.8 Matriks Permasalahan yang dihadapi Responden Usability Testing ............                                                                                                                                     | 100                                                      |
| Tabel 5.9 Daftar Permasalahan yang ditemukan dari Open-ended Questions .............                                                                                                                                      | 103                                                      |
| Tabel 5.10 Daftar Pernyataan Pemasalahan yang dieliminasi ......................................                                                                                                                          | 105                                                      |
| Tabel 5.11 Daftar Permasalahan yang dipetakan pada Heuristic Evaluation of Conversational Design ..................................................................................................                       | 107                                                      |
| Tabel 5.12 Daftar Rekomendasi Perbaikan Chatbot SOVIA .......................................                                                                                                                             | 109                                                      |
| Tabel 5.13 Pengelompokkan Solusi Perbaikan Berdasarkan Skenario Tugas .............                                                                                                                                       | 112                                                      |
| Tabel 5.14 Alur Awal Percakapan ................................................................................                                                                                                          | 116                                                      |
| Tabel 5.15 Daftar Rekomendasi Perbaikan Tampilan Awal Percakapan SOVIA .......                                                                                                                                            | 119                                                      |
| Tabel 5.16 Daftar Rekomendasi Perbaikan Fitur Tanya SOVIA .................................                                                                                                                               | 121                                                      |
| Tabel 5.17 Daftar Rekomendasi Perbaikan Tampilan Pertanyaan Tanggal Lahir .......                                                                                                                                         | 124                                                      |

| Tabel 5.18 Daftar Rekomendasi Perbaikan Skenario Tugas 2 .....................................        |   126 |
|-------------------------------------------------------------------------------------------------------|-------|
| Tabel 5.19 Daftar Rekomendasi Perbaikan Skenario Tugas 3 dan 9 ...........................            |   128 |
| Tabel 5.20 Daftar Rekomendasi Perbaikan Penjelasan Hasil Rekomendasi ................                 |   131 |
| Tabel 5.21 Daftar Rekomendasi Perbaikan dari Opsi Rekomendasikan Produk Lain .                        |   135 |
| Tabel 5.22 Daftar Rekomendasi Perbaikan Pengisian Alamat .....................................        |   138 |
| Tabel 5.23 Daftar Rekomendasi Perbaikan Pengisian Nomor KTP .............................             |   142 |
| Tabel 5.24 Rekomendasi Perbaikan Riwayat Percakapan Setelah Login ....................                |   145 |
| Tabel 5.25 Daftar Rekomendasi Perbaikan Skenario Tugas 12 dan 13 .......................              |   148 |
| Tabel 5.26 Perbandingan Mean Score dari UEQ ......................................................... |   152 |
| Tabel 5.27 Rincian Skor CUQ dari Purwarupa Perbaikan ...........................................      |   153 |

## DAFTAR LAMPIRAN

| Lampiran 1 Wawancara Identifikasi Masalah ..............................................................   |   164 |
|------------------------------------------------------------------------------------------------------------|-------|
| Lampiran 2 Wawancara Identifikasi Akar Masalah .....................................................       |   166 |
| Lampiran 3 Screenshot Konversi Session dari Aplikasi Hotjar Super You .................                    |   170 |
| Lampiran 4 Hasil Penerjemahan Awal Chatbot Usability Questionnaire (CUQ) .......                           |   173 |
| Lampiran 5 Hasil Back Translation Chatbot Usability Questionnaire (CUQ) ............                       |   174 |
| Lampiran 6 Hasil Face Validity Terjemahan Kuesioner CUQ.....................................               |   175 |
| Lampiran 7 Rincian Skenario Tugas untuk Usability Test ...........................................         |   176 |
| Lampiran 8 Tampilan Seluruh Kuesioner Usability Daring .........................................           |   179 |
| Lampiran 9 Daftar Permasalahan yang ditemukan dari Usability Testing ...................                   |   182 |
| Lampiran 10 Alur Percakapan Pembelian Pengguna Lama .........................................              |   185 |
| Lampiran 11 Alur Percakapan Pembelian Pengguna Baru ..........................................             |   188 |
| Lampiran 12 Alur Percakapan Tanya Jawab Chatbot SOVIA .....................................                |   193 |

## BAB I PENDAHULUAN

Pada bab ini dibahas latar belakang penelitian, rumusan masalah, batasan masalah, tujuan penelitian, manfaat penelitian, dan sistematika penelitian.

### 1.1 Latar Belakang

Industri financial technology (fintech) memiliki peranan penting dalam membantu pemerintah untuk meningkatkan inklusi keuangan di Indonesia. Fintech merupakan industri yang memanfaatkan teknologi dalam sistem keuangan untuk menghasilkan produk, layanan, teknologi dan model bisnis yang berdampak pada stabilitas moneter, stabilitas sistem keuangan, efisiensi, kelancaran, keamanan, dan keandalan sistem pembayaran. (PBI, 2017). Data dari Asosiasi Fintech Indonesia atau AFTECH menunjukkan pertumbuhan fintech di Indonesia dikuasai oleh kategori P2P Lending sebesar 40% dan Payments sebesar 34% (AFTECH, 2019). Sektor asuransi menunjukkan fakta yang bertentangan karena hanya berkontribusi sebesar 3% dalam mendorong pertumbuhan fintech.

Gambar 1.1 Pertumbuhan Fintech di Indonesia

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000002_6967dd2563ac4b9d14bc2bbed5aa7d2740a57f9a107ee9f717bd40b81e79d1ba.png)

(Sumber: AFTECH, 2019)

Data survei dari Daily Social pada tahun 2019 juga menunjukkan penggunaan produk fintech oleh masyarakat masih didominasi oleh kategori digital wallet sebesar 79,9% dan dibandingkan dengan kategori asuransi yang hanya sebesar 11,8% sehingga menunjukkan perbedaan yang cukup signifikan (DSResearch, 2019). Faktor utama yang memengaruhi tingginya penggunaan aplikasi digital wallet di Indonesia adalah kebiasaan (Widodo et al., 2019). Kebiasaan ini menunjukkan penggunaan aplikasi digital wallet dalam berbagai aktivitas sehari-hari, sehingga mendorong perkembangan aplikasi digital wallet menjadi lebih cepat. Sementara itu, produk asuransi memiliki berbagai jenis yang masih asing dan tidak terbiasa untuk digunakan bagi masyarakat Indonesia terutama membeli produk asuransi secara daring.

Gambar 1.2 Penggunaan Produk Fintech di Indonesia

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000003_f68c6f749b1a9fc9c838758dcd7c9baa419310fcf7f302288ee3365e1ee938f3.png)

(Sumber: Daily Social Research, 2019)

Otoritas Jasa Keuangan sebagai badan regulasi penyedia jasa keuangan juga menunjukkan data yang mendukung, dimana sektor asuransi masih memiliki persentase yang rendah dalam hal inklusi keuangan. Ketersediaan akses pada berbagai produk asuransi masih sangat rendah dibandingkan dengan akses terhadap produk perbankan lain di Indonesia seperti yang dapat dilihat pada Gambar 1.3. Pertumbuhan inklusi keuangan untuk sektor asuransi dari tahun 2016 hingga 2019 hanya sebesar 1,04% dibandingkan dengan sektor perbankan naik hingga 10,28% (OJK, 2019b). Informasi ini dapat diartikan bahwa sektor asuransi belum menjangkau banyak masyarakat Indonesia. Dukungan perkembangan teknologi dan internet menunjukkan masih besarnya kesempatan bagi sektor asuransi untuk berkembang dan menghadirkan inovasi yang mampu memberikan akses lebih luas lagi bagi masyarakat Indonesia.

Gambar 1.3 Persentase Inklusi Keuangan Berdasarkan Sektor Jasa Keuangan

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000004_08cec7ad1c5bf11ab41415c5cf09fddc107904723d20e8da17b4ae4c3361416c.png)

Perkembangan industri asuransi juga perlu dilihat dari kesadaran masyarakat terhadap produk asuransi. Data dari Asosiasi Asuransi Umum Indonesia atau AAUI menunjukkan angka penetrasi asuransi di Indonesia pada tahun 2018 sebesar 2,77% (AAUI, 2019), angka ini tertinggal jauh dibandingkan dengan rata-rata angka penetrasi di dunia yang senilai 7% (Swiss Re Institute, 2019). Hal ini menunjukkan kesadaran akan pentingnya asuransi di Indonesia masih sangat rendah. Angka penetrasi asuransi ini merupakan rasio dari jumlah dana pada industri asuransi di Indonesia terhadap nilai produk domestik bruto di Indonesia. Meskipun begitu hal ini juga menunjukkan masih tingginya pasar bagi produk asuransi. Namun hal ini juga tetap perlu didukung kesadaran dan pemahaman akan produk asuransi. Oleh karena itu, pelaku industri asuransi perlu bergerak dengan mengedukasi produk asuransi kemudian dapat memasarkan produk asuransi ini.

Gambar 1.4 Penetrasi dan Densitas Asuransi Indonesia

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000005_0e7a2cd13e0856d0fa193d8bda5ddb76e4ef0f40dbf77d09e18eedd544a4cb95.png)

(Sumber: AAUI, 2019)

Seiring dengan perkembangan teknologi, industri asuransi juga telah memanfaatkan teknologi dalam mendukung program inklusi keuangan pemerintah. Dalam literasi perguruan tinggi tentang perasuransian oleh OJK telah dijelaskan terkait istilah insurtech yang berasal dari kata insurance dan technology. Insurtech merupakan pemanfaatan teknologi dalam berinovasi dan untuk meningkatkan efisiensi serta mengurangi biaya pada semua bidang pada industri asuransi. Penyelenggaraan insurtech telah diatur oleh OJK pada Peraturan OJK Nomor 13/POJK.02/2018 tentang Inovasi Keuangan Digital di Sektor Jasa Keuangan. Kategori insurtech yang diatur oleh OJK terdiri dari insurtech aggregator/marketplace, insurtech intermediaries - broker/agent, dan the full stack insurtech. Kategori aggregator menjalankan bisnisnya dengan menyediakan platform untuk bertransaksi asuransi secara pasif, dimana insurtech aggregator tidak mengeluarkan kebijakan atau kontrak asuransi dan fokus untuk memberikan informasi berbagai produk asuransi sehingga customer dapat membandingkan produk dan layanan asuransi. Kategori intermediaries - broker/agent menjalankan bisnis secara aktif dan berperan dalam memberikan saran dalam memilih produk asuransi dan mengelola proses transaksi asuransi hingga ke perusahaan penyedia produk asuransi. The full stack insurtech merupakan perusahaan yang memiliki izin penyelenggaraan asuransi dan telah mengelola platform online untuk melayani nasabah asuransi (OJK, 2019a).

PT Asuransi Jiwa Sequis Life sebagai salah satu perusahaan dari jenis the full stack insurtech juga ingin mendukung inklusi keuangan terutama pada produk asuransi. PT Asuransi Jiwa Sequis Life telah membuat sebuah inovasi produk asuransi bernama Super You yang fokus untuk menawarkan berbagai produk asuransi secara online dan membantu segala proses pembelian hingga klaim asuransi yang dapat dilakukan secara digital (Lampiran 1, ET12). Super You menyediakan empat jenis asuransi online yang terdiri dari asuransi jiwa yang diberi nama Super Life, asuransi penyakit kritis bernama Super Strong, asuransi kesehatan bernama My Hospital dan asuransi kecelakaan pribadi bernama Super Safe. Wawancara dengan Head of Digital Channel PT Asuransi Jiwa Sequis Life disebutkan bahwa produk Super You dirancang khusus untuk penjualan asuransi secara online (Lampiran 1, ET13). Hal ini menjadikan produk yang dijual lebih murah dengan menghilangkan biaya untuk agen asuransi dan biaya administrasi lainnya. Strategi ini dilakukan oleh PT Asuransi Jiwa Sequis Life untuk menarik customer dengan menjual produk asuransi yang lebih murah serta menawarkan pembelian secara online yang memberikan kemudahan bagi customer untuk memperoleh produk asuransi.

Salah satu pemanfaatan teknologi untuk mendukung penjualan asuransi adalah dengan mengimplementasikan digital personal assistant (Koetter et al., 2019). PT Asuransi Jiwa Sequis Life juga meluncurkan sebuah digital personal assistant dalam bentuk chatbot yang berperan sebagai agen asuransi untuk membantu pengguna saat ingin membeli produk asuransi secara daring. Digital personal assistant tersebut diberi nama SOVIA (Sequis Online Virtual Intelligent Assistant). SOVIA dikembangkan dengan tujuan untuk dapat membantu pengguna dalam proses pembelian produk asuransi secara daring serta sebagai media untuk membantu memberikan literasi kepada pengguna terhadap produk-produk asuransi.

### 1.2 Rumusan Masalah

Misi meningkatkan kesadaran masyarakat terhadap produk asuransi melalui website Super You terutama chatbot SOVIA mendorong PT Asuransi Jiwa Sequis Life untuk melakukan pemasaran secara digital dan menargetkan Return on Ad Spend (RoAS) lebih dari 100% (Lampiran 1, ET03). Salah satu cara untuk mengevaluasi keberhasilan program pemasaran secara digital yang sudah dijalankan sebuah perusahaan adalah dengan menggunakan penilaian RoAS (Wilson, 2019). RoAS mengukur pendapatan kotor yang dihasilkan dari uang digunakan untuk mengadakan iklan. Secara spesifik, RoAS adalah metrik yang fokus pada pengiklan yang mengukur keefektifan kampanye iklan online (Ngamjarussrivichai et al., 2018).

Chatbot SOVIA yang telah dipublikasikan sejak November 2019 namun belum mencapai target sesuai dengan yang diharapkan. Kenyataannya menunjukkan melalui aplikasi Google Ads, RoAS yang dihasilkan pada bulan Agustus 2020 hanya sebesar 22% seperti yang terlihat pada Tabel 1.1. Berdasarkan wawancara dengan Head of Digital Channel PT Asuransi Jiwa Sequis Life disebutkan bahwa nilai RoAS untuk situs Super You belum pernah meraih target yang diharapkan (Lampiran 1, ET05).

Tabel 1.1 Realisasi Return on Ad Spend Website Super You

| Bulan        | RoAS (%)   |
|--------------|------------|
| Juni 2020    | 43%        |
| Juli 2020    | 33%        |
| Agustus 2020 | 22%        |

(Sumber: PT Asuransi Jiwa Sequis Life, 2020a, telah diolah kembali)

Selain itu, PT Asuransi Jiwa Sequis Life juga menargetkan konversi dari sesi awal SOVIA hingga pembayaran polis sebesar 3-5% (Lampiran 1, ET03). Angka ini ditargetkan oleh perusahaan karena membandingkan penjualan produk dari e-commerce di Indonesia. Perusahaan percaya bahwa tingginya penetrasi internet dan perangkat gawai di Indonesia akan mendukung target perusahaan.

Data tersebut tidak sesuai dengan kenyataan yang terjadi. Nilai konversi sesi awal kunjungan pada halaman chatbot SOVIA pada situs Super You hingga pembayaran polis berjalan tidak sesuai target. Seperti terlihat pada Tabel 1.2, pada bulan Agustus 2020 angka konversi kunjungan hingga ke halaman pembayaran polis berhasil hanya mencapai 1,2%. Data ini menunjukkan bahwa fungsi digital marketing telah berhasil membuat visitor masuk ke dalam website Super You, namun banyak calon customer yang keluar dan tidak berhasil menyelesaikan pembelian produk asuransi. Oleh karena itu, perusahaan merasa ada hal yang tidak tepat pada fungsi chatbot SOVIA yang membuat calon customer tidak menemukan apa hal yang dibutuhkan. Hal ini disadari oleh perusahaan sebagai sebuah kesalahan strategi karena terlalu fokus menyediakan produk asuransi yang murah tanpa mempertimbangkan kebutuhan customer (Lampiran 2, ET07).

Tabel 1.2 Konversi Visitor ke Halaman SOVIA

| Bulan     |   Total Pengunjung | Konversi ke Payment Page (Jumlah Sesi)   | Konversi ke Payment Berhasil (Jumlah Sesi)   |
|-----------|--------------------|------------------------------------------|----------------------------------------------|
| Juni 2020 |              16532 | 0,44% (72)                               | 0,26% (42)                                   |

| Bulan          |   Total Pengunjung | Konversi ke Payment Page (Jumlah Sesi)   | Konversi ke Payment Berhasil (Jumlah Sesi)   |
|----------------|--------------------|------------------------------------------|----------------------------------------------|
| Juli 2020      |              11190 | 1,6% (179)                               | 0,46% (51)                                   |
| Agustus 2020   |              12187 | 1,2% (146)                               | 0,4% (48)                                    |
| September 2020 |              17602 | 1,1% (193)                               | 0,2% (35)                                    |

(Sumber: PT Asuransi Jiwa Sequis Life, 2020b, telah diolah kembali)

Tim Super You kemudian melakukan riset dengan judul Sequis Digital Channel Primary Research untuk mengetahui hal yang dianggap penting bagi pengguna saat melakukan pembelian asuransi secara digital. Hasil dari riset tersebut dapat dilihat pada Gambar 5. Hasilnya menunjukkan hal yang paling dianggap penting dalam pembelian asuransi secara digital adalah tidak adanya orang yang tepat untuk mengetahui kebutuhan nasabah. Hal kedua yang dianggap penting juga mendukung hal pertama yaitu nasabah membutuhkan panduan atau pendampingan dalam proses pembelian. Hal ini menunjukkan peranan seseorang yang dapat membantu calon nasabah menjadi sangat penting dalam proses pembelian, dalam hal ini penggantian peran agen asuransi perlu diduplikasi pada sistem penjualan produk asuransi secara online.

Gambar 1.5 Hasil Customer Research PT. Asuransi Jiwa Sequis Life

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000006_d4186f54d97aa0c5b107194616dddad5ce1e411eeec8a2f229d59f7ab4591064.png)

(Sumber: Sequis Life, 2019, telah diolah kembali)

Perbandingan dari data-data terkait perusahaan dengan data realisasi pada Tabel 1, Tabel 2, dan Gambar 5, maka dapat disimpulkan bahwa chatbot SOVIA belum mendukung dalam pencapaian target penjualan asuransi. Rincian rumusan masalah dari produk Super You dapat dilihat pada Tabel 1.3

Tabel 1.3 Perumusan Masalah dari Chatbot SOVIA

| Harapan   | Harapan                                                                                                                                                                                                                                                                                                                    | Kenyataan                                                                                                                                                                                                                                                                                                                                                                                                                          | Masalah                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| - - -     | Penjualan asuransi melalui chatbot SOVIA mencapai target RoAS > 100% Target konversi sesi hingga pembayaran polis dari fitur chatbot SOVIA mencapai 3-5% (PT Asuransi Jiwa Sequis Life, 2020 dan Lampiran 2, ET03) Chatbot SOVIA dapat memberikan panduan dalam proses pembelian asuransi bagi customer (Lampiran 2, ET12) | - Penjualan asuransi melalui chatbot SOVIA hanya mencapai angka RoAS sebesar 22% - Target konversi sesi menjadi pembayaran polis dari fitur chatbot SOVIA < 2% (PT Asuransi Jiwa Sequis Life, 2020 dan Lampiran 2, ET05) - Hasil dari riset internal perusahaan menunjukkan customer membutuhkan panduan yang selalu tersedia untuk menjawab seluruh kebutuhan customer (PT Asuransi Jiwa Sequis Life, 2020b dan Lampiran 2, ET04) | - Chatbot SOVIA belum dapat membantu proses pembelian asuransi pada situs Super You. |

Tabel 1.3 menunjukkan adanya kesenjangan dimana target dari Super You tidak tercapai pada kondisi saat ini. Target penjualan asuransi yang tidak tercapai didorong dengan rendahnya angka konversi sesi yang masuk ke halaman digital personal assistant SOVIA hingga selesai melakukan pembayaran serta target RoAS yang diharapkan. Target-target ini didukung oleh kutipan wawancara dengan narasumber berikut:

"Dengan value yang ditawarkan, perusahaan berekspektasi bisa mencapai RoAS &gt; 100%. Harapan kita juga sesi yang masuk ke chatbot SOVIA bisa convert jadi sales minimal 3-5%. Angka ini kita compare dari e-commerce yang dari session convert to sales bisa mencapai 3% (Lampiran 2 - ET03)".

Untuk mencapai target tersebut, PT Asuransi Jiwa Sequis Life juga telah berusaha menghadirkan produk yang menarik dan mudah dipahami oleh customer seperti yang diungkapkan narasumber pada kutipan wawancara berikut:

"Value yang kita tawarkan:

1. Akses ke seluruh Indonesia. Melampaui agen yang hanya memiliki akses terbatas
2. Fair. Tidak push certain product. Customer bisa pilih sendiri produk yang dibutuhkan
3. Less vulnerable to human error yang biasa dilakukan oleh agen.
4. Tentu saja harga lebih murah (Lampiran 2 - ET12)"

Berdasarkan harapan dan target yang telah ditetapkan, ternyata kenyataan tidak berjalan sesuai dengan harapan. Tidak tercapainya target konversi sesi yang masuk halaman chatbot SOVIA hingga selesai melakukan pembayaran serta target RoAS menunjukkan adanya permasalahan pada proses pembelian dari fitur digital personal assistant SOVIA. Sesuai dengan data pada Laporan Bulanan Digital Marketing PT Asuransi Jiwa Sequis Life pada tahun 2020, menunjukkan angka kenyataan yang jauh dari target yang telah ditetapkan. Data tersebut juga didukung oleh kutipan wawancara berikut:

"Untuk angka RoAS kita untuk bulan Agustus hanya mencapai 22% dan belum pernah mencapai target. Dan angka konversi dari session menjadi payment tidak pernah mencapai 2% (Lampiran 2 - ET05)"

Hasil dari riset internal juga menunjukkan bahwa customer membutuhkan pendampingan setiap saat seperti yang diungkapkan oleh narasumber pada kutipan wawancara berikut:

"Masalahnya disini, orang-orang tidak cuma butuh produk murah. Tapi juga butuh peranan agen untuk menjelaskan produk ini. Tapi kita tidak akan bisa jual produk murah, kalo harus bayar agen lagi. Makanya kita tetep memilih jual produk yang murah dan mudah melalui online. Nah disini perlu dicari solusi untuk memenuhi kebutuhan customer (Lampiran 2 - ET04)"

Berdasarkan kesenjangan antara harapan dan kenyataan tersebut, dapat diketahui bahwa fungsi bantuan dan panduan bagi customer yang belum optimal untuk mendukung dalam pencapaian target penjualan asuransi pada chatbot SOVIA. Untuk menggali akar permasalahan dari masalah ini kemudian perlu dilakukan analisis lebih dalam dengan menggunakan diagram Ishikawa pada Gambar 1.6 untuk menemukan akar permasalahan yang mendukung terjadinya kondisi ini.

Gambar 1.6 Diagram Ishikawa untuk Perumusan Akar Masalah Chatbot SOVIA

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000007_8a0204956d8da2f54e4de7a8f2e603cd9f6deb6ca22a660c92c7529016fab962.png)

Untuk menggali akar permasalahan, domain permasalahan yang digunakan terdiri dari process, people, organizational dan technical (Marchewka, 2015). Domain permasalahan merupakan kategori penyebab kegagalan proyek teknologi. Domain permasalahan dinilai sesuai untuk mengetahui penyebab kegagalan proyek digital personal assistant SOVIA dalam mendukung penjualan asuransi. Penjelasan untuk masing-masing domain dari Gambar 1.6 sebagai berikut:

1. Pada domain people terdapat satu akar masalah yang berhubungan dengan pengguna. Berdasarkan hasil wawancara dengan narasumber, akar masalah yang ditemukan adalah pengguna yang belum terbiasa menggunakan fitur digital personal assistant. Akar masalah ini sesuai dengan kutipan wawancara berikut:

"Jika dilihat dari sisi pengguna, ada kemungkinan bahwa pengguna di Indonesia yang belum terbiasa dengan teknologi digital personal assistant" (Lampiran 1 - ET06)"

Meskipun target pengguna dari produk Super You adalah generasi milenial, namun tidak menutup kemungkinan bahwa kebiasaan dari pengguna di Indonesia yang menggunakan call centre untuk menyelesaikan permasalahan dibandingkan dengan memanfaatkan fitur digital personal assistant yang telah tersedia.

2. Domain organizational menunjukkan adanya satu akar masalah yang berhubungan dengan ketidakjelasan kapabilitas dan fungsi dari digital personal assistant SOVIA. Hal ini sesuai dengan wawancara dengan narasumber pada kutipan berikut:

"Kita fokus pada pembuatan produk asuransi murah dan penjualan secara digital. Akhirnya kita kesalahan strategi dan melewatkan strategi pengembangan digital personal assistant yang sesuai kebutuhan customer. Terlalu fokus untuk menyediakan produk yang mudah dan murah tapi tidak menilai aspek kebutuhan customer terhadap peran digital personal assistant SOVIA (Lampiran 2 - ET07)"

3. Domain process berhubungan dengan pengelolaan proses dari proyek yang dikerjakan. Penggalian akar masalah dari domain process didukung oleh kutipan wawancara berikut:

"Kemungkinannya ada beberapa hal, orang tidak tertarik sama produk asuransi atau orang tidak tahu mau ke mana dan ngapain di website. Akhirnya orang yang sudah masuk, tapi clueless atau bingung. Customer tidak tahu produk asuransi atau tidak tahu benefit atau tidak tahu proses. Intinya SOVIA belum bisa membantu kebingungan customer yang akhirnya menghilangkan peluang mendapatkan sales (Lampiran 1 - ET01)"

Berdasarkan kutipan tersebut diketahui bahwa akar masalah dalam domain process yaitu proses pembelian yang mengakibatkan kebingungan customer. Beberapa hal yang disampaikan dari kutipan tersebut menunjukkan penyebab kebingungan customer seperti kurangnya pemahaman customer terhadap produk asuransi beserta manfaat dari produk asuransi, serta proses pembelian yang tidak dipahami. Untuk mendukung penyebab kebingungan customer terdapat kutipan wawancara yang dapat menjelaskan hal tersebut seperti berikut:

"Karena proses beli produk asuransi yang panjang. Bisnis asuransi adalah business of risk dan memiliki banyak limitations. Penjualan asuransi secara digital menjadi sulit untuk membuat proses beli yang panjang tersebut ke dalam chatbot. Selain itu, serta produk asuransi yang kompleks karena begitu banyak istilah-istilah dan aturan (Lampiran 1 - ET10)"

Kutipan tersebut menunjukkan, akar masalah utama penyebab kebingungan customer adalah produk asuransi yang komplek dan proses pembelian yang panjang tidak dirancang secara baik sehingga menghasilkan kebingungan yang tidak terselesaikan oleh fungsi digital personal assistant SOVIA.

4. Domain technical berkaitan dengan fungsi atau teknologi dalam proyek yang digunakan tidak sesuai. Akar masalah dalam domain ini yaitu fungsi digital personal assistant yang belum sesuai dengan kebutuhan pengguna. Akar masalah ini ditunjukkan oleh kutipan wawancara berikut:

"Kita harapannya mengetahui bagaimana fungsi dan fitur yang baik untuk membuat personal assistant untuk proses pembelian produk asuransi. (Lampiran 2 - ET08)"

Berdasarkan kutipan tersebut diketahui bahwa perusahaan tidak mengetahui fungsi dan fitur yang dapat membantu customer dalam proses pembelian. PT Asuransi Jiwa Sequis Life juga masih berusaha untuk mengetahui fungsi dan fitur yang perlu ditambahkan oleh website Super You. Untuk menggali akar permasalahan terkait kegunaan dari fitur pada website tersebut dapat didukung oleh kutipan wawancara berikut:

"Selain fungsinya, pengalaman pengguna dalam menggunakan digital personal assistant dapat berpengaruh terhadap kelanjutan proses pembelian asuransi. Masalah UX dari SOVIA yang tidak sesuai dengan keinginan customer bisa juga mempengaruhi hal ini. Karena tim UX kita juga sudah lihat bagaimana video rekaman experience pengguna sebelum pengguna keluar dari SOVIA. (Lampiran 2 - ET16)"

Hal ini menunjukkan bahwa fungsi yang sudah terdapat pada SOVIA tidak cukup membantu customer dalam proses pembelian asuransi. Selain itu, masalah usability dari SOVIA juga berpengaruh dalam proses pembelian asuransi. Oleh karena itu, perlu dilakukan evaluasi dari digital personal assistant SOVIA untuk mengetahui hal-hal apa yang dapat diperbaiki dan membantu pengguna dalam proses pembelian produk asuransi. Akar permasalahan ini dipilih karena sesuai dengan fungsi utama dari digital personal assistant yang dapat berinteraksi dengan pengguna, merespon pertanyaan dan mengatasi kekhawatiran dari pengguna (Go &amp;

Sundar, 2019). Namun, belum dapat diketahui apakah SOVIA telah memenuhi fungsi utama dari digital personal assistant tersebut. Hal ini yang mendorong peneliti untuk meneliti akar permasalahan ini karena digital personal assistant harus menawarkan user experience yang baik untuk dapat mendukung tujuan dari digital personal assistant tersebut. Digital personal assistant yang memberikan pengalaman yang sesuai dengan pengguna dapat meningkatkan keinginan untuk menggunakan layanan, meningkatkan word-of-mouth dari layanan organisasi, serta semakin meningkatkan loyalitas dan kerjasama (Van Pinxteren et al., 2020).

### 1.3 Pertanyaan Penelitian

Akar-akar masalah dari empat domain permasalahan menunjukkan beberapa hal yang perlu diperbaiki oleh tim Super You. Akar masalah dari domain organizational, process, dan people perlu diperbaiki oleh manajemen internal organisasi dari sisi project management dan operational management dengan menganalisis strategi penanganan masalah untuk mendukung pencapaian target penjualan asuransi. Akar masalah dari domain technical memerlukan perbaikan dari sisi chatbot SOVIA yang sedang berjalan sekarang.

Data penurunan jumlah sesi dalam proses pembelian asuransi melalui SOVIA menunjukkan adanya ketertarikan pengguna untuk menggunakan fitur chatbot SOVIA pada awal proses. Semakin proses pembelian asuransi yang dijalani pengguna saat menggunakan SOVIA menunjukkan adanya penurunan ketertarikan pengguna untuk menyelesaikan proses pembelian. Hal ini semakin mempertajam akar permasalahan dari domain technical yang menunjukkan bahwa adanya permasalahan usability dan user experience dari digital personal assistant SOVIA. Oleh karena itu, pertanyaan dari penelitian ini adalah:

Bagaimana evaluasi usability dan rekomendasi desain perbaikan antarmuka fitur chatbot SOVIA untuk produk asuransi pada website Super You?

### 1.4 Tujuan Penelitian

Tujuan dari penelitian ini adalah melakukan evaluasi usability fitur chatbot SOVIA untuk produk asuransi pada website Super You di PT Asuransi Jiwa Sequis Life. Penelitian juga akan membuat perancangan desain perbaikan dari chatbot. Hasil akhir dari penelitian berupa hasil evaluasi dari chatbot dan desain perbaikan high fidelity prototype dari chatbot yang dapat diimplementasikan oleh PT Asuransi Jiwa Sequis Life pada website Super You di kemudian hari.

### 1.5 Manfaat Penelitian

Penelitian ini diharapkan dapat memberikan manfaat kepada pihak-pihak berikut:

1. Manfaat bagi perusahaan berupa hasil evaluasi chatbot SOVIA yang berjalan saat ini dan rekomendasi perbaikan antarmuka chatbot dapat digunakan perusahaan untuk mengimplementasikan personal assistant dan dapat membantu perusahaan dalam mencapai target penjualan asuransi; dan
2. Manfaat bagi akademik berupa tambahan referensi pengetahuan dan penelitian pada bidang teknologi khususnya bidang desain interaksi.

### 1.6 Ruang Lingkup Penelitian

Ruang lingkup dari penelitian ini adalah sebagai berikut.

1. Penelitian ini dilakukan pada chatbot SOVIA pada website Super You milik PT Asuransi Jiwa Sequis Life.
2. Penelitian ini fokus untuk mengevaluasi usability dari chatbot SOVIA.

### 1.7 Sistematika Penulisan Penelitian

Penelitian ini terdiri dari enam bab dengan sistematika penulisan dengan urutan pertama Bab Pendahuluan yang berisi penjelasan mengenai latar belakang penelitian, perumusan masalah dan analisis akar-akar masalah. Penjelasan terkait tujuan dan manfaat penelitian, ruang lingkup serta sistematika penulisan penelitian juga akan dijelaskan pada bagian ini. Bagian kedua yaitu Bab Studi Literatur berisi penjelasan terkait teori yang melandasi penelitian serta perbandingan penelitian ini dengan penelitian-penelitian yang sudah ada sebelumnya. Ketiga, Bab Metodologi Penelitian yang berisi penjelasan mengenai metodologi yang digunakan oleh penulis dalam pengumpulan, pengolahan dan analisis data. Penulisan dilanjutkan pada Bab 4 Profil Perusahaan yang berisi penjelasan organisasi PT Asuransi Jiwa Sequis Life dan inovasi Super You yang memiliki chatbot SOVIA. Selanjutnya pada Bab 5 Analisis dan Pembahasan berisi proses pengumpulan data, pengolahan data, analisis dan hasil yang diperoleh dari penelitian ini sesuai dengan metodologi penelitian yang telah ditetapkan. Bagian terakhir yaitu Bab 6 Penutup yang berisi kesimpulan yang diperoleh dari penelitian ini serta saran yang diberikan untuk pengembang chatbot SOVIA dan peneliti selanjutnya.

## BAB II

## TINJAUAN PUSTAKA

Bab ini menjelaskan teori-teori yang dijadikan landasan untuk melakukan perancangan desain interaksi digital personal assistant untuk produk asuransi pada website Super You untuk PT Asuransi Jiwa Sequis Life. Teori yang dibahas yaitu digital personal assistant dan desain interaksi serta beberapa alat bantu yang akan digunakan pada penelitian ini.

### 2.1 Metodologi Pemilihan Literatur

Metode pemilihan literatur pada penelitian ini menggunakan Systematic Literature Review (SLR). Tahapan yang dilakukan sesuai dengan SLR adalah sebagai berikut (Kitchenham et al., 2009):

1. Mendefinisikan pertanyaan penelitian
2. Menentukan basis data penelitian dan kata kunci
3. Merumuskan kriteria pemilihan (inclusion dan exclusion)

#### 2.1.1 Pertanyaan Penelitian pada Systematic Literature Review

Pertanyaan penelitian yang digunakan sebagai landasan untuk melakukan SLR adalah sebagai berikut:

1. Apa saja proses dan metode penelitian yang digunakan dalam melakukan evaluasi usability dari sebuah chatbot untuk produk asuransi?
2. Apa saja variabel dan teknik yang dapat digunakan untuk melakukan evaluasi usability dari sebuah chatbot untuk produk asuransi?

#### 2.1.2 Pencarian Database Penelitian dan Kata Kunci

Basis data yang digunakan melakukan pencarian penelitian terkait terdiri dari IEEE Xplore, ScienceDirect, Emerald Insight, ACM Digital Library dan Scopus. Pencarian penelitian terkait berguna untuk menemukan teori-teori dan penelitian-penelitian yang sesuai dengan pertanyaan penelitian yang telah didefinisikan sebelumnya. Kata kunci pertama yang digunakan pada proses pencarian pertama adalah (usability AND ("test" OR "evaluation") AND ("chatbot" OR "digital assistant" OR "conversational agent" OR "chatter") AND ("insurance" OR "assurance")) dan hasil pencarian dapat dilihat pada Gambar 2.1. Hasil dari pencarian dengan kata kunci pertama kurang sesuai karena penggunaan kata kunci asuransi yang terlalu spesifik.

Gambar 2.1 Hasil Pencarian dengan Kata Kunci Pertama

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000008_94764df0ca3d16363daa083913f1b7bad68fa17a7a5428b80d6ade0d34b51bbe.png)

Hasil yang kurang sesuai pada percobaan pertama menunjukkan terbatasnya penelitian dengan ruang lingkup terlalu spesifik seperti yang didefinisikan pada kata kunci yang pertama. Oleh karena itu pencarian kedua kemudian diperluas dengan menggunakan kata kunci usability AND ("test" OR "evaluation") AND ("chatbot" OR "digital assistant" OR "conversational agent" OR "chatter"). Pencarian kedua dengan menghilangkan kata kunci asuransi sehingga mengeluarkan dokumen yang lebih banyak.

#### 2.1.3 Kriteria Pencarian

Kriteria pencarian penelitian yang menentukan apakah penelitian tersebut akan digunakan pada penelitian ini adalah sebagai berikut:

1. Publikasi dalam waktu lima tahun terakhir yaitu 2016-2020.
2. Publikasi berbahasa Inggris.
3. Publikasi berupa jurnal atau prosiding dan bukan berupa lecture note atau book chapter.
4. Publikasi yang dipilih merupakan peer-reviewed papers.
5. Publikasi lengkap dan dapat diunduh secara lengkap (full text).

#### 2.1.4 Hasil Pencarian

Pencarian dokumen dilakukan pada tanggal 1 April 2020 pada lima basis data yang telah ditentukan sebelumnya. Pencarian menggunakan kata kunci kedua yang didefinisikan sebelumnya mengeluarkan hasil yang berbeda dengan pencarian dengan kata kunci pertama seperti yang dapat dilihat pada Gambar 2.2.

Gambar 2.2 Pencarian dengan Kata Kunci Kedua (IEEE Xplore)

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000009_a294551a2ea8cb28ab0440fc43e5d0ce4b2dd8291c72a7196662a2b1ed3c007a.png)

Total dokumen yang diperoleh dari lima basis data dengan kata kunci kedua sebanyak 256 dokumen dengan rincian sebagai berikut: 10 dokumen dari IEEE Xplore, 95 dokumen dari Scopus, 44 dokumen dari ACM Digital Library, 102 dokumen dari Emerald Insight, dan lima dokumen dari ScienceDirect. Hasil dari pencarian kata kunci kemudian diseleksi sesuai kriteria pencarian yang sudah didefinisikan. Penyeleksian dokumen sesuai kriteria menghasilkan total 139 dokumen dengan rincian IEEE Xplore tujuh dokumen dari IEEE Xplore, Scopus 54 dokumen dari Scopus, ACM 19 dokumen dari ACM Digital Library, 58 dokumen dari Emerald Insight, dan dua dokumen dari ScienceDirect.

Gambar 2.3 Pencarian dengan Kata Kunci Kedua (Scopus)

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000010_cbebf3fa1192444bc6464c54476fc77b9d8d46b8f995efbc4e8a5a2e30ecb525.png)

Tahapan selanjutnya dilakukan seleksi dokumen yang sesuai dengan pertanyaan penelitian. Seleksi dokumen yang sesuai dengan pertanyaan penelitian dilakukan dengan membaca judul dan abstrak penelitian dan menghasilkan total 39 dokumen. Kemudian dilakukan pencarian dokumen versi lengkap dari penelitian tersebut. Setelah tahapan ini dokumen yang berhasil diperoleh adalah 28 dokumen. Seluruh proses SLR yang dilakukan pada penelitian ini dapat dilihat pada Gambar 2.4.

Gambar 2.4 Tahapan Hasil Pencarian Dokumen Sesuai SLR

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000011_9c55c1f9416d98635b9f706adb89eb7a43948af228be1416091aa5e6ace66273.png)

Setelah membaca keseluruhan isi dokumen dari 28 dokumen diperoleh 12 dokumen yang sesuai dengan pertanyaan penelitian. Daftar dokumen tersebut dapat dilihat pada Tabel 2.1. Seluruh dokumen yang didapatkan dinilai relevan dengan topik penelitian dan dapat digunakan sebagai referensi untuk penelitian ini.

Tabel 2.1 Daftar Kandidat Dokumen Sesuai Pertanyaan Penelitian

|   No | Judul Publikasi                                                                      | Penulis                 | Nama Jurnal/Prosiding                                                            | Artikel Lengkap (full pdf)?   |
|------|--------------------------------------------------------------------------------------|-------------------------|----------------------------------------------------------------------------------|-------------------------------|
|   1. | A Mental Health Chatbot for Regulating Emotions (SERMO) - Concept and Usability Test | (Denecke et al., 2015)  | Journal of Latex Class Files, Vol. 14, No. 8, August 2015                        | ✓                             |
|   2. | Conversational agents for Insurance Companies: From Theory to Practice               | (Koetter et al., 2019)  | 11th International Conference on Agents and Artificial Intelligence, ICAART 2019 | ✓                             |
|   3. | kBot: Knowledge-enabled Personalized Chatbot for Asthma Self-Management              | (Kadariya et al., 2019) | 2019 IEEE International Conference on                                            | ✓                             |

|   No | Judul Publikasi                                                                                                            | Penulis                    | Nama Jurnal/Prosiding                                                 | Artikel Lengkap (full pdf)?   |
|------|----------------------------------------------------------------------------------------------------------------------------|----------------------------|-----------------------------------------------------------------------|-------------------------------|
|      |                                                                                                                            |                            | Smart Computing (SMARTCOMP)                                           |                               |
|   4. | Usability Guidelines and Evaluation Criteria for Conversational User Interfaces - A Heuristic and Linguistic Approach      | (Sugisaki & Bleiker, 2020) | MuC'20: Mensch und Computer 2020                                      | ✓                             |
|   5. | Usability Testing of a Healthcare Chatbot: Can We Use Conventional Methods to Assess Conversational User Interfaces?       | (Holmes et al., 2019)      | ECCE 2019: 31st European Conference on Cognitive Ergonomics           | ✓                             |
|   6. | A Chatbot for Perinatal Women's and Partners' Obstetric and Mental Health Care: Development and Usability Evaluation Study | (K. Chung et al., 2021)    | JMIR Med Inform 2021                                                  | ✓                             |
|   7. | CBET: Design And Evaluation Of A Domain-Specific Chatbot For Mobile Learning                                               | (Liu et al., 2020)         | Information Society (2020) 19:655-673                                 | ✓                             |
|   8. | Development and Usability Evaluation of a Healthy Lifestyle Coaching Chatbot Using a Habit Formation Model                 | (Piao et al., 2020)        | Healthcare Informatic Research. 2020 October; 26(4):255-264.          | ✓                             |
|   9. | Employing a Chatbot for News Dissemination during Crisis: Design, Implementation and Evaluation                            | (Maniou & Veglis, 2020)    | Future Internet 2020, 12, 109                                         | ✓                             |
|   10 | FeelFit - Design and Evaluation of a Conversational Agent to Enhance Health Awareness                                      | (Meier et al., 2020)       | Fortieth International Conference on Information Systems, Munich 2019 | ✓                             |
|  11. | How to Evaluate Health Applications with Conversational User Interface?                                                    | (Denecke & Warren, 2020)   | Digital Personalized Health and Medicine:                             | ✓                             |

|   No | Judul Publikasi                                                                  | Penulis                | Nama Jurnal/Prosiding                            | Artikel Lengkap (full pdf)?   |
|------|----------------------------------------------------------------------------------|------------------------|--------------------------------------------------|-------------------------------|
|      |                                                                                  |                        | Proceedings of MIE 2020                          |                               |
|  12. | Self-Anamnesis with a Conversational User Interface: Concept and Usability Study | (Denecke et al., 2018) | Methods Information Med 2018; 57(05/06): 243-252 | ✓                             |

### 2.2 Digital Personal Assistant

Digital personal assistant juga dikenal dengan nama lain seperti intelligent personal assistant, agen percakapan (conversational agents), chatbot, pembicara cerdas (smart speakers), atau agen yang dikendalikan suara (voice-controlled agent) (Lopatovska et al., 2020). Semua istilah tersebut merujuk kepada sebuah sistem yang dapat mengerti dan memberikan respon dari input yang diberikan dari pengguna serta memproses perintah dari pengguna (Santos et al., 2018). Kemampuan dari digital personal assistant dapat membantu pengguna dalam beragam aktivitas sehari-hari seperti mengelola jadwal, menganalisis kesehatan pengguna yang terhubung dengan wearable device bahkan dapat berkomunikasi dengan pengguna seperti berbicara dengan manusia sebenarnya (Han &amp; Yang, 2018). Pemanfaatan digital personal assistant telah banyak dilakukan oleh berbagai jenis perusahaan dan telah banyak penelitian yang memanfaatkan digital personal assistant dengan berbagai fungsi dan karakteristik. Kategori digital personal assistant sesuai tren pemanfaatannya adalah sebagai berikut (Koetter et al., 2019).

1. Virtual, Intelligent, Cognitive, Digital, Personal assistant (VPA). Agen yang menjalankan tugas dengan cerdas berdasarkan perintah dari pengguna baik secara lisan atau tulisan dan memanfaatkan bantuan basis data dan preferensi pengguna yang sudah terpersonalisasi. Contoh dari VPA adalah Siri dari Apple dan Alexa milik Amazon
2. Specialized Digital Agents (SDA). Agen yang fokus pada domain keahlian tertentu dan bertujuan untuk mencapai target tertentu. SDA dapat digunakan dalam layanan pelanggan dan juga untuk tugas dukungan internal.
3. Embodied Conversational agents (ECA) yaitu agen dengan animasi visual seperti avatar atau robot dan ucapan yang disampaikan oleh agen dikombinasikan dengan gerak tubuh dan ekspresi wajah.

4. Chatterbots yaitu agen yang fokus pada obrolan ringan dan percakapan realistis dan tidak berorientasi pada tugas.

Berdasarkan penjelasan jenis-jenis tren pemanfaatan digital personal assistant, penelitian pada studi kasus PT Asuransi Jiwa Sequis Life lebih sesuai dengan jenis pemanfaatan specialized digital agents. Hal ini dikarenakan digital personal assistant yang akan dikembangkan berfungsi secara khusus untuk membantu customer dalam proses pembelian asuransi. Digital personal assistant akan membantu peran customer service dan memiliki kemampuan yang sesuai dengan fungsi dari customer service. Secara spesifik, target yang ingin dicapai oleh digital personal assistant adalah meningkatkan penjualan asuransi dengan menyediakan layanan yang dapat membantu customer dalam proses pembelian. Oleh karena itu, digital personal assistant sesuai dengan pemanfaatan jenis specialized digital agents.

Selain itu, pengategorian digital personal assistant juga dapat dilihat dari fungsi yang dijalankan serta bagaimana penyesuaian desain interaksi untuk masing-masing fungsi tersebut. Kategori penggunaan digital personal assistant (Følstad et al., 2019) adalah sebagai berikut.

1. Customer support yaitu asisten yang memberikan bantuan kepada pengguna yang menanyakan hal tertentu atau membutuhkan perhatian. Peran asisten adalah untuk mengidentifikasi akar masalah pengguna dan memberikan solusi yang memungkinkan. Ciri dari asisten customer support adalah bentuk komunikasi dalam bentuk free text, dan obrolan dalam jangka waktu yang pendek. Pengguna menanyakan sebuah hal dan memerlukan balasan yang cepat dan tepat dari asisten.
2. Personal assistant adalah asisten yang melayani pengguna dengan memberikan informasi yang dibutuhkan pengguna dan melakukan sebuah perintah dari pengguna, seperti mengirim email. Personal assistant memerlukan interaksi dalam jangka waktu yang lebih panjang dan perlu disesuaikan dengan karakteristik pengguna. Bentuk komunikasi personal assistant cenderung sama dengan customer support yaitu dengan bentuk free text, namun hal yang paling

- membedakan adalah personal assistant memiliki akses kepada berbagai data atau perangkat pengguna yang mungkin akan diperintahkan oleh pengguna.
3. Content curator adalah asisten yang merekomendasikan konten tertentu kepada pengguna. Asisten lebih cenderung mengarahkan pengguna terkait tugas tertentu atau secara inisiatif memberikan informasi yang dinilai perlu bagi pengguna. Oleh karena itu tampilan obrolan dari content curator terdiri dari berbagai menu yang bisa dipilih oleh pengguna.
4. Coaching adalah asisten yang bertindak sebagai pelatih dari suatu topik tertentu seperti edukasi, terapi, atau olahraga. Oleh karena itu salah satu ciri dari asisten coaching adalah adanya pertemuan rutin antara pengguna dan asisten. Asisten juga berperan untuk memberikan pengingat tugas atau kegiatan tertentu.

Sesuai dengan fungsi dari digital personal assistant yang akan dikembangkan pada PT Asuransi Jiwa Sequis Life adalah untuk membantu customer dalam proses pembelian. Digital personal assistant juga akan berperan sebagai customer service sehingga fungsifungsi dari customer service akan diimplementasikan pada digital personal assistant. Hal ini sesuai dengan jenis digital personal assistant sebagai customer support dilihat dari fungsi yang akan dilakukan oleh digital personal assistant. Salah satu dari ciri jenis customer support adalah pengguna membutuhkan balasan yang cepat dari pertanyaan yang diajukan. Fungsi tersebut sesuai dengan digital personal assistant yang akan dikembangkan yang harus dapat memberikan respon dalam proses pembelian asuransi secara cepat agar customer tidak berubah pikiran saat memiliki kendala dalam proses pembelian.

Tahapan yang dilakukan dalam perancangan digital personal assistant adalah sebagai berikut (Shevat, 2017).

1. Mendefinisikan dan mengeksplorasi use case. Pada tahapan ini ditentukan tujuan dan fungsionalitas yang dibutuhkan dalam perancangan. Tahapan ini juga berisi aktivitas untuk pembuatan persona dari pengguna, dan memahami kejelasan dari merek dan atribut lain yang mempengaruhi desain.
2. Membuat skrip percakapan. Tahapan ini berisi pembuatan skrip percakapan sesuai dengan use case yang telah dibuat pada tahapan sebelumnya.

3. Merancang dan menguji. Tahapan ini berisi pembuatan prototipe dari aplikasi dan melakukan pengujian dari prototipe tersebut untuk melakukan validasi asumsi dari skrip dan prototipe yang telah dibuat.
4. Meninjau pembuatan digital personal assistant. Tahapan ini terdiri dari aktivitas meninjau berbagai cara untuk mengimplementasikan digital personal assistant.
5. Analisis dan peningkatan berkelanjutan. Tahapan ini terdiri aktivitas untuk mengevaluasi dari digital personal assistant yang telah dibuat dan memahami hal apa yang dapat diperbaiki.

### 2.3 Desain Interaksi

Desain interaksi merupakan perancangan produk yang interaktif untuk mendukung orang-orang berkomunikasi dan berinteraksi dalam kehidupan sehari-hari dan pekerjaan mereka (Sharp et al., 2019). Desain interaksi dipandang sebagai dasar dari berbagai disiplin ilmu, bidang, dan pendekatan yang berkaitan dengan meneliti dan merancang sistem berbasis, komputer untuk orang-orang. Siklus hidup dari desain interaksi secara umum dapat dilihat pada Gambar 2.5

Gambar 2.5 Siklus Hidup Desain Interaksi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000012_9b3d1eee01a436376128439dba9a9bd1c073198610fcf82e23a0612c7dedd236.png)

(Sumber: Sharp et al., 2019)

Aktivitas yang dilakukan untuk setiap fase dalam siklus desain interaksi adalah sebagai berikut:

1. Menentukan kebutuhan. Tahapan ini berisi aktivitas untuk mengetahui target pengguna dari sistem yang dirancang dan apa saja dukungan yang dapat diberikan kepada pengguna. Kebutuhan dari desain interaksi terdiri dari beberapa jenis yaitu

- kebutuhan fungsional, kebutuhan data, karakteristik pengguna, tujuan kegunaan, dan tujuan pengalaman pengguna.
2. Merancang desain alternatif. Tahapan ini merupakan aktivitas utama dalam mendesain karena pada tahapan ini desainer menyampaikan ide-ide untuk memenuhi kebutuhan. Tahapan ini terdiri dari dua aktivitas yaitu desain konseptual dan desain konkrit. Desain konseptual merupakan aktivitas pembuatan model konseptual dari sistem yang dibuat. Model konseptual menggambarkan abstraksi dari apa yang dapat dilakukan orang-orang dengan dari sistem dan konsep yang diperlukan untuk memahami bagaimana orang-orang berinteraksi dengan sistem tersebut. Desain konkrit mempertimbangkan produk secara lebih rinci. Hal ini terdiri dari warna, suara, gambar yang digunakan, desain menu, dan desain ikon. Secara spesifik desain konkrit merujuk pada perancangan user interface (UI).
3. Membuat prototipe. Desain interaksi melibatkan perancangan produk interaktif dan salah satu cara untuk melibatkan pengguna dalam perancangan produk tersebut adalah dengan menggunakan prototipe.
4. Mengevaluasi desain interaksi. Tahap ini terdiri dari proses untuk menentukan kegunaan dan penerimaan sistem yang diukur berbagai kriteria kegunaan dan pengalaman pengguna. Evaluasi ini tidak menggantikan aktivitas yang berkaitan dengan penjaminan kualitas dan pengujian produk untuk memastikan produk akhir dapat berjalan sesuai dengan tujuan. Tahapan ini akan melengkapi proses tersebut dan memastikan produk akhir tidak hanya berjalan sesuai tujuan namun juga memastikan pengguna dapat menggunakan produk dan menerima produk dengan baik.

Siklus dari desain interaksi merupakan sebuah proses yang berjalan secara terus menerus, sehingga sangat mungkin terjadi beberapa proses perlu diulang untuk mengidentifikasi kebutuhan yang belum didefinisikan pada proses awal. Karakteristik dari desain interaksi adalah adanya keterlibatan pengguna, melakukan identifikasi usability goal dan user experience goal yang jelas, dan iteratif. Fokus utama dari desain interaksi adalah user experience (UX). Hal ini dapat diartikan bahwa desain interaksi fokus merancang produk agar dapat berjalan dan digunakan oleh pengguna. Oleh karena itu desain interaksi tidak terikat pada cara tertentu dalam melakukan desain, namun menawarkan berbagai metode, teknik dan kerangka kerja yang sangat tergantung dengan waktu dan konteks perancangan produk (Poggenpohl, 2007).

### 2.4 User-Centered Design

User-centered design (UCD) adalah sebuah pendekatan desain interaksi yang digunakan oleh pengembang dan desainer untuk memastikan produk yang dibuat sesuai dengan kebutuhan dari pengguna. (Lowdermilk, 2013). User experience (UX) adalah satu fokus utama dari UCD yang termasuk keseluruhan pengalaman pengguna dengan produk baik secara fisik maupun reaksi emosi. UCD merupakan pendekatan yang efisien dan efektif dalam perancangan dan pengembangan sebuah produk karena dapat mengurangi biaya pengembangan dan risiko kegagalan dari produk. Setiap tahapan dalam UCD yang selalu melibatkan pengguna menjamin hal tersebut. Digital assistant yang didesain dalam penelitian ini memerlukan pendekatan yang sesuai untuk memenuhi kebutuhan pengguna. Oleh karena itu, UCD menjadi pendekatan yang sesuai dalam merancang digital assistant. UCD memiliki beberapa prinsip untuk memberikan panduan dalam perancangan interaksi yang sesuai pemahaman manusia dan interpretasi dari sekelilingnya. Prinsip-prinsip desain dari UCD adalah sebagai berikut:

1. Prinsip kedekatan (Prinsip Gestalt). Prinsip ini menyatakan bahwa desainer merasakan hubungan antara objek berdekatan. Hal ini bertentangan dengan objek yang berjauhan yang dinilai memiliki hubungan yang sedikit. Oleh karena itu prinsip kedekatan erat dengan pengelompokan yaitu hubungan dari objek dapat dirasakan lebih kuat jika objek-objek yang berdekatan atau dalam kelompok yang sama. Contoh penggunaan dari prinsip kedekatan adalah pengelompokan submenu yang memiliki fungsi yang hampir bersamaan dalam satu menu.
2. Prinsip visibilitas yaitu prinsip yang menyatakan bahwa isyarat visual harus ada untuk membantu pengguna memahami status aplikasi.
3. Prinsip keunggulan visual yaitu pentingnya mengarahkan perhatian pengguna kepada objek yang lebih besar, lebih cerah, atau lebih menonjol.
4. Prinsip umpan balik visual yang menyatakan bahwa aplikasi harus merespon input dari pengguna dan menandakan bahwa input dari pengguna telah diterima atau sedang dalam pemrosesan.

5. Prinsip hierarki atau hierarki visual menyatakan bahwa aplikasi harus menyediakan indikator visual untuk membantu pengguna memahami bagaimana aplikasi disusun.
6. Prinsip konsistensi menyatakan bahwa tugas dalam aplikasi harus berfungsi seperti yang diharapkan. Desainer tidak boleh membuat alur kerja yang baru dari sebuah alur kerja yang telah dipahami oleh pengguna dalam menyelesaikan tugas tertentu.
7. Prinsip konfirmasi yaitu prinsip yang menunjukkan aplikasi harus menyampaikan verifikasi untuk memastikan pengguna melakukan tindakan yang tidak diinginkan.

Secara umum proses dari UCD merujuk kepada proses dari desain interaksi yang telah dijelaskan dari Gambar 2.5. Walaupun beberapa penelitian sebelumnya menggunakan proses dari UCD dengan jumlah tahapan yang berbeda (Pricilla et al., 2018; Stuij et al., 2020), namun proses utama yang dilakukan sesuai dengan siklus dari desain interaksi yang terdiri dari menentukan kebutuhan, merancang desain alternatif, membuat prototipe, dan mengevaluasi desain interaksi. Gambar 2.6 menunjukkan aktivitas yang perlu dilakukan dalam perancangan produk dengan pendekatan UCD dari tahap menentukan kebutuhan hingga membuat prototipe dari produk (Bahja et al., 2020). Tahap evaluasi desain dilakukan secara terpisah dengan pendekatan evaluasi kegunaan yang akan dijelaskan pada bagian selanjutnya.

Gambar 2.6 Proses User-centered design

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000013_f9a7d3cfc5dec2935b509c419ad5ee11fae7a734f109a973be2e93ab6cb1cea7.png)

(Sumber: Bahja et al., 2020)

User study merupakan kegiatan pengumpulan data dari pengguna secara mendalam. Wawancara, focus group discussion, dan observasi dapat dilakukan dalam tahap ini. Setelah data berhasil dikumpulkan, kegiatan analisis data dilakukan dengan melakukan koding dari data dan brain storming untuk menemukan topik yang menaik. Kegiatan user study dan analisis data termasuk dalam aktivitas yang dilakukan dalam tahap menentukan kebutuhan pada siklus desain interaksi. Selanjutnya kegiatan idea creation dilakukan dengan melakukan perancangan desain skenario. Kegiatan ini termasuk dalam tahap merancang desain alternatif pada siklus desain interaksi. Kegiatan terakhir adalah product concept yaitu kegiatan membuat desain prototipe sesuai alternatif yang telah dirancang pada tahap sebelumnya. Kegiatan product concept sesuai dengan tahap membuat prototipe dalam siklus UCD.

### 2.5 Conversational UX Design

Conversational UX Design merujuk kepada perancangan antarmuka pengguna yang menggunakan teks atau suara untuk berinteraksi dengan pengguna (Sugisaki &amp; Bleiker, 2020). Produk dari conversational UX design adalah conversational user interface (CUI). Perbedaan antara perancangan antarmuka dari personal digital assistant (CUI) dengan perancangan antarmuka situs web atau aplikasi yang tergolong dalam Graphical User Interface (GUI) yaitu adanya perancangan percakapan yang terjadi antara digital personal assistant dengan pengguna (Jain et al., 2018). Karakteristik utama dari CUI dari bentuk antarmuka pengguna lainnya, yaitu Sugisaki dan Bleiker (2020):

1. Komunikasi yang berurutan yaitu interaksi pada CUI bergantung pada giliran dalam percakapan. CUI terbatas dalam memberikan petunjuk mengenai hal yang akan terjadi berikutnya serta informasi apa yang dibutuhkan untuk menyelesaikan suatu fungsi. Sementara GUI menawarkan fleksibilitas dalam penyajian opsi dan fitur yang memungkinkan pengguna mengakses panel kontrol dalam menjalankan fungsi.
2. Sistem tak terlihat dan model percakapan yang mengacu kepada kemampuan CUI dalam menyampaikan struktur dan logika hanya melalui interaksi progresif yaitu percakapan. Kondisi ini menuntut pengguna untuk mengikuti instruksi atau perintah untuk mengetahui kapabilitas sistem.

3. Kebebasan berinteraksi dan inisiatif pengguna menunjukkan kondisi dimana pengguna yang dapat mengajukan fungsionalitas atau informasi di luar konteks percakapan dalam konteks ekspresi verbal apapun.
4. Fleksibilitas untuk berekspresi. CUI memberikan kebebasan pengguna dalam memberikan input kepada sistem. Akibatnya, pada CUI pengguna tidak perlu memahami komputer, namun komputer harus dapat memahami input dari pengguna.

Hal yang mendasari CUI adalah adanya percakapan untuk berinteraksi dengan pengguna. Oleh karena itu, dalam melakukan perancangan CUI perlu memahami prinsip perancangan percakapan yang terdiri dari (Holmes et al., 2019):

- a. Desain penerima (recipient design) yaitu perancangan percakapan menyesuaikan dengan tingkat pemahaman pengguna .
- b. Minimalisasi (minimization) yaitu memastikan interaksi dengan pengguna sesingkat dan sesederhana mungkin.
- c. Perbaikan (repair) yaitu kemampuan dalam memperbaiki dari kesalahan dan membantu pengguna untuk memahami.

Selain itu, terdapat empat tipe percakapan utama yang dapat dijadikan pertimbangan dalam merancang percakapan pada digital personal assistant yaitu: (Holmes et al., 2019; Moore &amp; Arar, 2017)

1. Percakapan biasa yaitu jenis interaksi yang dilakukan sehari-hari yang mencakup untuk menyampaikan kabar, menyampaikan saran atau menawarkan bantuan. Tujuan dari percakapan biasa yaitu meningkatkan ikatan dengan pengguna sehingga membutuhkan fleksibilitas.
2. Percakapan pelayanan adalah jenis interaksi yang dilakukan dengan customer service atau representatif organisasi. Percakapan ini terdiri dari memberikan jawaban dari pertanyaan atau melakukan aksi atau memandu pengguna dalam menghadapi permasalahan. Jenis percakapan ini biasanya menyampaikan salam, menjelaskan diri, mengidentifikasi layanan dan langsung menawarkan bantuan dan fungsi yang dibutuhkan pengguna.

3. Percakapan pengajaran merupakan jenis interaksi yang biasa terjadi dalam ruang kelas atau dengan seorang tutor. Satu pihak mencari pengetahuan dan pihak lain memberikan pengetahuan dan menguji pengetahuan. Jenis percakapan ini biasanya dilakukan secara rutin dengan pihak pengajar menanyakan pengetahuan murid.
4. Percakapan konseling adalah jenis interaksi yang dilakukan dengan terapis, konselor atau penasehat. Percakapan terjadi dengan pengguna memimpin percakapan dan mencari saran dari penasehat. Jenis percakapan ini biasanya terjadi ketika pengguna melaporkan permasalahan yang dihadapi dan meminta masukan atau nasehat untuk mengelola permasalahan tersebut.

Pengguna dan sistem percakapan berinteraksi hanya melalui percakapan yang mengalir antara kedua belah pihak. Interaksi tersebut terdiri dari tiga jenis sesuai bagaimana pengguna dapat menginisiasikan dan mengontrol percakapan. Tiga jenis interaksi tersebut yaitu (McTear, 2021):

1. User-initiated dialogue. Jenis interaksi ini dimulai dengan inisiasi dari pengguna. Contoh penerapan interaksi yaitu pada smart-speakers dan asisten virtual. Interaksi antara kedua belah pihak tergolong singkat dan terdiri dari pertukaran giliran di mana pengguna mengajukan pertanyaan atau mengeluarkan perintah dan sistem merespon. Contoh alur percakapan dari user-initiated dialogue dapat dilihat pada

Tabel 2.2 Contoh Alur Percakapan User-Initiated Dialogue

| Contoh menanyakan informasi   | Contoh menanyakan informasi                                                 |
|-------------------------------|-----------------------------------------------------------------------------|
| Pengguna:                     | Bagaimana perkiraan cuaca di Frankfurt besok?                               |
| Sistem:                       | Di Frankfurt besok akan cerah dengan suhu paling tinggi dan paling rendah 9 |
| Contoh memberikan perintah    | Contoh memberikan perintah                                                  |
| Pengguna:                     | Pasang alarm pada pukul 7 pagi besok                                        |
| Sistem:                       | Alarm dipasang untuk pukul 7 AM pada Jumat 28 Agustus                       |

(Sumber: McTear, 2021)

Keberhasilan interaksi pada jenis user-initiated dialogue ditentukan oleh masukan dari pengguna dalam bentuk yang dapat dipahami oleh sistem dan pengguna juga harus memasukkan seluruh informasi yang dibutuhkan agar sistem dapat menjalankan perintah atau merespon pertanyaan dari pengguna. Selain itu pengguna juga harus menyampaikan pertanyaan atau perintah tanpa ada ketidaklancaran. Oleh karena itu, perlu dirancang daftar query dan perintah yang dapat dipahami oleh sistem.

3. System-directed dialogue. Pada jenis interaksi ini, sistem percakapan yang mengontrol dialog. Terdapat beberapa jenis dari system-directed dialogue yaitu:
- a. Pro-active dialogues yaitu dialog yang diinisiasi oleh sistem secara proaktif. Contoh aplikasi dari jenis ini adalah sistem percakapan yang menyampaikan pengingat kepada pengguna untuk meminum air mineral. Contoh rancangan percakapan sistem pengingat dapat dilihat pada Gambar 2.7
- b. Instructional dialogues yaitu dialog yang diinisiasi oleh pengguna yang mencari petunjuk. Contoh penerapan dari jenis dialog ini pada aplikasi resep online yang menyediakan sekumpulan instruksi dengan masukan dari pengguna yang sangat terbatas selain masukan untuk instruksi selanjutnya atau mengulang instruksi
- c. Slot-filling dialogues yaitu dialog yang diinisiasi oleh pengguna yang meminta layanan tertentu. Slot-filling dialogue serupa dengan pengisian

Gambar 2.7 Contoh Alur Percakapan Pro-active Dialogue

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000014_4865d514d6a87b96c32465582ca3c1bac4fbe29dba5154ab896d9877e70d4833.png)

(Sumber: McTear, 2021)

formulir pada aplikasi atau website. Contoh dari jenis dialog ini adalah sistem pemesanan penerbangan. Sistem mengontrol interaksi dengan menanyakan sejumlah pertanyaan untuk mengetahui kebutuhan pengguna dan membantu menyelesaikan tugas tersebut. Contoh percakapan dengan sistem percakapan untuk pemesanan penerbangan dapat dilihat pada Tabel 2.3.

Tabel 2.3 Contoh Alur Percakapan Slot-filling Dialogue

| Contoh percakapan reservasi hotel   | Contoh percakapan reservasi hotel                                       |
|-------------------------------------|-------------------------------------------------------------------------|
| Pengguna1                           | Saya ingin memesan tiket pesawat                                        |
| Sistem1                             | Ke mana tujuan penerbangan Anda?                                        |
| Pengguna2                           | Boston                                                                  |
| Sistem2                             | Tanggal berapa Anda ingin berangkat?                                    |
| Pengguna3                           | 28 Agustus                                                              |
| Sistem 3                            | (Sistem terus mengajukan pertanyaan hingga seluruh informasi terpenuhi) |

(Sumber: McTear, 2021)

4. Multi-turn open-domain dialogue. Jenis dialog ini merupakan kombinasi dari kedua jenis lainnya dengan kondisi sistem dan pengguna saling bergantian berkomunikasi dalam percakapan alami seperti antar manusia. Hal ini mendorong percakapan yang meluas ke berbagai pilihan dan melibatkan berbagai topik. Jenis dialog ini perlu pemanfaatan teknologi kecerdasan buatan dan banyak diteliti dalam topik Conversational AI.

### 2.6 Heuristic Evaluation of Conversational Design

Evaluasi terhadap sistem percakapan atau conversational system membutuhkan prinsipprinsip yang berbeda dari prinsip evaluasi sistem berbasis web atau aplikasi. Hal ini dikarenakan perancangan sistem percakapan memiliki desain dan elemen yang berbeda. Oleh karena itu, sebuah prinsip evaluasi dikembangkan yaitu heuristic evaluation of conversational design. Prinsip-prinsip ini dikembangkan dari prinsip heuristic evaluation yang dicetuskan oleh Jakob Nielsen dan Rolf Molich pada tahun 1994. Nielsen dan Molich menyusun 10 prinsip yang dapat digunakan untuk mengidentifikasi masalah usability dari sebuah sistem. 10 prinsip yang disusun oleh Nielsen dan Molich terdiri dari Visibility of System Status, Match between System and The Real World, User Control and Freedom, Consistency and Standard, Error Prevention, Recognition Rather than Recall, Flexibility and Efficiency of Use, Aesthetic and Minimalist Design, Help user Recognize, Diagnose and Recover from Errors, Help and Documentation.

Prinsip-prinsip heuristic evaluation yang telah disusun oleh Nielsen dan Molich kemudian diadaptasi agar dapat digunakan untuk mengevaluasi sistem percakapan (Langevin et al., 2021). Hasil adaptasi prinsip heuristic evaluation untuk desain percakapan menghasilkan 11 prinsip dengan menghapus satu prinsip yaitu Help and Documentation. Selain itu, terdapat penambahan dua prinsip baru yaitu Context Preservation dan Trustworthiness. Prinsip Recognition Rather than Recall juga diadaptasi menjadi Help and Guidance untuk menyesuaikan dengan desain percakapan. Penjelasan untuk setiap prinsip heuristic evaluation untuk desain percakapan sebagai berikut:

#### 1. Visibility of system status

Sistem harus dapat menginformasikan kepada pengguna mengenai proses yang sedang terjadi melalui umpan balik yang dapat dipahami pengguna dalam durasi waktu yang wajar serta tanpa membuat pengguna merasa kewalahan

#### 2. Match between System and The Real World

Sistem harus memahami dan berbicara menggunakan bahasa yang digunakan oleh pengguna baik dari kata, frasa, dan konsep yang dipahami pengguna dan suara yang sesuai. Sistem haru menghindari penggunaan istilah yang berorientasi sistem atau terminologi yang membingungkan. Berikan informasi yang muncul dengan alami dan logis serta gunakan elemen dialog yang membuat percakapan menjadi lebih lancar

3. User Control and Freedom

Pengguna sering memilih fungsi sistem secara tidak sengaja dan akan memerlukan opsi untuk dengan mudah keluar dari keadaan yang tidak diinginkan tanpa perlu menghadapi dialog yang diperpanjang. Sistem harus mendukung fitur batalkan dan ulangi

#### 4. Consistency and Standard

Pengguna tidak perlu bertanya-tanya apakah perbedaan kata, opsi, atau tindakan dapat berarti hal yang sama. Sistem perlu mengikuti aturan desain elemen visual dan interaksi. Pengguna juga harus dapat menerima respons yang konsisten bahkan jika mereka mengkomunikasikan fungsi yang sama dalam berbagai cara (dan modalitas). Dalam interaksi, sistem harus memiliki suara, gaya bahasa, dan kepribadian yang konsisten.

#### 5. Error Prevention

Hal utama yang perlu dipastikan daripada pesan kesalahan yang baik adalah desain percakapan dan antarmuka yang cermat untuk menghindari kemungkinan masalah terjadi. Bersiaplah untuk jeda, pengisi percakapan, dan gangguan, serta kegagalan dialog. Sistem peril secara proaktif mencegah atau menghilangkan potensi kondisi rawan kesalahan, dan memeriksa dan mengonfirmasi pengguna sebelum mereka melakukan tindakan

#### 6. Help and Guidance

Sistem harus memandu pengguna sepanjang dialog dengan mengklarifikasi kemampuan sistem. Fitur bantuan harus mudah diambil dan dicari. Sistem perlu memastikan pengguna fokus tugas, daftar langkah yang harus dilakukan, dan tidak terlalu besar. Serta, pastikan tindakan dan opsi terlihat saat dibutuhkan oleh pengguna.

#### 7. Flexibility and Efficiency of Use

Sistem perlu mendukung interaksi fleksibel berdasarkan konteks penggunaan dengan menyediakan pengguna dengan modalitas input dan output dan perangkat yang sesuai (atau disukai). Selain itu, menyediakan akselerator, seperti singkatan perintah, yang tidak terlihat oleh pemula tetapi mempercepat interaksi bagi para ahli, untuk memastikan bahwa sistem efisien.

#### 8. Aesthetic and Minimalist Design

Dialog tidak boleh berisi informasi yang tidak relevan atau jarang diperlukan. Sistem perlu menyediakan elemen interaksional yang diperlukan untuk melibatkan pengguna dan sesuai dengan tujuan sistem. Antarmuka harus mendukung interaksi singkat dan memperluas percakapan jika dibutuhkan olej pengguna.

#### 9. Help user Recognize, Diagnose and Recover from Errors

Pesan kesalahan dapat disampaikan menggunakan bahasa biasa (tanpa kode tertentu), menampilkan masalah dengan tepat, dan memberikan solusi konstruktutif.

#### 10. Context Preservation

Sistem perlu mempertahankan pelestarian konteks mengenai topik percakapan dalam sebuah sesi, dan jika memungkinkan di luar sesi. Hal ini memungkinkan pengguna untuk mereferensikan pesan sebelumnya untuk interaksi lebih lanjut serta mendukung maksud harapan pengguna dalam percakapan

#### 11. Trustworthiness

Sistem harus menyampaikan kepercayaan dengan menjaga privasi data pengguna, dan dengan bersikap transparan dan jujur dengan pengguna. Sistem tidak boleh mengklaim sebagai manusia

### 2.7 Analisis Tugas

Analisis tugas (task analysis) merupakan inti dari sebagian besar pekerjaan dalam humancomputer interaction (HCI). Analisis tugas dapat digunakan menggambarkan kebutuhan penggunaan sistem yang baru atau melakukan investigasi situasi penggunaan sistem saat ini (Diaper &amp; Stanton, 2003). Manfaat dari penggunaan analisis tugas adalah sebagai berikut (Sharp et al., 2019).

1. Memungkinkan desainer untuk membandingkan desain alternatif secara objektif berdasarkan tugas dan sub-tugas yang direncanakan oleh pengguna.
2. Memberikan pemahaman yang baik tentang interaksi pada berbagai tingkat abstraksi yang sesuai sehingga memfasilitasi desain yang baik.
3. Mendukung penggunaan kembali desain pada berbagai tingkat abstraksi.

Analisis tugas dapat digunakan untuk pengumpulan kebutuhan website, pengembangan strategi konten dan struktur situs, wireframing dan prototyping serta untuk melakukan pengujian usability (Usability.gov, n.d.-a). Terdapat dua jenis analisis tugas yaitu (1) analisis tugas kognitif yang fokus untuk memahami tugas yang membutuhkan pengambilan keputusan, penyelesaian masalah, ingatan, perhatian dan pertimbangan, (2) analisis tugas hirarki yang fokus pada dekomposisi tugas ke dalam bentuk sub-tugas (Usability.gov, n.d.-a).

### 2.8 Shneiderman's Eight Golden Rules of Interface Design

Salah satu aturan perancangan antarmuka yang terkenal adalah hasil karya dari Shneiderman yang berisi delapan aturan emas. Aturan dari Shneiderman telah banyak diimplementasikan oleh berbagai perusahaan untuk menghasilkan antarmuka yang menarik, produktif dan bebas frustrasi. Delapan aturan emas dari Shneiderman adalah sebagai berikut. (Shneiderman &amp; Plaisant, 2004).

1. Upayakan konsistensi dengan memanfaatkan ikon, warna hirarki menu, call-toaction, dan alur pengguna yang sudah dikenal saat merancang situasi dan urutan tindakan yang serupa dari sebuah sistem. Standardisasi cara penyampaian informasi dapat membantu pengguna dalam menerapkan pengetahuan yang dimiliki tanpa perlu mempelajari representasi yang baru.
2. Izinkan pengguna yang berpengalaman untuk memanfaatkan pintasan (shortcut). Semakin meningkatnya penggunaan, pengguna berpengalaman akan membutuhkan metode yang lebih cepat untuk menyelesaikan tugas.
3. Berikan umpan balik yang informatif. Hal ini diperlukan agar pengguna dapat mengetahui posisi saat ini dan proses yang sedang berlangsung. Setiap aksi yang dilakukan pengguna memerlukan umpan balik yang relevan dan dapat dipahami pengguna dan dalam durasi yang dapat diterima.
4. Desain dialog yang menghasilkan penyelesaian. Hal ini perlu dilakukan agar pengguna tidak menebak proses selanjutnya. Informasikan kepada pengguna hal apa yang menyebabkan aksi dari pengguna.
5. Tawarkan penanganan kesalahan yang sederhana. Ketika kesalahan terjadi, berikan informasi kepada pengguna terkait petunjuk dan tahapan sederhana yang dapat membantu menyelesaikan isu yang dihadapi sesegera mungkin.
6. Izinkan mengembalikan tindakan secara mudah. Rancangan yang dibuat harus dapat memberikan cara yang dapat dipahami pengguna untuk mengembalikan tindakan dari pengguna.
7. Mendukung lokus kontrol internal. Hal ini diperlukan agar memberikan kesan kepada pengguna bahwa pengguna memegang kontrol secara penuh terhadap proses yang terjadi dalam ruang digital.
8. Kurangi beban ingatan jangka pendek. Terbatasnya kemampuan manusia dalam menyimpan lima hal dalam satu waktu memengaruhi rancangan antarmuka.

Rancangan antarmuka harus cukup sederhana dengan hirarki informasi yang sesuai dan menggunakan proses pengenalan daripada menuntut pengguna untuk mengingat kembali.

Untuk memastikan rancangan desain interaksi yang dihasilkan merupakan rancangan yang memenuhi standar aspek desain interface, maka delapan aturan emas dari Shneiderman akan diimplementasikan pada desain interface yang dibuat. Proses perancangan desain interface pada penelitian ini akan terus mengacu kepada aturanaturan yang ditetapkan oleh Shneiderman. Penilaian akhir dari desain interface yang dihasilkan juga akan dievaluasi apakah sudah memenuhi aturan emas dari Shneiderman.

### 2.9 Evaluasi Usability

Evaluasi usability fokus untuk mengetahui kemampuan pengguna dalam mempelajari dan menggunakan sebuah aplikasi atau produk untuk mencapai sasaran tertentu (Sharfina &amp; Santoso, 2017). Tujuan utama dari evaluasi usability adalah apakah antarmuka yang telah dibuat dapat berguna bagi target pengguna dan pengguna dapat menjalan tugas seperti yang dirancang. (Sharp et al., 2019). Evaluasi usability dapat dilakukan dengan beberapa cara berikut: usability testing, focus group, wawancara, wireframe testing, first click testing dan survei kuesioner (Usability.gov, n.d.-b).

#### 2.9.1 Usability Testing

Usability testing dilakukan dengan tujuan untuk melakukan evaluasi dari produk atau layanan melalui proses pengujian dengan pengguna yang merepresentasikan layanan dan produk (Usability.gov, n.d.-c). Pada usability testing umumnya pengguna diminta melakukan tugas-tugas tertentu untuk mensimulasikan penggunaan sistem. Tugas-tugas yang akan disimulasikan oleh pengguna sesuai dengan fungsi yang ditetapkan berdasarkan kebutuhan pengguna (Sharp et al., 2019). Peran yang terlibat saat uji kegunaan adalah fasilitator yang biasanya dilakukan oleh UX researcher untuk menjelaskan cara dan langkah yang harus dilakukan. Tujuan usability testing adalah mengidentifikasikan masalah kegunaan, mengumpulkan dan mengolah data kualitatif dan kuantitatif serta menilai kepuasan partisipan dari produk atau layanan yang diberikan (Usability.gov, n.d.-c).

#### 2.9.2 Usability Questionnaire

Untuk mendukung hasil usability testing, maka dalam proses evaluasi usability dapat menggunakan kuesioner. Evaluasi chatbot tidak cukup menggunakan kuesioner usability pada umumnya karena evaluasi chat perlu dinilai dari faktor kecerdasan dalam percakapan, kepribadian dari chatbot dan antarmuka chatbot (S. J. Chung &amp; Lee, 2020). Oleh karena itu, penelitian ini akan menggunakan User Experience Questionnaire (UEQ) yang fokus untuk menilai user experience dari chatbot serta satu jenis kuesioner yang spesifik digunakan untuk mengevaluasi usability dari chatbot yaitu Chatbot Usability Questionnaire (CUQ). Pemilihan kombinasi kuesioner UEQ dan CUQ juga didorong hasil penelitian sebelumnya yang menunjukkan bahwa kombinasi dua kuesioner ini dalam mengevaluasi chatbot menghasilkan nilai korelasi yang lebih tinggi dibandingkan dengan kombinasi kuesioner System Usability Scale (Holmes et al., 2019).

##### 1. User Experience Questionnaire (UEQ)

User experience Questionnaire (UEQ) merupakan alat analisis kuantitatif yang lengkap untuk menilai usabilitas sistem sesuai dengan enam aspek dari UEQ. Tujuan utama dari UEQ adalah pengukuran user experience (UX) secara cepat dan langsung. UEQ dirancang tidak hanya untuk uji kegunaan normal, namun juga dapat digunakan secara online. UEQ terdiri dari 26 pertanyaan terkait kegunaan dan hasil dari UEQ dapat digunakan untuk membandingkan kualitas dari banyak sistem. Daftar pertanyaan dari UEQ dapat dilihat pada Gambar 2.8. Aspek penilaian UEQ terdiri dari (Schrepp et al., 2017):

1. Attractiveness yaitu impresi menyeluruh dari produk. Contoh pertanyaan terkait aspek attractiveness adalah apakah pengguna menyukai atau tidak menyukai.
2. Perspicuity yaitu aspek yang terkait apakah pengguna dengan mudah familiar dengan produk.
3. Efficiency adalah aspek yang mengukur seberapa sulit pengguna menyelesaikan sebuah tugas dan apakah interaksi yang dilakukan pengguna cukup efisien dan cepat.

4. Dependability adalah aspek yang menunjukkan pengguna memiliki kontrol dari interaksi dan melihat apakah pengguna dapat memprediksi prilaku dari sistem
5. Stimulation adalah aspek yang menilai ketertarikan pengguna terhadap sistem dan mengetahui apakah sistem cukup menyenangkan untuk digunakan oleh pengguna
6. Novelty adalah aspek yang terkait perhatian pengguna dan menilai apakah sistem cukup inovatif dan kreatif.

Saat ini silakan evaluasi produk dengan memilih satu lingkaran tiap baris item.

Gambar 2.8 Daftar Pertanyaan UEQ

|                      | 2 3 4   |    |    |                           |    |
|----------------------|---------|----|----|---------------------------|----|
| menyusahkan          |         |    |    | menyenangkan              |    |
| tak dapat dipahami   |         |    |    | dapat dipahami            |  2 |
| kreatif              |         |    |    | monoton                   |    |
| mudah dipelajari     |         |    |    | sulit dipelajari          |  4 |
| bermanfaat           |         | O  | O  | kurang bermanfaat         |  5 |
| membosankan          |         |    |    | mengasyikkan              |    |
| tidak menarik        |         |    |    | menarik                   |    |
| tak dapat diprediksi |         |    |    | dapat diprediksi          |    |
| cepat                |         |    |    | lambat                    |    |
| berdaya cipta        |         | O  |    | konvensional              | 10 |
| menghalangi          |         |    | O  | mendukung                 | 11 |
| baik                 |         |    |    | buruk                     | 12 |
| rumit                |         |    |    | sederhana                 | 13 |
| tidak disukai        |         |    |    | menggembirakan            | 14 |
| lazim                |         |    |    | terdepan                  | 15 |
| tidak nyaman         |         |    |    | nyaman                    | 16 |
| aman                 |         |    |    | tidak aman                | 17 |
| memotivasi           |         |    |    | tidak memotivasi          | 18 |
| memenuhi ekspektasi  |         |    |    | tidak memenuhi ekspektasi | 19 |
| tidak efisien        |         |    |    | efisien                   | 20 |
| jelas                |         |    |    | membingungkan             | 21 |
| tidak praktis        |         |    |    | praktis                   | 22 |
| terorganisasi        |         |    |    | berantakan                | 23 |
| atraktif             |         |    |    | tidak atraktif            | 24 |
| ramah pengguna       |         |    |    | tidak ramah pengguna      | 25 |
| konservatif          |         |    |    | ino vatif                 | 26 |

Sumber: (Santoso et al., 2016)

##### 2. Chatbot Usability Questionnaire (CUQ)

Chatbot Usability Questionnaire merupakan kuesioner yang disusun berdasarkan prinsip-prinsip User Experience dari chatbot dan disediakan oleh ALMA Chatbot Test tool (Martin et al., 2017). CUQ secara spesifik menilai kepribadian, orientasi, navigasi, pemahaman, respon, penanganan kesalahan, dan kecerdasan chatbot. CUQ terdiri dari 16 pertanyaan dan dirancang dapat dibandingkan dengan penilaian dari kuesioner SUS (Holmes et al., 2019). Jawaban yang tersedia dari pertanyaan pada CUQ yaitu lima skala yang terdiri dari sangat tidak setuju hingga sangat setuju. Daftar pertanyaan CUQ dapat dilihat pada

Tabel 2.4.

Tabel 2.4 Daftar Pertanyaan CUQ

|   No | Pertanyaan                                                 |
|------|------------------------------------------------------------|
|   1. | The chatbot's personality was realistic and engaging       |
|   2. | The chatbot seemed too robotic                             |
|   3. | The chatbot was welcoming during initial setup             |
|   4. | The chatbot seemed very unfriendly                         |
|   5. | The chatbot explained its scope and purpose well           |
|   6. | The chatbot gave no indication as to its purpose           |
|   7. | The chatbots was easy to navigate                          |
|   8. | It would be easy to get confused when using the chatbot    |
|   9. | The chatbot understood me well                             |
|  10. | The chatbot failed to recognise a lot of my inputs         |
|  11. | Chatbot responses were useful, appropriate and informative |
|  12. | Chatbot responses were not relevant                        |
|   13 | The chatbot coped well with any errors or mistakes         |
|  14. | The chatbot seemed unable to handle any errors             |
|  15. | The chatbot was very easy to use                           |
|  16. | The chatbot was very complex                               |

(Sumber: Holmes et al., 2019)

### 2.10 Cross-Cultural Adaptation

Instrumen penelitian dalam bahasa yang digunakan oleh partisipan menjadi salah satu hal penting yang perlu diperhatikan dalam sebuah penelitian (Santoso et al., 2016). Proses adaptasi instrumen dari bahasa asli kuesioner ke dalam bahasa dari partisipan menggunakan panduan cross-cultural adaptation (Beaton &amp; Guillemin, 2000). Tahapan yang dilakukan dalam cross-cultural adaptation terdiri dari:

1. Penerjemahan awal. Pada tahap ini instrumen penelitian diterjemahkan dari versi asli ke dalam bahasa target penerjemahan. Penerjemah yang dipilih merupakan penerjemah dwibahasa dengan bahasa ibu sesuai dengan bahasa target penerjemahan.
2. Sintesis. Pada tahap ini, hasil penerjemahan dari tahap pertama kemudian didiskusikan dengan peneliti dan menyelesaikan isu yang mungkin terjadi pada tahap pertama.
3. Back translation. Hasil penerjemahan yang telah didiskusikan kemudian diterjemahkan kembali ke bahasa asli instrumen penelitian. Proses penerjemahan dilakukan oleh penerjemah yang berbeda dari tahap pertama.
4. Tinjauan dari ahli. Hasil penerjemahan awal dan back translation kemudian ditinjau oleh para ahli. Kemudian isu-isu yang muncul akan diselesaikan untuk menghasilkan instrumen dalam versi yang siap untuk diuji.
5. Pengujian. Instrumen yang telah ditinjau oleh para ahli kemudian diuji kepada calon partisipan dari instrumen penelitian. Partisipan diminta untuk mengisi instrumen penelitian kemudian diwawancara mengenai pemahaman partisipan terhadap instrumen.

Panduan cross-cultural adaptation telah digunakan pada beberapa penelitian yang membutuhkan penerjemahan instrumen penelitian. Beberapa contoh penggunaan panduan cross-cultural adaptation yang spesifik pada kuesioner usability yang telah diadaptasi ke dalam bahasa Indonesia yaitu kuesioner SUS (Sharfina &amp; Santoso, 2017) dan kuesioner UEQ (Santoso et al., 2016). Hasil adaptasi dari dua penelitian ini menunjukkan hasil penerjemahan menunjukkan hasil yang reliable dan dapat digunakan oleh partisipan Indonesia.

### 2.11 Penelitian Sebelumnya

Perbandingan dengan penelitian sebelumnya dilakukan pada empat penelitian sebelumnya yang diperoleh dari proses systematic literature review. Analisis dengan penelitian sebelumnya dilakukan dengan membandingkan tujuan penelitian, hasil penelitian, serta menggunakan metode 3C2S (compare, contrast, criticize, summarize, dan synthesis). Selain itu, perbandingan dengan penelitian sebelumnya untuk menemukan kesamaan penelitian, perbedaan penelitian, kritik terhadap penelitian, rangkuman dari penelitian dan relevansi penelitian dengan penelitian yang dilakukan oleh peneliti. Hasil dari analisis tersebut dapat disimpulkan bahwa penelitian ini berbeda dengan empat penelitian terdahulu. Penelitian ini dinilai berbeda karena penelitian ini secara spesifik membahas conversational agent pada industri asuransi terutama pada objek studi kasus ini yaitu website Super You dari PT Asuransi Jiwa Sequis Life.

#### 2.11.1 Penelitian Evaluasi Usability dari Chatbot Layanan Kesehatan

Penelitian ke-1 dari Holmes (2019) yang melakukan pengujian kegunaan dari chatbot layanan kesehatan. WeightMentor adalah chatbot layanan kesehatan dalam bentuk suara untuk motivasi bantuan mandiri yang membantu mengelola berat badan pengguna. WeightMentor merupakan chatbot yang telah berjalan dan membutuhkan evaluasi kegunaan untuk memastikan fungsinya berjalan sesuai kebutuhan pengguna (Holmes et al., 2019). Penelitian ini fokus mengidentifikasikan bagaimana cara melakukan usability testing pada chatbot dan mengidentifikasikan apakah dapat menggunakan metode usability umumnya.

Penelitian ini menggunakan metode campuran yang terdiri kualitatif dengan pendekatan observasi ketika pengguna menjalankan tugas dan metode kuantitatif dengan pengisian kuesioner SUS, UEQ dan CUQ oleh pengguna pada akhir sesi usability testing. Penelitian ini menggunakan kombinasi tiga kuesioner sehingga penelitian ini juga mengetahui sejauh mana kuesioner kegunaan konvensional yang berbeda akan berkorelasi saat mengevaluasi kegunaan chatbot. Faktor-faktor usability yang dinilai pada penelitian ini terdiri dari matriks dari kuesioner SUS, matriks dari kuesioner UEQ, matriks dari kuesioner CUQ, waktu penyelesaian tugas, dan isu usability.

Salah satu relevansi yang dapat digunakan untuk penelitian ini adalah penggunaan kombinasi kuesioner UEQ dan CUQ dalam mengevaluasi chatbot. Sesuai dengan hasil dari penelitian ini dapat diimplementasikan karena korelasi UEQ dan CUQ dinilai lebih kuat dalam mengevaluasi chatbot. Penelitian ini juga menemukan bahwa jumlah optimal pengguna untuk mengidentifikasikan usability chatbot adalah 26 orang. Hasil uji kegunaan penelitian ini mengkonfirmasi apa yang sudah diketahui tentang chatbot bahwa chatbot sangat berguna karena antarmuka yang sederhana dan fungsionalitas yang digerakkan oleh percakapan. Namun, metode konvensional untuk menilai kegunaan dan pengalaman pengguna tidak seakurat ketika diterapkan pada chatbot.

#### 2.11.2 Penelitian Usability Test dari Chatbot Kesehatan Mental

Penelitian ke-2 dari Denecke, Vaaheesan dan Arulnathan (2015) yang melakukan pengembangan dan evaluasi chatbot yang dinamakan SERMO. SERMO merupakan chatbot yang bertujuan untuk membantu pengguna dengan gangguan kesehatan mental. Oleh karena itu membutuhkan sebuah chatbot yang memiliki kemampuan dalam berkomunikasi layaknya manusia dengan pengguna. Penelitian ini bertujuan untuk melakukan pengembangan chatbot yang dimulai dari pengumpulan kebutuhan, pengembangan sistem yang terdiri arsitektur dan fungsionalitas, dan evaluasi usability.

Metode untuk pengumpulan kebutuhan dilakukan dengan melakukan pencarian literatur, wawancara dan diskusi dengan para ahli. Metode usability yang digunakan adalah usability testing dengan menggunakan instrumen enam skenario tugas dan didukung dengan penggunaan kuesioner UEQ. Penelitian ini menggunakan lima subjek riset untuk melakukan usability testing sesuai dengan literatur terkait human computer interface yang menyatakan bahwa 80% masalah usability dapat dideteksi cukup dengan lima subjek riset.

Relevansi dari penelitian ini yaitu kuesioner UEQ dapat digunakan pada evaluasi chatbot serta emosi dari chatbot berpengaruh pada hasil usability. Temuan dari penelitian ini menunjukkan bahwa efisiensi, perspektif, dan daya tarik dinilai baik. Skala yang menggambarkan kualitas hedonis (stimulasi dan kebaruan) yaitu kesenangan penggunaan menunjukkan evaluasi netral.

#### 2.11.3 Penelitian Perancangan, Implementasi dan Evaluasi Chatbot untuk Penyebaran Berita

Penggunaan chatbot pada platform media berita menawarkan berbagai manfaat bagi jurnalis dan para profesional media serta pada saat yang sama memfasilitasi interaksi pengguna dengan informasi yang berguna dan terkini. Oleh karena itu dari Maniou dan Veglis (2020) bertujuan untuk melakukan perancangan, pengembangan dan evaluasi dari chatbot untuk penyebaran berita dalam kondisi krisis yang didasari oleh pandemi COVID-19. Secara spesifik, tujuan dari evaluasi usability dari chatbot adalah untuk mengetahui apakah chatbot yang dirancang dapat memenuhi fungsi tanggung jawab sosial dari pelaporan krisis secara efektif untuk menyampaikan informasi yang tepat waktu dan akurat mengenai pandemi COVID-19 kepada khalayak luas.

Metode yang digunakan untuk mengevaluasi kegunaan dari chatbot adalah metode kualitatif dengan melakukan focus group discussion menggunakan instrumen 10 openended questions yang telah dirancang. Usability testing dilakukan dengan cara membagi partisipan ke dalam dua grup yang terdiri dari mahasiswa jurnalisme dari universitas yang berbeda. Partisipan yang terlibat dalam penelitian ini dinilai layak mengevaluasi chatbot berita tersebut karena pengenalan mereka dengan aplikasi yang relevan. Selanjutnya, masing-masing focus group akan dipertemukan secara daring untuk mendiskusikan topik focus group discussion dan setiap isu yang diterima akan dipetakan ke dalam faktor-faktor evaluasi usability chatbot. Faktor-faktor evaluasi usability yang digunakan pada penelitian ini terdiri dari karakteristik kinerja, keandalan, fungsionalitas, personalisasi, interaksi, etika and tingkah laku dan aksesibilitas. Karakteristik evaluasi tersebut dapat digunakan sebagai perbandingan parameter evaluasi dalam penelitian ini.

Hasil dari penelitian ini menunjukkan manfaat implementasi chatbot pada platform media pada situasi krisis ketika pengguna membutuhkan informasi yang akurat dan terkini sesuai perkembangan kondisi krisis seperti pandemi COVID-19 yang terjadi. Pengenalan chatbot di sektor media telah menunjukkan bahwa chatbot dapat mengurangi beban kerja jurnalis secara signifikan sehingga memungkinkan jurnalis untuk berkonsentrasi pada kualitas, analisis dan pelaporan yang mendalam [14]. Chatbots juga dapat memfasilitasi narasi alternatif yang dapat disesuaikan berdasarkan preferensi pengguna. Hal ini penting dalam kasus pelaporan krisis, di mana penyebaran informasi yang akurat, tepat waktu, dan disesuaikan menjadi sangat penting bagi publik.

#### 2.11.4 Penelitian Pengembangan dan Evaluasi Usability dari Chatbot Pelatihan Kesehatan Gaya Hidup

Penelitian ke-4 dari Piao, Kim, Ryu dan Lee (2020) yang mengembangkan dan mengevaluasi chatbot yang berfungsi sebagai pelatih gaya hidup bagi para pekerja. Penelitian ini didasari oleh kondisi yang sulit untuk menemukan cara untuk berolahraga yang sesuai dengan aktivitas sehari-hari para pekerja.

Ruang lingkup penelitian ini terdiri dari tahap pengembangan dan evaluasi dari usability chatbot. Pengembangan chatbot menggunakan teknologi dari KakaoTalk dan evaluasi chatbot menggunakan program percakapan dari IBM. Evaluasi usability chatbot menggunakan metode campuran antara metode kualitatif dan kuantitatif. Metode kualitatif yang digunakan pada tahap evaluasi usability menggunakan instrumen skenario tugas. Penelitian ini juga mengembangkan kuesioner khusus untuk penelitian ini untuk melakukan penilaian kuantitatif terhadap chatbot.

Usability testing menggunakan technology acceptance model yang dikembangkan oleh IBM Watson. Faktor-faktor yang dinilai pada evaluasi usability terdiri dari kegunaan, kemudahan untuk digunakan dan keinginan untuk menggunakan. Penelitian ini menemukan bahwa chatbot dapat meningkatkan efektivitas dalam melakukan latihan olahraga yang repetitif dan sederhana.

#### 2.11.5 Penelitian Pengembangan dan Evaluasi dari Personalized Chatbot

Tujuan dari penelitian ini adalah didasari oleh permintaan untuk terus memantau kepatuhan pasien asma terhadap rencana perawatan pengobatan, penilaian pemicu lingkungan, dan pengelolaan asma dapat menjadi tantangan dalam pengaturan klinis tradisional dan membebani para profesional klinis.

Ruang lingkup penelitian ini adalah untuk melakukan perancangan, pengembangan dan evaluasi dari personalized chatbot untuk pasien dengan penyakit asma. Tahap evaluasi chatbot menggunakan metode kuantitatif dengan instrumen System Usability Scale

(SUS). Selain itu, evaluasi usability chatbot juga menggunakan metode kualitatif dengan instrumen skenario tugas. Faktor usability yang dinilai pada penelitian ini terdiri dari chatbot quality yang diturunkan menjadi naturalness, information delivery, dan interpretability serta technology acceptance.

Hasil penelitian ini menunjukkan keberhasilan dalam membuat prototipe sistem chatbot yang mampu berinteraksi dengan pasien asma dengan konteks pengetahuan yang mendalam dan personalisasi untuk memantau data terkait asma mereka dan membantu mereka mengelola asma mereka sendiri. Meskipun demikian, kBot yang dikembangkan bukanlah chatbot untuk diagnosis medis atau aplikasi pengambilan keputusan. Evaluasi usability kBot menunjukkan penerimaan yang besar terhadap kBot di antara para ahli domain dan non-domain sebagai sistem manajemen mandiri asma.

#### 2.11.6 Penelitian Perancangan dan Evaluasi Agen Percakapan untuk Peningkatan Kesadaran Kesehatan

Penelitian ke-6 merupakan penelitian pada bidang kesadaran kesehatan. Latar belakang permasalahan pada penelitian ini berawal dari perkembangan sistem kesehatan yang telah bertransformasi dan mengalami digitalisasi sehingga memungkinkan peningkatan jumlah data yang berhubungan dengan data kesehatan. Namun, kesadaran kesehatan individual dinilai masih belum cukup berkembang. Oleh karena itu,aplikasi FeelFit dirancang sebagai conversational agent untuk meningkatkan kesadaran kesehatan pengguna. Penelitian ini dimotivasi oleh pengakuan fakta bahwa banyak orang tidak melacak status kesehatan individu mereka (Palumbo 2017), sementara popularitas perangkat yang dapat dikenakan untuk mengukur berbagai parameter penting meningkat, dan VPA muncul lebih banyak dalam kehidupan sehari-hari.

Penelitian ini menggunakan metode campuran dari metode kuantitatif dan kualitatif. Metode kuantitatif menggunakan instrumen kuesioner untuk melakukan usability yaitu Usability Experience Questionnaire (UEQ). Metode kualitatif digunakan pada tahap usability testing dengan melakukan wawancara dan observasi saat partisipan menjalankan skenario tugas. Faktor-faktor penilaian usability chatbot yang digunakan pada penelitian ini terdiri dari empat komponen yaitu (1) usability yang terdiri novelty, stimulation, dependability, efficiency, perspicuity, attractiveness yang berasal dari parameter penilaian dari UEQ, (2) conversational agent yang menilai kepribadian dari chatbot, pemahaman bahasa, dan kelebihan data yang ditampilkan pada chatbot, (3) penyelesaian tugas dan penerimaan teknologi yang terdiri dari fleksibilitas yang dirasakan, persahabatan, pemahaman, kejelasan suara, konsistensi, kenyamanan, low cognitive demand, user experience yang konsisten, kesuksesan tugas, system reliability, dan kesesuaian dengan ekspektasi.

Hasil dari penelitian ini berupa evaluasi yang berhasil mengonfirmasi kebaruan dan kegunaan dari conversational agent, FeelFit. Hasil evaluasi juga menunjukkan bahwa conversational agent telah memenuhi prinsip-prinsip desain yang telah ditentukan. Hasil evaluasi juga menunjukkan conversational agent merepresentasikan solusi yang berguna untuk meningkatkan kesadaran kesehatan personal.

### 2.12 Kerangka Teoretis

Setelah membahas berbagai topik pada bagian-bagian sebelumnya, kerangka teoretis untuk penelitian ini dapat dilihat pada Gambar 2.9. Kerangka teoretis penelitian merupakan hasil dari tinjauan pustaka mengenai topik-topik terkait serta analisis terhadap penelitian terdahulu. Topik-topik yang mendasari penelitian ini adalah teori dasar mengenai evaluasi usability dan perancangan desain perbaikan digital personal assistant.

Evaluasi usability dilakukan dengan usability testing yang menggunakan analisis tugas dan evaluasi usability menggunakan kuesioner. Teori terkait analisis tugas dibutuhkan agar menjadi panduan untuk melakukan analisis kebutuhan dan proses apa saja yang perlu dilakukan dalam melakukan analisis tugas serta memahami apa saja prinsip dan instrumen yang digunakan untuk melakukan analisis tugas. Dua metode kuesioner yang digunakan yaitu User experience Questionnaire (UEQ) dan Chatbot Usability Questionnaire (CUQ). Kombinasi dua kuesioner dipilih untuk mendapatkan hasil usability yang spesifik untuk chatbot.

Hasil dari evaluasi usability memengaruhi terhadap perancangan desain perbaikan. Perancangan desain perbaikan akan mengikuti teori mengenai user-centered design dan conversational UX design. Teori ini memberikan kontribusi informasi mengenai prinsipprinsip dari user-centered design dan apa saja proses yang dilakukan agar desain interaksi semakin sesuai dengan kebutuhan pengguna. Selain itu, prinsip dari conversational UX design akan berkontribusi pada penentuan desain perbaikan.

Perancangan prototipe dari desain interaksi juga membutuhkan landasan teori mengenai digital personal assistant. Teori digital personal assistant diperlukan untuk mengetahui bagaimana cara merancang prototipe dari digital personal assistant dan apa saja fungsi dan fitur utama yang perlu ada dari digital personal assistant. Identifikasi komponen perbaikan pada desain digital personal assistant mengacu pada prinsip-prinsip dari Shneiderman's Eight Golden Rules of Interface Design.

Penelitian terdahulu juga berkontribusi pada penelitian ini untuk menggali perbedaan dan relevansi dengan penelitian ini. Penelitian terdahulu juga memberikan landasan teori mengenai evaluasi usability dan perancangan digital personal assistant serta informasi terkait penelitian terkini mengenai desain interaksi dari digital personal assistant untuk produk asuransi.

Gambar 2.9 Kerangka Teoretis

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000015_e9da996ccfe208557afbe6ef128cb6a7144069eee458191270640f05dca2100c.png)

## BAB III METODOLOGI PENELITIAN

Pada bab ini dijelaskan mengenai desain penelitian, tahapan penelitian, instrumen penelitian, metode pengumpulan dan pengolahan data serta jadwal penelitian. Penyusunan metodologi penelitian berdasarkan pertanyaan penelitian dan kerangka teoretis yang telah disusun pada bab sebelumnya.

### 3.1 Desain Penelitian

Tujuan dari penelitian ini adalah untuk melakukan evaluasi usability dari digital personal assistant yang ada pada situs asuransi Super You dan menghasilkan rekomendasi desain perbaikan dari prototipe digital personal assistant untuk situs asuransi Super You. Proses untuk menghasilkan rekomendasi perbaikan prototipe tersebut menggunakan pendekatan usercentered design untuk memastikan prototipe yang sesuai dengan kebutuhan pengguna. Selain itu, sesuai dengan tujuan penelitian tersebut, maka paradigma yang digunakan pada penelitian ini adalah evaluatif. Penelitian evaluatif bertujuan untuk menilai kinerja dari sesuatu dan memungkinkan peneliti untuk membandingkan hasil penelitian (Saunders et al., 2016). Berdasarkan pendekatan tersebut kemudian dirancang desain penelitian yang paling sesuai untuk menjalankan penelitian ini.

Penelitian studi kasus merupakan strategi dalam melakukan penelitian dengan melibatkan investigasi empiris terhadap fenomena tertentu dalam konteks kehidupan nyata dengan menggunakan berbagai bukti (Saunders et al., 2016). Tujuan dari penelitian studi kasus adalah melakukan penyelesaian masalah yang dihadapi suatu organisasi dengan melakukan analisis mendalam dan kontekstual terhadap situasi yang serupa dari organisasi lain (Sekaran &amp; Bougie, 2016). Berdasarkan pengertian tersebut, penelitian studi kasus sesuai dengan penelitian ini karena penelitian ini melakukan penyelesaian masalah dengan menganalisis dari penelitian terdahulu dari organisasi lain dan merancang solusi yang sesuai untuk organisasi ini.

Penelitian juga dapat dilihat berdasarkan cara yang dilakukan dalam pengolahan data, yaitu penelitian kualitatif, penelitian kuantitatif dan campuran. Pada penelitian ini menggunakan metode campuran (mixed methods) yang menggabungkan penelitian secara kualitatif dan kuantitatif. Penelitian kualitatif dilakukan pada saat pengumpulan data tahap usability testing dengan menjalankan skenario tugas dengan pengguna untuk menentukan kebutuhan dari pengguna terkait desain dari digital assistant. Penelitian kuantitatif dilakukan untuk mendapatkan respon dari pengguna dari desain digital assistant yang telah dibuat dengan menggunakan kuesioner evaluasi kegunaan yaitu Usability Experience Questionnaire (UEQ) dan Chabot Usability Questionnaire (CUQ). Proses penelitian yang dimulai dari pengolahan data kualitatif kemudian dilanjutkan dengan pengolahan data secara kuantitatif sesuai dengan salah satu jenis dari mix method research yaitu exploratory research. Exploratory research merupakan penelitian yang dimulai dengan fase kualitatif untuk menyelidiki pandangan dari partisipan kemudian data dianalisis untuk menghasilkan informasi yang akan divalidasi pada fase kuantitatif (Creswell, 2014).

Pemilihan sampel data dalam penelitian ini menggunakan purposive sampling yaitu memilih partisipan penelitian tidak secara acak dan tidak dalam jumlah yang besar (Creswell, 2014). Purposive sampling atau judgmental sampling memungkinkan peneliti untuk menggunakan penilaian tertentu untuk memilih kasus yang dapat membantu menjawab pertanyaan penelitian dan memenuhi tujuan dari penelitian (Saunders et al., 2016). Oleh karena itu strategi penyampelan purposive sampling dinilai sesuai untuk penelitian ini karena penelitian hanya akan memilih sejumlah target pengguna dari website Super You untuk melakukan usability testing dan mengisi kuesioner agar mendapatkan pandangan dan kebutuhan yang fitur personal digital assistant. Rangkuman terkait desain penelitian ini dapat dilihat pada Tabel 3.1.

Tabel 3.1 Desain Penelitian

| Komponen             | Keterangan                                                                  |
|----------------------|-----------------------------------------------------------------------------|
| Klasifikasi          | Mixed method research, Exploratory research                                 |
| Kategori Penelitian  | Studi Kasus                                                                 |
| Paradigma            | Evaluatif                                                                   |
| Tujuan Penelitian    | Mengetahui usability dari digital personal assistant pada chatbot SOVIA     |
| Hasil Penelitian     | Rekomendasi desain perbaikan digital personal assistant untuk chatbot SOVIA |
| Pengumpulan Data     | Usability Testing, Skenario Tugas, Kuesioner UEQ dan CUQ                    |
| Strategi Penyampelan | Purposive sampling                                                          |

### 3.2 Tahapan Penelitian

Tahapan penelitian disusun berdasarkan kerangka teoretis dan desain penelitian yang telah ditentukan. Pendekatan user-centered design yang dipilih pada penelitian ini juga disesuaikan pada penyusunan tahapan penelitian. Tahapan penelitian yang dilakukan dapat dilihat pada Gambar 3.1 dan penjelasan untuk setiap tahap dari alur penelitian sebagai berikut:

1. Identifikasi masalah. Penelitian ini dimulai dengan mengidentifikasi akar masalah berdasarkan data yang telah dikumpulkan. Data dikumpulkan melalui studi dokumen organisasi dan wawancara dengan narasumber dari organisasi. Identifikasi masalah dilakukan dengan cara melakukan gap analysis dari data yang telah dikumpulkan. Kemudian pemilihan akar masalah menggunakan diagram Ishikawa untuk memilih fokus penelitian yang dapat membantu menyelesaikan masalah yang dihadapi organisasi. Hasil yang didapatkan dari tahap ini adalah pertanyaan penelitian.
2. Tinjauan pustaka. Setelah mendapatkan pertanyaan penelitian, tahap selanjutnya adalah melakukan tinjauan pustaka yang sesuai dengan pertanyaan penelitian yang telah ditentukan. Penggalian pengetahuan terkait topik penelitian terutama yang berkaitan dengan evaluasi usability, desain interaksi dan personal digital assistant juga dilakukan pada tahap ini. Selain itu, studi literatur terhadap penelitian-penelitian sebelumnya yang relevan dengan penelitian ini dengan menggunakan metode 3C (compare, contrast, criticize) dan 2S (summarize dan synthesis). Luaran dari tahap ini adalah kerangka teoretis.
3. Menentukan instrumen penelitian. Instrumen penelitian yang disusun pada tahap ini berupa analisis tugas dan kuesioner usability yang terdiri dari kuesioner UEQ dan CUQ. Instrumen penelitian disusun berdasarkan kerangka teoretis yang didapatkan dari tahap sebelumnya. Luaran dari tahap ini adalah tahapan dan instrument penelitian yang akan digunakan untuk pengumpulan data. Instrumen penelitian berupa analisis tugas yang akan digunakan pada tahap usability testing desain rekomendasi perbaikan dan kuesioner UEQ dan CUQ yang akan digunakan pada tahap identifikasi isu-isu pengguna dan evaluasi desain rekomendasi perbaikan.
4. Evaluasi as-is digital assistant. Pada tahap ini dilakukan evaluasi usability dari digital assistant yang telah berjalan pada sistem PT Sequis Life. Instrumen penelitian yang digunakan pada tahapan ini adalah kuesioner UEQ dan CUQ yang akan disebarkan secara daring. Hasil dari tahapan ini berupa daftar isu pengguna yang telah dikodifikasi.

Tabel 3.2 merupakan kodifikasi kelompok isu yang didapatkan dari hasil kuesioner UEQ dan CUQ.

Tabel 3.2 Kodifikasi Kelompok Isu As-is Digital Assistant dari Kuesioner

| Kode Isu   | Keterangan                                       |
|------------|--------------------------------------------------|
| KOx        | Isu usability yang diidentifikasi dari kuesioner |

Keterangan: x = nomor kode isu

5. Usability testing. Untuk mempertajam hasil evaluasi as-is digital assistant, dilanjutkan dengan usability testing. Partisipan yang telah mengisi kuesioner pada tahap sebelumnya dipilih untuk ikut dalam tahap usability testing. Partisipan akan menjalan skenario tugas yang telah disusun dan peneliti akan mencatat isu apa saja yang dialami partisipan saat menjalankan skenario tugas. Setelah menyelesaikan usability testing, peneliti juga akan melakukan wawancara dengan menanyakan beberapa open-ended questions kepada partisipan. Hasil dari usability testing dan wawancara akan disusun dalam daftar kelompok isu yang dapat dilihat pada Tabel 3.2.
6. Identifikasi kebutuhan pengguna. Pada tahap ini, dilakukan identifikasi kebutuhan pengguna berdasarkan daftar kodifikasi kelompok isu yang didapatkan dari tahap sebelumnya. Kelompok isu yang telah didapatkan akan dipetakan dengan prinsipprinsip desain conversation UX. Tabel 3.3 merupakan kodifikasi pemetaan isu dengan kombinasi prinsip heuristic evaluation of conversational design.

Tabel 3.3 Kodifikasi Kelompok Isu As-is Digital Assistant dari Usability Testing

| Kode Isu   | Keterangan                                               |
|------------|----------------------------------------------------------|
| KUx        | Isu usability yang diidentifikasi dari usability testing |

Keterangan: x = nomor kode isu

Tabel 3.4 Kodifikasi Pemetaan Isu dengan Prinsip Heuristic Evaluation of Conversational Design

| Kode Permasalahan   | Keterangan                                                                          |
|---------------------|-------------------------------------------------------------------------------------|
| Px                  | Pemetaan isu usability dengan prinsip heuristic evaluation of conversational design |

Keterangan: x = nomor kode permasalahan

7. Merancang desain perbaikan. Setelah mengetahui isu usability dan pemetaan terhadap desain conversational UX, kemudian dilakukan analisis perbaikan yang dapat diakomodasi. Analisis perbaikan dilakukan berdasarkan Shneiderman's eight golden rules of interface design. Hasil dari tahapan ini berupa daftar rekomendasi desain perbaikan digital assistant yang telah dipetakan terhadap Shneiderman's eight golden rules of interface design.
8. Perancangan purwarupa. Pada tahap ini dilakukan perancangan purwarupa berdasarkan hasil pemetaan rekomendasi desain perbaikan dengan Shneiderman's eight golden rules. Purwarupa yang dibuat adalah high fidelity prototype yang berupa clickable mockup menggunakan aplikasi Figma. Purwarupa yang disusun sesuai kebutuhan pengguna dan Shneiderman's eight golden rules sehingga perlu dievaluasi Kembali tingkat usability pada tahap selanjutnya.
9. Evaluasi purwarupa perbaikan. Hasil high fidelity prototype kemudian dievaluasi kembali oleh pengguna. Instrumen analisis tugas dijalankan oleh pengguna dan didukung oleh kuesioner UEQ dan CUQ yang digunakan untuk mengevaluasi prototipe yang telah dirancang. Luaran dari tahap ini merupakan hasil evaluasi desain berupa saran perbaikan terhadap rancangan desain sesuai hasil dari skenario tugas dan kuesioner.
10. Penyusunan kesimpulan dan saran. Tahap terakhir dari penelitian ini merupakan penyusunan kesimpulan dan saran sesuai hasil evaluasi desain pada tahap sebelumnya.

Tabel 3.5 Kodifikasi Pemetaan Perbaikan dengan Shneiderman's Eight Golden Rules

| Kode Perbaikan   | Keterangan                                                                     |
|------------------|--------------------------------------------------------------------------------|
| Sx               | Pemetaan rekomendasi desain perbaikan dengan Shneiderman's Eight Golden Rules. |

Keterangan: x = nomor kode perbaikan

Gambar 3.1 Tahapan Penelitian

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000016_7b70d61d7b6e413a7c4635ab2ea0386c3d613701956a97db5b3ac612198b1966.png)

### 3.3 Instrumen Penelitian

Instrumen yang digunakan dalam penelitian ini terdiri dari survei daring dan skenario tugas. Survei daring berisi pertanyaan mengenai pertanyaan demografi partisipan dikombinasi dengan kuesioner UEQ dan kuesioner CUQ. Daftar pertanyaan demografi dalam dilihat pada Tabel 3.5. Survei daring yang diberikan bertujuan untuk mengevaluasi digital assistant yang telah berjalan saat ini. Hasil kuesioner ini akan dibandingkan dengan hasil kuesioner pada purwarupa yang telah diperbaiki.

Tabel 3.6 Daftar Pertanyaan Demografi

| Pertanyaan                                                                                                                                    | Panduan Jawaban                                                                                                                 |
|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Usia                                                                                                                                          | • 17 - 25 tahun • > 25 - 30 tahun • > 30 - 35 tahun • > 35 tahun                                                                |
| Jenis Kelamin                                                                                                                                 | • Laki-laki • Perempuan                                                                                                         |
| Profesi                                                                                                                                       | • Karyawan Swasta • Pegawai Negri • Pelajar/Mahasiswa • Wiraswasta • Pensiunan • Ibu Rumah Tangga • Lainnya, sebutkan …         |
| Memiliki asuransi swasta (di luar asuransi wajib seperti BPJS)                                                                                | • Ya • Tidak                                                                                                                    |
| Pernah membeli asuransi secara online                                                                                                         | • Ya • Tidak                                                                                                                    |
| Jenis asuransi yang dimiliki                                                                                                                  | • Asuransi kesehatan • Asuransi jiwa • Asuransi kendaraan • Asuransi rumah/properti • Asuransi pendidikan • Lainnya, sebutkan … |
| Setelah mengisi kuesioner ini akan dilakukan wawancara untuk mendalami jawaban Anda. Apakah Anda bersedia untuk mengikuti wawancara tersebut? | • Ya • Tidak                                                                                                                    |

#### 3.3.1 User Experience Questionnaire (UEQ)

Kuesioner UEQ akan digunakan pada dua tahap dalam penelitian ini. Tahap pertama yaitu evaluasi digital assistant yang berjalan saat ini. Kemudian kuesioner ini akan digunakan untuk mengevaluasi desain perbaikan digital assistant. Tabel 3.6 merupakan kuesioner UEQ yang digunakan pada penelitian ini.

Tabel 3.7 Instrumen Kuesioner User Experience Questionnaire

|   No | Indikator            | 1 2 3 4 5 6 7   | Indikator                 |
|------|----------------------|-----------------|---------------------------|
|    1 | Menyusahkan          | ○ ○ ○ ○ ○ ○ ○   | Menyenangkan              |
|    2 | Tak dapat dipahami   | ○ ○ ○ ○ ○ ○ ○   | Dapat dipahami            |
|    3 | Kreatif              | ○ ○ ○ ○ ○ ○ ○   | Monoton                   |
|    4 | Mudah dipelajari     | ○ ○ ○ ○ ○ ○ ○   | Sulit dipelajari          |
|    5 | Bermanfaat           | ○ ○ ○ ○ ○ ○ ○   | Kurang bermanfaat         |
|    6 | Membosankan          | ○ ○ ○ ○ ○ ○ ○   | Mengasyikkan              |
|    7 | Tidak menarik        | ○ ○ ○ ○ ○ ○ ○   | Menarik                   |
|    8 | Tak dapat diprediksi | ○ ○ ○ ○ ○ ○ ○   | Dapat diprediksi          |
|    9 | Cepat                | ○ ○ ○ ○ ○ ○ ○   | Lambat                    |
|   10 | Berdaya cipta        | ○ ○ ○ ○ ○ ○ ○   | Konvensional              |
|   11 | Menghalangi          | ○ ○ ○ ○ ○ ○ ○   | Mendukung                 |
|   12 | Baik                 | ○ ○ ○ ○ ○ ○ ○   | Buruk                     |
|   13 | Rumit                | ○ ○ ○ ○ ○ ○ ○   | Sederhana                 |
|   14 | Tidak disukai        | ○ ○ ○ ○ ○ ○ ○   | Menggembirakan            |
|   15 | Lazim                | ○ ○ ○ ○ ○ ○ ○   | Terdepan                  |
|   16 | Tidak nyaman         | ○ ○ ○ ○ ○ ○ ○   | Nyaman                    |
|   17 | Aman                 | ○ ○ ○ ○ ○ ○ ○   | Tidak aman                |
|   18 | Memotivasi           | ○ ○ ○ ○ ○ ○ ○   | Tidak memotivasi          |
|   19 | Memenuhi ekspektasi  | ○ ○ ○ ○ ○ ○ ○   | Tidak memenuhi ekspektasi |
|   20 | Tidak efisien        | ○ ○ ○ ○ ○ ○ ○   | Efisien                   |
|   21 | Jelas                | ○ ○ ○ ○ ○ ○ ○   | Membingungkan             |
|   22 | Tidak praktis        | ○ ○ ○ ○ ○ ○ ○   | Praktis                   |
|   23 | Terorganisasi        | ○ ○ ○ ○ ○ ○ ○   | Berantakan                |
|   24 | Atraktif             | ○ ○ ○ ○ ○ ○ ○   | Tidak atraktif            |
|   25 | Ramah Pengguna       | ○ ○ ○ ○ ○ ○ ○   | Tidak ramah pengguna      |
|   26 | Konservatif          | ○ ○ ○ ○ ○ ○ ○   | Inovatif                  |

Sumber: (Santoso et al., 2016)

#### 3.3.2 Chatbot Usability Questionnaire (CUQ)

Selain kuesioner UEQ, penelitian ini juga akan menggunakan kuesioner Chatbot Usability Questionnaire (CUQ) untuk mendapatkan hasil evaluasi yang spesifik pada usability chatbot. Kuesioner CUQ versi asli masih dalam bahasa Inggris sehingga memerlukan proses penerjemahan ke dalam bahasa Indonesia untuk dapat memudahkan partisipan dalam menjawab kuesioner. Proses penerjemahan kuesioner CUQ mengikuti panduan dari crosscultural adaptation. Tahapan penerjemahan yang dilakukan adalah sebagai berikut:

1. Proses yang pertama dilakukan adalah penerjemahan awal. Kuesioner CUQ diterjemahkan oleh penerjemah profesional yang bersertifikat. Hasil terjemahan dari penerjemah ini dapat dilihat pada Lampiran 4.
2. Hasil penerjemahan awal kemudian didiskusikan dengan peneliti. Pada tahap ini, penerjemah memastikan istilah, makna dari chatbot dan kapabilitas chatbot. Beberapa isu kemudian diselesaikan bersama dengan penerjemah.
3. Selanjutnya proses back translation oleh pembicara dwibahasa dari bahasa Indonesia dan bahasa Inggris. Kriteria penerjemah yang dipilih yaitu native speaker bahasa Indonesia dan bahasa Inggris. Hasil dari tahapan ini dapat dilihat pada Lampiran 5.
4. Kuesioner CUQ versi asli, hasil penerjemahan awal dan hasil back translation kemudian dibandingkan dan dinilai oleh para ahli. Hasil penilaian menunjukkan hasil back translation sudah sesuai. Perbedaan yang ditemukan adalah kuesioner CUQ versi asli menggunakan kalimat dalam bentuk masa lampau sedangkan hasil back translation menggunakan kalimat dalam bentuk masa kini.
5. Uji coba kuesioner CUQ. Face validity dilakukan dalam tahap uji coba kuesioner CUQ yang telah diterjemahkan dan disetujui oleh para ahli. Kegiatan face validity dilakukan dengan wawancara kepada 10 orang calon partisipan penelitian ini. Setiap partisipan ditanyakan tingkat pemahaman dari kuesioner CUQ. Tingkat pemahaman dinilai dari sangat tidak mengerti hingga sangat mengerti. Untuk setiap butir pertanyaan yang tidak dimengerti, partisipan diminta memberikan masukan perbaikan kalimat yang dapat membantu memahami kuesioner tersebut. Hasil face validity kuesioner CUQ dapat dilihat pada Lampiran 6.
6. Uji reliabilitas dari kuesioner CUQ dengan melibatkan 100 responden. Hasil dari uji reliabilitas kuesioner CUQ menghasilkan nilai Cronbach's Alpha 0,743 untuk 16 pertanyaan. Rincian nilai untuk setiap pertanyaan dapat dilihat pada (George &amp; Mallery, 2003). Nilai Cronbach's Alpha yang dihasilkan oleh kuesioner CUQ dapat disimpulkan reliable dan layak digunakan pada penelitian.
7. Tabel 3.8. Sebuah kuesioner umumnya dinilai reliable jika menghasilkan nilai Cronbach's Alpha ≥ 0,7 (George &amp; Mallery, 2003). Nilai Cronbach's Alpha yang dihasilkan oleh kuesioner CUQ dapat disimpulkan reliable dan layak digunakan pada penelitian.

Tabel 3.8 Hasil Uji Reliabilitas Kuesioner CUQ

|   Pertanyaan | Skala Mean jika Pertanyaan dihapus   |   Skala Variance jika Pertanyaan dihapus |   Corrected Item-Total Correlation |   Cronbach's Alpha jika Pertanyaan dihapus |
|--------------|--------------------------------------|------------------------------------------|------------------------------------|--------------------------------------------|
|            1 | 52,52                                |                                   31,282 |                              0,647 |                                      0,707 |
|            2 | 52,63                                |                                   37,973 |                             -0,055 |                                      0,767 |
|            3 | 52,37                                |                                   31,407 |                              0,557 |                                      0,714 |
|            4 | 53,18                                |                                   37,583 |                             -0,021 |                                      0,767 |
|            5 | 52,66                                |                                   30,186 |                              0,639 |                                      0,703 |
|            6 | 52,71                                |                                   37,117 |                              0,022 |                                      0,764 |
|            7 | 52,31                                |                                   31,267 |                              0,687 |                                      0,705 |
|            8 | 52,83                                |                                   36,728 |                              0,066 |                                      0,760 |
|            9 | 52,83                                |                                   31,153 |                              0,664 |                                      0,698 |
|           10 | 53,34                                |                                   36,833 |                              0,057 |                                      0,760 |
|           11 | 52,68                                |                                   30,018 |                              0,734 |                                      0,695 |
|           12 | 52,92                                |                                   37,266 |                              0,025 |                                      0,761 |
|           13 | 53,02                                |                                   30,505 |                              0,602 |                                      0,707 |
|           14 | 53,10                                |                                   37,303 |                              0,023 |                                      0,761 |
|           15 | 52,35                                |                                   31,563 |                              0,628 |                                      0,709 |
|           16 | 53,05                                |                                   35,583 |                              0,159 |                                      0,753 |

Hasil akhir translasi kuesioner CUQ dalam bahasa Indonesia dapat dilihat pada Tabel 3.9. Pilihan jawaban untuk kuesioner CUQ menggunakan 5 skala Likert dari Sangat Setuju hingga Sangat Tidak Setuju.

Tabel 3.9 Instrumen Kuesioner Chatbot Usability Questionnaire

|   No | Pertanyaan                                              | Sangat Setuju   | Setuju   | Netral   | Tidak Setuju   | Sangat Tidak Setuju   |
|------|---------------------------------------------------------|-----------------|----------|----------|----------------|-----------------------|
|   1. | Karakter chatbot realistis dan menarik ketika digunakan |                 |          |          |                |                       |
|   2. | Chatbot terkesan terlalu robotik                        |                 |          |          |                |                       |

|   No | Pertanyaan                                                        | Sangat Setuju   | Setuju   | Netral   | Tidak Setuju   | Sangat Tidak Setuju   |
|------|-------------------------------------------------------------------|-----------------|----------|----------|----------------|-----------------------|
|   3. | Chatbot memberi sambutan pada awal komunikasi                     |                 |          |          |                |                       |
|   4. | Chatbot terkesan tidak bersahabat                                 |                 |          |          |                |                       |
|   5. | Chatbot mampu menjelaskan ruang lingkup dan tujuannya dengan baik |                 |          |          |                |                       |
|   6. | Chatbot tidak menunjukkan tujuan penggunaannya                    |                 |          |          |                |                       |
|   7. | Chatbot mudah untuk dioperasikan                                  |                 |          |          |                |                       |
|   8. | Orang mudah bingung ketika menggunakan chatbot                    |                 |          |          |                |                       |
|   9. | Chatbot memahami saya dengan baik                                 |                 |          |          |                |                       |
|  10. | Chatbot tidak mampu membaca sebagian besar input saya             |                 |          |          |                |                       |
|  11. | Tanggapan Chatbot bermanfaat, tepat dan informatif                |                 |          |          |                |                       |
|  12. | Tanggapan Chatbot tidak relevan                                   |                 |          |          |                |                       |
|   13 | Chatbot dapat menangani semua jenis keluhan pengguna dengan baik  |                 |          |          |                |                       |
|  14. | Chatbot tidak dapat menangani kesalahan apa pun dari pengguna     |                 |          |          |                |                       |
|  15. | Chatbot sangat mudah digunakan                                    |                 |          |          |                |                       |
|  16. | Chatbot sangat kompleks digunakan                                 |                 |          |          |                |                       |

#### 3.3.3 Open-ended Question

Pada tahap usability testing juga dilakukan wawancara kontekstual dengan partisipan. Setelah partisipan selesai menjalankan skenario tugas, wawancara singkat dilakukan dengan tiga pertanyaan utama yang dapat dilihat pada Tabel 3.7. Tujuan dari wawancara ini adalah untuk mendapatkan masukan dan pandangan pengguna yang lebih dalam mengenai user experience, user interface dan fungsional dari digital personal assistant.

(Sumber: Holmes et al., 2019)

Tabel 3.10 Daftar Open-ended Question

| Kategori                                      | Pertanyaan                                                                  |
|-----------------------------------------------|-----------------------------------------------------------------------------|
| Komentar umum                                 | Bagaimana komentar Anda secara umum terkait chatbot SOVIA?                  |
| User experience of digital personal assistant | Apa saja kesulitan yang Anda alami saat menggunakan fitur chatbot tersebut? |
| User interface of digital personal assistant  | Bagaimana pendapat Anda terkait tampilan fitur chatbot tersebut?            |

#### 3.3.4 Skenario Tugas

Instrumen skenario tugas disusun sebagai panduan bagi partisipan untuk mencapai tujuan tertentu dalam usability testing. Instrumen ini digunakan pada saat evaluasi awal dari chatbot yang telah berjalan saat ini. Tujuan dari analisis tugas ini untuk mengetahui kebutuhan pengguna dari fitur chatbot untuk produk asuransi. Skenario tugas yang digunakan pada penelitian ini terbagi menjadi dua skenario utama yaitu untuk pengguna baru dan pengguna lama. Tabel 3.6 adalah daftar tugas dari chatbot SOVIA untuk setiap modul. Rincian skenario tugas dapat dilihat pada Lampiran 7.

Tabel 3.11 Daftar Tugas Chatbot SOVIA

| No                     | Modul                              | Tugas                                                   |
|------------------------|------------------------------------|---------------------------------------------------------|
| Skenario Pengguna Baru | Skenario Pengguna Baru             | Skenario Pengguna Baru                                  |
| 1.                     | Modul pengisian informasi awal     | Melakukan pengisian informasi pribadi                   |
| 1.                     | Modul pengisian informasi awal     | Melakukan pengisian informasi kebutuhan produk asuransi |
| 2.                     | Modul pemilihan produk asuransi    | Mengecek manfaat dan pertanggungan produk asuransi      |
| 2.                     | Modul pemilihan produk asuransi    | Memilih salah satu produk asuransi                      |
| 3.                     | Modul pengisian informasi tambahan | Mengisi informasi tambahan terkait tertanggung          |
| 3.                     | Modul pengisian informasi tambahan | Mengisi informasi ahli waris                            |
| Skenario Pengguna Lama | Skenario Pengguna Lama             | Skenario Pengguna Lama                                  |
| 4.                     | Modul pengisian informasi awal     | Login ke dalam sistem Sequis Online                     |

|   No | Modul                           | Tugas                                              |
|------|---------------------------------|----------------------------------------------------|
|      |                                 | Mengisi informasi pribadi keluarga Anda            |
|   5. | Modul pemilihan produk asuransi | Mengecek manfaat dan pertanggungan produk asuransi |
|   5. | Modul pemilihan produk asuransi | Memilih salah satu produk asuransi                 |
|   6. | Modul verifikasi dan pembayaran | Mengisi informasi ahli waris                       |
|   6. | Modul verifikasi dan pembayaran | Melakukan verifikasi data                          |
|   6. | Modul verifikasi dan pembayaran | Memilih metode pembayaran                          |

Daftar skenario tugas digunakan pada tahap usability testing dari chatbot SOVIA kondisi saat ini serta pada tahap evaluasi setelah chatbot SOVIA mengadopsi rekomendasi perbaikan. Setiap responden diminta menjalankan seluruh skenario pada Lampiran 7 kemudian dicatat masalah yang dihadapi responden saat menjalankan skenario tersebut.

### 3.4 Metode Pengumpulan Data

Proses pengumpulan data primer dilakukan pada tiga tahap dalam penelitian ini. Tahap pertama adalah evaluasi as-is digital assistant pada website Super You. Pengumpulan data dilakukan secara kuantitatif dengan menggunakan survei daring yang berisi pertanyaan demografis dan instrumen kuesioner UEQ dan CUQ. Penyebaran survei daring akan mengikuti rencana rekrutmen kategori responden yang dapat dilihat pada Tabel 3.12.

Tabel 3.12 Rencana Rekrutment Kategori Responden Kuesioner dan Usability Testing

|   No. | Kategori                     | Persentase   | Alasan Pemilihan                                                                                                                                                                                                                                                                                      |
|-------|------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    1. | Pengunjung website Super You | 33%          | Pengunjung yang pernah mengakses website Super You dan belum pernah membeli asuransi di Super You. Kategori pengguna ini memiliki ketertarikan terhadap website dan produk asuransi. Kategori pengguna ini dapat memberikan masukan terhadap tantangan yang dihadapi dalam proses pembelian asuransi. |
|    2. | Nasabah asuransi Sequis Life | 33%          | Nasabah telah memiliki produk asuransi baik yang dibeli melalui website, agen, atau telemarketing. Kategori pengguna ini memahami produk asuransi dan akan                                                                                                                                            |

|   No. | Kategori                       | Persentase   | Alasan Pemilihan                                                                                                                                    |
|-------|--------------------------------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
|       |                                |              | memiliki pengalaman dalam proses pembelian asuransi dan proses setelah pembelian asuransi                                                           |
|    3. | Target pengguna baru Super You | 34%          | Target pengguna dari website Super You adalah kaum milenial yang menjadi peluang bagi Super You untuk meraih target pengguna baru (SuperYou, n.d.). |

Tahap kedua adalah usability testing dan wawancara. Partisipan dari tahap ini merupakan partisipan kuesioner yang bersedia untuk ikut dalam proses usability testing. Partisipan usability testing dipilih sesuai dengan rencana rekrutmen responden pada Tabel 3.12. Pengumpulan data dilakukan secara kualitatif dengan melakukan observasi partisipan yang menjalankan instrumen skenario tugas yang telah disusun. Pada tahap ini, usability testing dilakukan secara daring menggunakan conference call tools yang dapat merekam video interaksi dengan partisipan. Setelah partisipan selesai menjalankan skenario tugas, peneliti melakukan wawancara singkat dengan menggunakan tiga open-ended question. Data yang dikumpulkan dari tahap ini berupa waktu penyelesaian tugas, isu-isu yang dihadapi dalam penyelesaian tugas, serta jawaban dari open-ended questions.

Tahap ketiga dalam penelitian ini yang membutuhkan pengumpulan data primer adalah evaluasi purwarupa perbaikan. Setelah melakukan perbaikan dari purwarupa digital personal assistant Sovia yang sesuai dari hasil evaluasi dilakukan evaluasi dari desain perbaikan tersebut. Evaluasi perbaikan dilakukan kepada seluruh partisipan usability testing dan wawancara. Tujuan dari tahapan ini adalah untuk mendapatkan data perbandingan usability dari digital personal assistant sebelum dan sesudah perbaikan. Pengumpulan data pada tahap ini dilakukan secara kuantitatif dengan menggunakan instrumen kuesioner UEQ dan CUQ sehingga dapat dibandingkan nilai UEQ dan CUQ sebelum dan sesudah perbaikan.

### 3.5 Metode Pengolahan Data

Proses pengolahan data dalam penelitian ini dibagi menjadi dua bagian yaitu pengolahan data kualitatif dan kuantitatif. Pengumpulan data yang dilakukan secara kualitatif melalui usability testing dan wawancara juga memerlukan metode pengolahan data secara kualitatif. Terdapat tiga aktivitas yang dilakukan dalam pengolahan data kualitatif yaitu reduksi data, penyajian data dan penarikan kesimpulan (Sekaran &amp; Bougie, 2016).

Hal yang pertama dilakukan adalah reduksi data yaitu proses pemilihan, pengkodean dan pengkategorian data. Coding merupakan kegiatan pengidentifikasian dan pendefinisian kategori dari data kualitatif (Sharp et al., 2019). Proses coding perlu dilakukan secara berulang untuk meningkatkan pemahaman tentang data, mengenali pola dalam data dan menemukan hubungan antara data (Sekaran &amp; Bougie, 2016). Kegiatan coding dilakukan pada dokumen transkrip wawancara dengan pengguna dan video rekaman usability testing. Alat yang digunakan untuk melakukan pengkodean adalah Nvivo 12.

Tahap kedua dalam pengolahan data kualitatif yaitu proses penyajian data. Terdapat beberapa cara dalam menyajikan data yaitu dalam kutipan, metrik, grafik atau pola yang dapat membantu peneliti untuk memahami data (Sekaran &amp; Bougie, 2016). Kode-kode yang telah didapatkan berdasarkan data usability testing dan wawancara, kemudian metrik dari kode tersebut perlu disusun untuk menemukan pola isu usability yang disampaikan dari pengguna.

Tahap terakhir dalam pengolahan data adalah penarikan kesimpulan. Data yang telah disajikan pada tahap sebelumnya kemudian dianalisis dan ditarik kesimpulan mengenai apa saja isu dan kebutuhan yang disampaikan pengguna dari fitur digital personal assistant.

Selain pengolahan data secara kualitatif, pengolahan data secara kuantitatif juga dilakukan untuk mengevaluasi dari desain prototipe yang telah dibuat. Evaluasi kegunaan dilakukan menggunakan kuesioner UEQ dan CUQ. Data yang telah dikumpulkan dari UEQ dan CUQ akan diolah menggunakan aplikasi Microsoft Excel. Kuesioner UEQ untuk mengukur skor skala untuk masing-masing parameter dari kuesioner UEQ. Rentang skala dari -3 (sangat buruk) hingga +3 (sangat baik) (Schrepp et al., 2020). Sementara itu, kuesioner CUQ akan menilai skor rata-rata dari seluruh partisipan, skor tertinggi dan terendah, dan rata-rata skor untuk masing-masing item pertanyaan (Holmes &amp; Bond, 2020). Skor dari UEQ dan CUQ dapat dibandingkan dari sebelum dan sesudah perbaikan purwarupa digital personal assistant sehingga terlihat perubahan nilai untuk masing-masing skor.

### 3.6 Jadwal Penelitian

Penelitian ini dirancang agar dapat diselesaikan dalam durasi empat bulan atau 16 minggu. Penelitian dimulai pada bulan Maret 2021 hingga Juni 2021. Rincian durasi untuk setiap tahapan penelitian dapat dilihat pada Gambar 3.2.

Gambar 3.2 Jadwal Penelitian

| Tahapan Penelitian                  | Maret   | April   | Mei   | Mei - 1 2 3 4 5&#124; 6 7 8 9 1011 12 13 14 15 16   | Juni   |
|-------------------------------------|---------|---------|-------|-----------------------------------------------------|--------|
| 1. Identifikasi Masalah             |         |         |       |                                                     |        |
| 2. Tinjauan Pustaka                 |         |         |       |                                                     |        |
| 3. Menentukan instrumen penelitian  |         |         |       |                                                     |        |
| 4. Evaluasi as-is digital assistant |         |         |       |                                                     |        |
| 5. Usability test dan wawancara     |         |         |       |                                                     |        |
| 5. Identifikasi isu pengguna        |         |         |       |                                                     |        |
| 6. Merancang desain perbaikan       |         |         |       |                                                     |        |
| 7. Perancangan purwarupa            |         |         |       |                                                     |        |
| 8. Evaluasi purwarupa perbaikan     |         |         |       |                                                     |        |
| 9. Penyusunan kesimpulan dan saran  |         |         |       |                                                     |        |

Penelitian ini dimulai dengan mengidentifikasi masalah selama dua minggu untuk mengumpulkan data permasalahan dan menganalisis akar masalah. Tahap selanjutnya dilakukan tinjauan pustaka dan penentuan instrumen penelitian dengan masing-masing berdurasi dua minggu. Minggu keenam mulai dilakukan pengumpulan data evaluasi pengguna terhadap digital assistant yang berjalan saat ini dengan melakukan penyebaran kuesioner kepada partisipan. Hasil evaluasi kemudian diidentifikasi isu-isu yang akan diperbaiki hingga minggu kedelapan. Daftar isu dari pengguna kemudian diidentifikasi komponen-komponen perbaikan yang akan dilakukan hingga minggu kesepuluh. Peneliti kemudian melakukan pembuatan purwarupa sesuai komponen perbaikan yang telah diidentifikasikan. Kemudian pada minggu tiga belas dilakukan evaluasi kegunaan dari desain yang telah diperbaiki. Lalu pada minggu terakhir akan dilakukan penyusunan kesimpulan dan saran.

## BAB IV PROFIL PERUSAHAAN

Bab ini membahas profil perusahaan PT Asuransi Jiwa Sequis Life yang terdiri dari sejarah singkat perusahaan, visi dan misi perusahaan serta penjelasan dari chatbot Sequis Online Virtual Assistant (SOVIA).

### 4.1 PT Asuransi Jiwa Sequis Life

PT Asuransi Jiwa Sequis Life (Sequis Life) merupakan sebuah perusahaan asuransi yang didirikan dengan nama PT Universal Life Indonesia (ULINDO) pada tahun 1984 (Sequis, n.d.). Pada tahun 1992 ULINDO berada di bawah naungan grup bisnis Gunung Sewu yang kemudian membentuk joint venture dengan perusahaan New York Life (NYL) International dengan nama Sewu New York Life (NYL). Saham NYL kemudian diakuisisi secara penuh pada tahun 2003 dan mengubah nama perusahaan menjadi PT Asuransi Jiwa Sequis Life. Perusahaan ini fokus menawarkan berbagai produk asuransi jiwa dan kesehatan kepada nasabah individu dan kumpulan dengan memanfaatkan konsep. Pada akhir 2018, Sequis Life telah memperoleh total aset hingga Rp 18,4 triliun serta memberikan pelayanan kepada 410,000 jumlah polis dengan dukungan dari tenaga pemasar profesional sebagai 14,500 orang.

Visi dari Sequis Life adalah menjadi pemimpin pasar di industri asuransi jiwa dan kesehatan di Indonesia. Untuk mencapai visi tersebut, misi dari Sequis Life yaitu:

1. Bagi para nasabah, Sequis menyediakan produk-produk berkualitas terbaik serta pelayanan inovatif dan penuh perhatian.
2. Bagi para rekan bisnis dan karyawan, Sequis menghadirkan kesempatan karir yang terus berkembang, pengembangan profesional yang berkelanjutan dan lingkungan dengan praktek manajemen internasional yang terbaik dan terkini.
3. Bagi para pemegang saham, Sequis menawarkan hasil investasi yang menarik dan peningkatan nilai kepemilikan saham.
4. Bagi masyarakat Indonesia, Sequis berkomitmen untuk menerapkan standar integritas tertinggi dalam industri asuransi jiwa, memberikan kontribusi bagi pembangunan bangsa dan menyediakan proteksi terbaik untuk masa depan yang lebih baik.

Sequis Life juga memiliki nilai bisnis yang ditetapkan dan diaplikasikan dalam menjalankan bisnis yaitu:

1. Security/financial strength and stability. Nilai ini diaplikasikan oleh Sequis Life dengan cara selalu berusaha memberikan keamanan dan kestabilan finansial kepada seluruh pemangku kepentingan - pemegang saham, pemegang polis, karyawan dan aparat pemasaran.
2. Empowerment/ sense of ownership and accountability. Sequis Life berkomitement untuk mengembangkan karyawan serta aparat pemasaran untuk menjadi pemimpin dibidangnya dengan menciptakan rasa memiliki dan tanggungjawab
3. Quest for knowledge/continous learning and improvement. Sequis Life selalu berpikiran terbuka mengikuti kemajuan industri dan tren saat ini
4. Unity/together to achieve more. Sequis Life bekerja sama dan saling mendukung satu sama lain dengan berbagai ide dan pengetahuan untuk mencapai tujuan bersama
5. Integrity/honest, open, truthworthiness. Sequis Life menjunjung tinggi nilai-nilai kejujuran, keterbukaan, dan kredibilitas dalam menjalin hubungan dengan orang lain maupun diri sendiri
6. Service excellence/beyond customer expectation. Sequis Life dalam berbagai hal selalu berkomitmen untuk memberikan yang terbaik melebihin apa yang diharapkan oleh pelanggan internal dan eksternal

Sequis Life saat ini menawarkan tujuh jenis produk asuransi dan 32 produk asuransi (Sequis, n.d.). Daftar produk asuransi yang ditawarkan oleh Sequis Life dapat dilihat Tabel 4.1. Produk utama yang ditawarkan oleh Sequis Life adalah asuransi jiwa, asuransi kesehatan dan produk investasi.

Tabel 4.1 Daftar Produk yang ditawarkan Sequis Life

| Jenis         | Produk                                       | Jenis                    | Produk                                                   |
|---------------|----------------------------------------------|--------------------------|----------------------------------------------------------|
| Asuransi Jiwa | Asuransi Life Plan 100 Asuransi Mikro Sequis | Dana Pensiun Asuransi    | Asuransi Retirement Life Plan Asuransi Medicare Cashless |
| Asuransi Jiwa | Sejahtera MiProtection                       | Kesehatan dan Rawat Inap | Sequis Q Health Gold Plus Rider                          |

| Jenis      | Produk                           | Jenis                     | Produk                                            |
|------------|----------------------------------|---------------------------|---------------------------------------------------|
|            | Protection Plus                  |                           | Sequis Q Health Platinum Plus Rider               |
|            | Q Life 100                       |                           | Sequis Q Infinite Medcare Rider                   |
|            | Q Smart Life                     |                           | Sequis Q Infinite MedCare Rider dengan X Booster  |
|            | Sequis Super Protector Insurance |                           | Sequis Health Protection                          |
|            | Super Life Protection            | Proteksi Penyakit Kritis  | Sequis Payor Benefit Dread Disease Rider          |
|            | Super Safe Protection            | Proteksi Penyakit Kritis  | Sequis Q Early Payout Critical Illness Plus Rider |
|            | Sequis Study Plan Insurance      | Proteksi Penyakit Kritis  | Super-Strong-Protection                           |
|            | Sequis Health Protection         | Proteksi Penyakit Kritis  | Telepro Tanggap Prima                             |
| Asuransi   | Eduplus                          | Proteksi Kesehatan Wanita | Sequis Lady Protection Rider                      |
| Asuransi   | Sequis Eduplan Insurance         | Proteksi Kesehatan Wanita | Sequislinq Investor Plus                          |
| Pendidikan | Sequis Global EduPlan            | Perlindungan              | Sequislinq New Investor                           |
| Asuransi   | Insurance                        | dengan                    | Sequislinq Protector Plus                         |
| Asuransi   | Sequis Study Plan                | Investasi                 | Sequislinq Smart Investor                         |
| Asuransi   | Insurance                        | Proteksi Kesehatan Wanita | Sequislinq Value Protector                        |

Sequis Life berusaha untuk terus memudahkan akses dari produk asuransi kepada masyarakat Indonesia dengan meluncurkan sebuah inovasi yang bernama SuperYou. Pada awal berdiri SuperYou diberi nama dengan Sequis Online yang kemudian diluncurkan kembali pada November 2019. SuperYou menawarkan produk asuransi online yang fokus bagi kaum milenial (SuperYou, n.d.). Super You memiliki visi untuk menjadi pemimpin sebagai perusahaan digital yang menawarkan asuransi jiwa dan kesehatan di Indonesia. SuperYou berkomitment menawarkan produk asuransi terpercaya serta memberikan layanan yang inovatif dan perhatian. Super You menyediakan enam jenis asuransi online dengan premi terjangkau, yaitu asuransi jiwa online bernama Super Life, asuransi penyakit kritis bernama Super Strong, asuransi kesehatan santunan inap bernama My Hospital, asuransi kecelakaan pribadi bernama Super Safe dengan asuransi tambahan untuk Super Safe, yaitu asuransi masa liburan bernama Super Holiday dan juga asuransi kecelakaan motor bernama Super Motor.

### 4.2 Chatbot Sequis Online Virtual Assistant (SOVIA)

Sequis Online Virtual Assistant (SOVIA) merupakan chatbot yang dikembangkan oleh SuperYou untuk membantu konsumen dalam proses pembelian asuransi pada website SuperYou. Chatbot SOVIA bertujuan untuk menjadi digital personal assistant bagi pengguna yang dapat mendampingi dan membantu pengguna seperti layaknya agen asuransi. Chatbot SOVIA dapat diakses melalui website SuperYou baik melalui desktop maupun aplikasi mobile. Chatbot SOVIA terdiri dari empat modul utama yang terdiri modul pengisian informasi awal, pemilihan produk asuransi, pengisian informasi tambahan, modul verifikasi dan pembayaran. Penjelasan untuk masing-masing modul adalah sebagai berikut:

#### 1. Modul Pengisian Informasi Awal

Modul ini dapat dijalankan dengan dua skenario berbeda yaitu skenario pelanggan baru dan skenario pelanggan lama. Modul ini terdiri dari beberapa tugas, untuk skenario pengguna baru yang dimulai dari pengisian nama, jenis kelamin, email, tanggal lahir, dan status pernikahan. Skenario pelanggan lama dimulai dengan proses login menggunakan email dan password yang telah didaftarkan sebelumnya. Tugas selanjutnya yang perlu dilakukan adalah pengisian informasi kebutuhan produk asuransi dengan memasukkan data tujuan perlindungan, total pengeluaran sebulan, aktivitas pada waktu senggang dan pilihan transportasi. Setelah proses pengisian informasi awal berhasil, chatbot SOVIA akan langsung bertanya terkait modul kedua yaitu pemilihan produk asuransi. Gambar 4.1 merupakan contoh tampilan chabot SOVIA untuk modul pengisian informasi awal.

Gambar 4.1 Contoh Screen As-Is Modul Pengisian Informasi Awal

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000017_451da76abc90cf4ebf479431cfbdd65b0b9fc2f40dfd98285ae04c8eb68e1691.png)

#### 2. Modul Pemilihan Produk Asuransi

Modul pemilihan produk asuransi bertujuan untuk memastikan pengguna memahami produk asuransi yang ditawarkan. Tugas pertama yang dijalankan pada tugas ini adalah mengecek manfaat dan pertanggungan dari produk asuransi yang ditawarkan. Pengguna diminta mengunduh dokumen ringkasan produk dan mencentang tambahan proteksi dari produk yang ditawarkan. Tugas kedua dari modul pemilihan produk asuransi adalah memilih produk yang ditawarkan. Contoh tampilan chatbot SOVIA dari modul pemilihan produk asuransi dapat dilihat pada Gambar 4.2.

Gambar 4.2 Contoh Screen As-Is Modul Pemilihan Produk Asuransi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000018_a7e7e37f9751fc81b33065b093c9fef24e7bf8289859f4d6dd491ae9ba22e9ee.png)

#### 3. Modul Pengisian Informasi Tambahan

Tujuan dari modul pengisian informasi tambahan adalah memastikan pengguna dapat memahami seluruh pertanyaan untuk pengisian seluruh informasi tambahan. Tugas yang harus dilakukan pada modul ini adalah mengisi informasi tambahan tertanggung dan mengisi informasi ahli waris. Informasi tambahan tertanggung terdiri dari nomor telepon, nomor identitas, alamat, dan kota lahir. Informasi ahli waris yang harus diisi adalah pilihan ahli waris, nama, tanggal lahir dan nomor identitas dari ahli waris. Setelah modul pengisian informasi tambahan selesai, chatbot SOVIA akan langsung meminta pengguna untuk melakukan verifikasi data sesuai modul keempat yaitu verifikasi dan pembayaran. Contoh tampilan dari chatbot SOVIA untuk modul pengisian informasi awal dapat dilihat Gambar 4.3.

Gambar 4.3 Contoh Screen As-Is Modul Pengisian Informasi Tambahan

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000019_68e21a98b5bf0c409aea96561645725fbe91403b5ae52b2063f2dff2b4301a78.png)

#### 4. Modul Verifikasi dan Pembayaran

Tugas yang dijalankan dari modul verifikasi dan pembayaran adalah melakukan verifikasi dari seluruh data yang telah diisi sebelumnya dan memilih metode pembayaran yang diinginkan. Tugas verifikasi data juga bertujuan untuk memastikan pengguna memahami syarat dan ketentuan dari produk yang akan dibeli. Metode pembayaran dan jumlah yang harus dibayar juga harus dapat dipahami oleh pengguna pada modul ini. Contoh tampilan chatbot SOVIA untuk modul verifikasi dan pembayaran dapat dilihat pada Gambar 4.4.

Gambar 4.4 Contoh Screen As-Is Modul Verifikasi dan Pembayaran

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000020_3965c72f9104f0e2d1c5c30f83d87e3231831dd33fc6af122c9b37d25e7ac76b.png)

## BAB V ANALISIS DAN PEMBAHASAN

Pada bab ini dibahas proses perancangan perbaikan purwarupa dengan mengikuti pendekatan user-centered design. Proses dimulai dengan identifikasi kebutuhan dan masalah pada chatbot berdasarkan hasil usability testing dan kuesioner usability, melakukan perancangan purwarupa berdasarkan rekomendasi perbaikan serta mengevaluasi perancangan purwarupa perbaikan.

### 5.1 Pengumpulan Data

Pengumpulan data awal dilakukan dalam dua tahap yaitu dengan kuesioner usability dan usability testing. Kuesioner usability disebarkan secara daring dari tanggal 5 Mei 2021 sampai dengan 21 Mei 2021. Instrumen penelitian yang digunakan pada kuesioner usability adalah UEQ dan CUQ. Tabel 5.1 berisi komposisi pertanyaan pada kuesioner daring dan rincian kuesioner yang disebarkan dapat dilihat pada Lampiran 7.

Tabel 5.1 Komposisi Pertanyaan Kuesioner Usability

|   No. | Jenis Pertanyaan                | Jumlah Pertanyaan   |
|-------|---------------------------------|---------------------|
|    1. | Pertanyaan umum pengguna        | 9 butir             |
|    2. | User Experience Questionnaire   | 26 butir            |
|    3. | Chatbot Usability Questionnaire | 16 butir            |
|    4. | Open-ended questions            | 3 butir             |

Tahap kedua pengumpulan data yaitu melakukan usability testing dengan menggunakan instrumen skenario tugas yang telah didefinisikan sebelumnya. Usability testing dilakukan secara daring dari tanggal 10 Mei 2021 sampai 24 Mei 2021. Responden pada tahap usability testing adalah responden yang memilih jawaban bersedia untuk ikut dalam usability testing yang telah ditanyakan pada kuesioner usability pada tahap pertama. Selain itu, responden dipilih berdasarkan jawaban dari open-ended questions yang dapat digali lebih dalam dari kuesioner usability. Total responden yang didapatkan dari pengumpulan data yang dilakukan dapat dilihat pada Tabel 5.2.

Tabel 5.2 Total Responden

|   No | Tahapan                       | Jumlah Responden   |
|------|-------------------------------|--------------------|
|   1. | Tahap 1 - Kuesioner usability | 100 orang          |
|   2. | Tahap 2 - Usability testing   | 16 orang           |

### 5.2 Deskripsi Responden

Responden yang terlibat dalam penelitian ini terbagi menjadi responden yang mengisi kuesioner usability dan responden yang terlibat dalam usability testing. Responden usability testing merupakan bagian dari responden kuesioner usability.

#### 5.2.1 Responden Kuesioner Usability

Responden yang terlibat dalam pengisian kuesioner usability berjumlah 100 orang dan merupakan target pengguna dari chatbot SOVIA. Target pengguna dari chatbot SOVIA adalah pengguna pada rentang usia 17 hingga 40 tahun. Realisasi responden kuesioner usability yang berhasil direkrut sesuai kategori yang telah direncanakan dapat dilihat pada Tabel 5.3. Kategori pengunjung website Super You tidak dapat diperoleh karena tidak ada pengunjung yang merespon tim customer service saat dikontak untuk pengisian kuesioner. Oleh karena itu, kategori responden yang berkontribusi pada kuesioner usability terdiri dari kategori nasabah asuransi Sequis Life dan target pengguna Super You.

Tabel 5.3 Realisasi Rekrutmen Responden Kuesioner Usability

|   No | Kategori                     |   Jumlah Responden | Persentase   |
|------|------------------------------|--------------------|--------------|
|   1. | Pengunjung website Super You |                  0 | 0%           |
|   2. | Nasabah asuransi Sequis Life |                 12 | 12%          |
|   3. | Target Pengguna Super You    |                 78 | 88%          |

Selain responden kuesioner usability berdasarkan kategori pengguna, deskripsi responden juga dijelaskan dalam rincian demografi dari seluruh responden. Berdasarkan jenis kelamin, responden kuesioner usability terdiri dari 55 orang perempuan dan 45 orang laki. Gambar 5.1 merupakan persentase jenis kelamin responden kuesioner.

Gambar 5.1 Persentase Jenis Kelamin Responden Kuesioner

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000021_3213d67a082021b7ea0bf4eb0b01a9d85760e62cd01400d789c1e455c183055e.png)

Rentang usia responden yang paling banyak mengisi kuesioner usability adalah 17 - 25 tahun sebanyak 50 orang. Rentang usia &gt; 25 - 30 tahun terdiri dari 39 responden. Rentang usia 17 - 25 tahu dan &gt; 25 - 30 tahun menjadi rentang usia responden yang paling banyak terlibat pada penelitian ini. Hal ini sesuai dengan target usia dari pengguna dari SOVIA yang telah didefinisikan oleh PT Asuransi Jiwa Sequis Life. Keseluruhan persentase rentang usia responden dari kuesioner usability dapat dilihat pada Gambar 5.2.

Gambar 5.2 Persentase Usia Responden Kuesioner

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000022_36039450ef155af9c77383a2052649621569dbc0baf100c4ad53160606a837e9.png)

Jenis pekerjaan terbanyak yang mengisi kuesioner usability adalah karyawan swasta sebanyak 67 orang. Kemudian diikuti jenis pekerjaan mahasiswa, pegawai negeri, ibu rumah tangga dan lainnya. Persentase jenis pekerjaan responden kuesioner usability dapat dilihat pada Gambar 5.3.

Gambar 5.3 Persentase Profesi Responden Kuesioner

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000023_b5137ca3a5e37d7b86ed797ee97d2615089f52a324c151ea4a258091c3ba733b.png)

Informasi tambahan yang dapat membantu memahami latar belakang dari responden kuesioner usability adalah informasi pemahaman responden terkait produk asuransi dan pengalaman pembelian asuransi secara online. Jumlah responden yang memiliki produk asuransi swasta sebanyak 54 orang. Sementara itu, jumlah responden yang pernah membeli asuransi secara online sebanyak 12 orang. Gambar 5.4 merupakan persentase kepemilikan asuransi dan Gambar 5.5 merupakan persentase pengalaman pembelian asuransi secara daring.

Gambar 5.4 Persentase Kepemilikan Asuransi Responden Kuesioner

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000024_649e2fb52ac4fde2ec86eb341984f4cfcf521f32671463b9685b8a656b9a2342.png)

Gambar 5.5 Persentase Pembelian Asuransi Online Responden Kuesioner

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000025_9f8b4e770d812f5d72fec28362ea75893c6b0962462e1816d9e04c0b42ea3eb5.png)

#### 5.2.2 Responden Usability Testing

Responden yang terlibat dalam usability testing sebanyak 16 orang. Responden usability testing yang dihubungi adalah responden yang menjawab bersedia untuk mengikuti wawancara lanjutan pada kuesioner usability. Responden dari kategori nasabah asuransi Sequis Life yang bersedia untuk mengikuti wawancara sejumlah 10 responden dan yang berhasil dihubungi serta merespon undangan usability testing sejumlah dua orang. Rincian realisasi rekrutmen responden usability testing dapat dilihat pada Tabel 5.4.

Tabel 5.4 Realisasi Rekrutmen Responden Usability Testing

|   No | Kategori                     |   Jumlah Responden | Persentase   |
|------|------------------------------|--------------------|--------------|
|   1. | Pengunjung website Super You |                  0 | 0%           |
|   2. | Nasabah asuransi Sequis Life |                  2 | 12,5%        |
|   3. | Target Pengguna Super You    |                 14 | 87,5%        |

Selain responden kuesioner usability berdasarkan kategori pengguna, deskripsi responden juga dijelaskan dalam rincian demografi dari seluruh responden. Persentase jenis kelamin responden usability testing dapat dilihat pada Gambar 5.6. Jenis kelamin perempuan sebanyak 12 orang dari seluruh responden usability testing.

Gambar 5.6 Persentase Jenis Kelamin Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000026_e55e13b93878d6ff960bcf7dc0a6480de5f96b5b0169d916f4430a5453b930ab.png)

Usia responden usability testing paling banyak pada rentang usia &gt; 25 - 30 tahun dengan jumlah 11 orang. Rentang usia 17 - 25 tahun memiliki jumlah responden sebanyak 4 orang dan rentang usia &gt; 30 - 35 tahun dengan jumlah 1 orang. Persentase rentang usia responden usability testing dapat dilihat pada Gambar 5.7

Gambar 5.7 Persentase Usia Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000027_84176310a371a9aba11e7a0fd71a32ad7b272b4b37d71834f1e948026debacf4.png)

Gambar 5.8 Persentase Profesi Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000028_fe25184ec9558acf71a108d6de97413324391e43c6e105167941af32496db3e0.png)

Jumlah responden yang memiliki asuransi swasta adalah sembilan orang dari seluruh responden usability testing. Persentase kepemilikan asuransi dari responden usability testing dapat dilihat pada Gambar 5.9. Sementara itu jumlah responden yang memiliki pengalaman pembelian asuransi secara daring sebanyak empat orang dari seluruh responden usability testing. Gambar 5.10 merupakan diagram persentase jumlah responden yang pernah membeli asuransi secara daring.

Gambar 5.9 Persentase Kepemilikan Asuransi Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000029_d0aa9bb7c2b659e2db535af48f79a84497db675b87181294333c9ee63b793a4e.png)

Berdasarkan informasi jumlah responden yang memilik asuransi swasta dan memiliki pengalaman pembelian asuransi, dapat disimpulkan bahwa responden usability testing sesuai dengan kriteria target pengguna dari chatbot SOVIA. Chatbot SOVIA ditargetkan untuk memudahkan proses pembelian asuransi bagi pengguna yang belum pernah membeli asuransi terutama secara online.

Gambar 5.10 Persentase Pembelian Asuransi Online Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000030_a1868a4347abb10200e3ac2be3750725d09b0a4fa279ce0f8aaea9bd0b02253d.png)

### 5.3 Analisis Hasil Kuesioner UEQ dan CUQ

Jawaban yang dikumpulkan dari tahap kuesioner usability kemudian diolah sesuai dengan instrumen kuesioner yang digunakan yaitu User Experience Questionnaire (UEQ) dan Chatbot Usability Questionnaire (CUQ). Hasil kuesioner usability dianalisis dalam dua kelompok terpisah yaitu seluruh responden kuesioner usability yang berjumlah 100 orang dan seluruh responden dari usability testing yang berjumlah 16 orang.

#### 5.3.1 Responden Kuesioner Usability

Instrumen pertama yaitu UEQ yang memungkinkan penilaian cepat dari pengalaman untuk berbagai produk interaktif. Hasil pengolahan kuesioner UEQ pada 100 orang responden kuesioner usability dapat dilihat pada Tabel 5.5. Berdasarkan hasil tersebut enam skala yang dinilai dari kuesioner UEQ menunjukkan bahwa skala daya tarik menghasilkan nilai mean paling tinggi dan skala kebaruan menghasilkan nilai kebaruan paling rendah.

Tabel 5.5 Nilai Mean Skala UEQ dari Responden Kuesioner Usability

| Skala      | Mean   |
|------------|--------|
| Daya tarik | 1,11   |
| Kejelasan  | 1,05   |
| Efisiensi  | 1,06   |
| Ketepatan  | 0,82   |
| Stimulasi  | 0,85   |
| Kebaruan   | 0,57   |

Nilai mean dari setiap skala UEQ dikategorikan "netral" apabila bernilai &lt; 1 (Rauschenberger et al., 2013). Hasil UEQ pada Tabel 5.5 menunjukkan skala ketepatan (0,82), stimulasi (0,85) dan kebaruan (0,57) dikategorikan tidak netral karena bernilai &lt; 1. Selain itu, skala daya tarik (1,11), kejelasan (1,05), dan efisiensi (1,06) dikategorikan netral karena bernilai &gt; 1.

Gambar 5.11 Nilai Benchmark dari Responden Kuesioner Usability

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000031_2892aab2910977d1275dfa5d7af865a283271552d3e9b39b868fdcb7dfa8ebfe.png)

Instrumen kedua yang digunakan pada kuesioner usability adalah CUQ. Skor CUQ diperoleh dari perhitungan skor yang diperoleh oleh masing-masing responden kuesioner usability. Rincian skor CUQ untuk setiap responden kuesioner usability dapat dilihat pada Tabel 5.6.

Tabel 5.6 Skor CUQ dari Setiap Responden Kuesioner Usability

| Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   |
|------------------|------------|------------------|------------|------------------|------------|------------------|------------|
| R1               | 42,2       | R26              | 59,4       | R51              | 29,7       | R76              | 60,9       |
| R2               | 59,4       | R27              | 50,0       | R52              | 54,7       | R77              | 54,7       |
| R3               | 53,1       | R28              | 70,3       | R53              | 45,3       | R78              | 59,4       |
| R4               | 50,0       | R29              | 57,8       | R54              | 53,1       | R79              | 62,5       |
| R5               | 53,1       | R30              | 50,0       | R55              | 64,1       | R80              | 53,1       |
| R6               | 64,1       | R31              | 54,7       | R56              | 73,4       | R81              | 53,1       |
| R7               | 51,6       | R32              | 62,5       | R57              | 62,5       | R82              | 50,0       |
| R8               | 59,4       | R33              | 65,6       | R58              | 78,1       | R83              | 51,6       |
| R9               | 54,7       | R34              | 65,6       | R59              | 51,6       | R84              | 54,7       |
| R10              | 62,5       | R35              | 50,0       | R60              | 67,2       | R85              | 59,4       |
| R11              | 62,5       | R36              | 64,1       | R61              | 48,4       | R86              | 68,8       |
| R12              | 50,0       | R37              | 64,1       | R62              | 59,4       | R87              | 59,4       |
| R13              | 51,6       | R38              | 65,6       | R63              | 57,8       | R88              | 46,9       |
| R14              | 54,7       | R39              | 65,6       | R64              | 56,3       | R89              | 65,6       |
| R15              | 53,1       | R40              | 50,0       | R65              | 57,8       | R90              | 51,6       |
| R16              | 53,1       | R41              | 65,6       | R66              | 73,4       | R91              | 53,1       |
| R17              | 53,1       | R42              | 54,7       | R67              | 56,3       | R92              | 60,9       |
| R18              | 56,3       | R43              | 51,6       | R68              | 53,1       | R93              | 32,8       |
| R19              | 64,1       | R44              | 51,6       | R69              | 46,9       | R94              | 21,9       |
| R20              | 59,4       | R45              | 50,0       | R70              | 67,2       | R95              | 25.0       |
| R21              | 53,1       | R46              | 53,1       | R71              | 60,9       | R96              | 29,7       |
| R22              | 54,7       | R47              | 51,6       | R72              | 51,6       | R97              | 34,4       |
| R23              | 54,7       | R48              | 56,3       | R73              | 50,0       | R98              | 32,8       |
| R24              | 51,6       | R49              | 54,7       | R74              | 62,5       | R99              | 29,7       |
| R25              | 51,6       | R50              | 57,8       | R75              | 50,0       | R100             | 34,4       |

Skor CUQ dinilai dari skala 1 sampai dengan 100. Skor keseluruhan CUQ dari chatbot SOVIA yang dihasilkan dari 100 responden kuesioner usability adalah 54,6 ± 10.2. Hal ini menunjukkan bahwa chatbot SOVIA memiliki kesempatan untuk ditingkatkan hingga skor maksimal dari skor CUQ. Skor terendah yang diperoleh dari responden adalah 21,9 dan skor tertinggi adalah 78,1. Diagram skor dari CUQ dapat dilihat pada Gambar 5.12.

Gambar 5.12 Skor CUQ dari Responden Kuesioner Usability

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000032_49b3318adff1d7418596379f7f8ed6fd3007598c982fc15be05509db4530712d.png)

#### 5.3.2 Responden Usability Testing

Penilaian skor kuesioner usability juga dilihat secara spesifik dari 16 responden usability testing. Hal ini dilakukan bertujuan untuk mengetahui nilai yang diberikan oleh responden usability testing dan kemudian dapat dibandingkan dengan nilai yang diberikan oleh responden usability testing setelah dilakukan perbaikan purwarupa. Hasil pengolahan data dari kuesioner UEQ dari responden usability testing dapat dilihat pada Tabel 5.7. Berdasarkan kategori netral dari nilai mean dari setiap skala UEQ yang bernilai &lt; 1 (Rauschenberger et al., 2013), skala daya tarik, kejelasan, efisiensi, dan stimulasi dapat dikategorikan netral. Sementara itu, skala ketepatan dan kebaruan dikategorikan tidak netral karena bernilai &lt; 1.

Tabel 5.7 Nilai Mean Skala UEQ dari Responden Usability Testing

| Skala      | Mean   |
|------------|--------|
| Daya tarik | 1,13   |
| Kejelasan  | 1,23   |
| Efisiensi  | 1,03   |

| Skala     | Mean   |
|-----------|--------|
| Ketepatan | 0,84   |
| Stimulasi | 1,00   |
| Kebaruan  | 0,72   |

Selain itu, pengolahan kuesioner UEQ dapat dilihat dari nilai benchmark UEQ dari chatbot SOVIA yang terbagi menjadi enak kategori yaitu sempurna (excellent), baik (good), di atas rata-rata (above average), di bawah rata-rata (below average), dan buruk (bad). Enam skala UEQ dari chatbot SOVIA menunjukkan nilai di bawah rata-rata. Hal ini menunjukkan chatbot SOVIA memiliki ruang untuk diperbaiki untuk mendapat skor yang lebih baik pada kategori di atas rata-rata dan baik bahkan sempurna. Diagram nilai benchmark skor UEQ chatbot SOVIA dari 16 responden usability test dapat dilihat pada Gambar 5.13.

Gambar 5.13 Nilai Benchmark dari Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000033_877085cd4230dbda056af9f17d4d09324a21812fb58115747f02a0d18787dc46.png)

Skor CUQ dari 16 responden usability testing tidak berbeda jauh dengan skor CUQ dari 100 responden kuesioner usability. Skor CUQ yang dihasilkan dari 16 responden usability testing adalah 55,8 ± 11,4. Oleh karena itu, skor CUQ baik dari 100 responden kuesioner usability maupun 16 responden usability testing menunjukkan hasil yang belum maksimal dari chatbot SOVIA. Skor CUQ dari responden usability testing dapat dilihat pada Gambar 5.14.

Gambar 5.14 Skor CUQ dari Responden Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000034_46e1f6d1588e443a18d63a9ced5e09b175bf27f3fc0c95e5766e82319a5e0439.png)

Hasil pengolahan data kuesioner CUQ menunjukkan skor yang masih dapat ditingkatkan untuk menujuk skor tertinggi CUQ yaitu 100. Skor ini akan dibandingkan dengan skor CUQ yang dihasilkan dari tahap evaluasi desain rekomendasi perbaikan. Hal ini bertujuan untuk mengetahui perubahan desain perbaikan dapat berpengaruh pada skor CUQ yang dihasilkan.

### 5.4 Analisis Hasil Usability Testing

Hasil dari usability testing diolah secara kualitatif dengan melakukan pengkodean, pengelolaan, dan penarikan kesimpulan dari hasil observasi. Usability testing dilakukan secara daring dengan para responden diminta menjalankan 13 skenario tugas. Selama responden menjalankan skenario tugas direkam dan dicatat setiap permasalahan atau isu yang dihadapi oleh responden. Responden dinilai menghadapi permasalahan atau isu ketika responden gagal memperhatikan sesuatu, salah menjalankan arahan, atau salah menginterpretasikan aturan yang ditetapkan (Foundation, n.d.). Matriks permasalahan yang dihadapi oleh responden untuk setiap skenario tugas dapat dilihat pada Tabel 5.8.

Tabel 5.8 Matriks Permasalahan yang dihadapi Responden Usability Testing

| No                             | Responden                      |   Skenario Tugas - 1 |   Skenario Tugas - 2 |   Skenario Tugas - 3 |   Skenario Tugas - 4 |   Skenario Tugas - 5 |   Skenario Tugas - 6 |   Skenario Tugas - 7 |   Skenario Tugas - 8 |   Skenario Tugas - 9 |   Skenario Tugas - 10 |   Skenario Tugas - 11 |   Skenario Tugas - 12 |   Skenario Tugas - 13 |
|--------------------------------|--------------------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|-----------------------|-----------------------|-----------------------|-----------------------|
| 1                              | R1                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 2                              | R2                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 3                              | R3                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 4                              | R4                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 5                              | R5                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 6                              | R6                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 7                              | R7                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 8                              | R8                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 9                              | R9                             |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 10                             | R10                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 11                             | R11                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 12                             | R12                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 13                             | R13                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 14                             | R14                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 15                             | R15                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| 16                             | R16                            |                      |                      |                      |                      |                      |                      |                      |                      |                      |                       |                       |                       |                       |
| Total Permasalahan             | Total Permasalahan             |                    8 |                   11 |                   14 |                    1 |                    9 |                    5 |                    8 |                   12 |                    6 |                     4 |                     4 |                    10 |                     4 |
| Frekuensi (dalam persentase %) | Frekuensi (dalam persentase %) |                   50 |                   69 |                   88 |                    6 |                   56 |                   31 |                   50 |                   75 |                   38 |                    25 |                    25 |                    63 |                    25 |

Keterangan:

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000035_031dd9d6a166777ff26649a2297f0fc1752790147e2dd6d9e07a0e68f9459d93.png)

Responden menghadapi permasalahan pada skenario tugas tersebut

Analisis lanjutan dari hasil usability testing dapat dilihat dari frekuensi permasalahan yang dihadapi oleh responden. Frekuensi permasalahan dari setiap skenario tugas dihitung dari total permasalahan dibagi dengan jumlah peserta usability testing. Frekuensi permasalahan dapat dikategorikan menjadi 4 tingkat frekuensi yaitu: tingkat 1: ≤ 10%, tingkat 2: 11 - 50%, tingkat 3: 51 - 89%, tingkat 4: ≥ 90% (Sauro &amp; Lewis, 2016). Berdasarkan matriks permasalahan pada Tabel 5.8, terdapat lima skenario tugas yang tergolong dalam tingkat 3 yaitu skenario tugas 2 (69%), 3 (88%), 5 (56%), 8 (75%), 12 (63%). Skenario tugas yang tergolong dalam tingkat 2 terdapat tujuh skenario tugas yaitu skenario tugas 1 (50%), 6 (31%), 7 (50%), 9 (38%),

10 (25%), 11 (25%), 13 (25%). Skenario tugas yang tergolong dalam tingkat 1 yaitu skenario tugas 4 dengan frekuensi 6%.

### 5.5 Identifikasi Masalah SOVIA

Permasalahan dari chatbot SOVIA ditemukan dari open-ended questions yang disebar bersamaan dengan kuesioner UEQ dan CUQ. Selain itu permasalahan juga diidentifikasi dari hasil usability testing. Permasalahan yang ditemukan dari dua tahap tersebut kemudian dikodifikasi dan dikelompokkan ke dalam kategori panduan usability yang dihasilkan dari penggabungan berbagai panduan, kategori dan standar untuk melakukan evaluasi usability (Marenkov et al., 2017)

Permasalahan yang berhasil diidentifikasikan dari open-ended questions yang diisi oleh 100 orang responden menghasilkan 17 pernyataan permasalahan. Pernyataan permasalahan yang berhasil ditemukan dapat dikelompokkan menjadi lima kategori. Persentase permasalahan yang ditemukan untuk setiap kategori dapat dilihat pada Gambar 5.15.

Gambar 5.15 Persentase Permasalahan yang ditemukan dari Open-Ended Questions

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000036_1e8629cdbd2aae9f5d9027c5ac5c73396da01ddc1908726857ccebdd4521239e.png)

Hasil observasi usability testing yang dilakukan dengan 16 orang responden menghasilkan 40 pernyataan permasalahan yang dapat dikelompokkan menjadi tujuh kategori. Persentase permasalahan untuk setiap kategori dapat dilihat pada Gambar 5.16. Sejalan dengan hasil yang ditemukan dari open-ended questions, kategori permasalahan yang berkaitan dengan kebutuhan informasi dan konten atau kategori organisation of information and content mencapai 46% dan menjadi kategori yang paling banyak dihadapi pengguna. Daftar permasalahan yang berhasil diidentifikasikan dari tahap usability testing dapat dilihat pada Lampiran 9.

Gambar 5.16 Persentase Permasalahan yang ditemukan dari Usability Testing

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000037_81eea5f255e6c3a578ebc6a06e28b6d5c2289a69da6706b737e01da682d46f3c.png)

Rincian permasalahan yang ditemukan dari open-ended questions dapat dilihat pada Tabel 5.9. Dari daftar permasalahan menunjukkan kategori yang berkaitan terkait konten dan informasi ditemukan menjadi kategori yang paling banyak dihadapi pengguna. Hal ini berhubungan dengan kecukupan informasi yang gagal disampaikan oleh chatbot SOVIA sehingga mengakibatkan kebingungan bagi pengguna.

Tabel 5.9 Daftar Permasalahan yang ditemukan dari Open-ended Questions

|   No | Kategori                        | Kode   | Permasalahan                                                                                                |
|------|---------------------------------|--------|-------------------------------------------------------------------------------------------------------------|
|   1. | Accessibility and Compatibility | KO1    | Rekomendasi produk asuransi muncul sangat lama dan harus direfresh terlebih dahulu                          |
|   1. | Accessibility and Compatibility | KO2    | Fitur Pilih Produk lain tidak berfungsi                                                                     |
|   2. | Graphics,                       | KO3    | Tampilan kaku, polos dan kurang interaktif                                                                  |
|   2. | Images and Multimedia           | KO4    | Untuk meningkatkan interaktif chatting dapat ditambahkan gambar, video, atau infografis                     |
|   3. |                                 | KO5    | Pertanyaan mengenai email dan nomor hp diawal proses chat dinilai terlalu privasi untuk langsung ditanyakan |

|   No | Kategori                                | Kode   | Permasalahan                                                                                                                                                                |
|------|-----------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|      | Organisation of Information and Content | KO6    | Tidak ada penjelasan tujuan dan fungsi chatbot dari awal komunikasi                                                                                                         |
|      | Organisation of Information and Content | KO7    | Tidak ada penjelasan produk asuransi yang direkomendasikan dan hanya muncul produknya saja                                                                                  |
|      | Organisation of Information and Content | KO8    | Penjelasan yang tidak dapat dipahami dan tidak relevan                                                                                                                      |
|      | Organisation of Information and Content | KO9    | Beberapa history chatbot hilang seperti pertanyaan mengenai jenis kelamin dan no KTP                                                                                        |
|      | Organisation of Information and Content | KO10   | Tidak ada penjelasan mengenai tujuan pengumpulan data dan informasi serta bagaimana prosedur keamanan datanya                                                               |
|      | Organisation of Information and Content | KO11   | Tidak ada penjelasan mengenai benefit dari asuransi dan istilah asuransi yang dapat menarik minat untuk membeli produk asuransi                                             |
|      | Organisation of Information and Content | KO12   | Tidak ada fitur untuk bertanya secara bebas mengenai produk asuransi                                                                                                        |
|   4. | Page Layout and Navigation              | KO13   | Informasi pada FAQ tidak dapat diakses melalui chatbot                                                                                                                      |
|   4. | Page Layout and Navigation              | KO14   | Pertanyaan tempat lahir tidak dapat mengakomodir desa padahal sudah sesuai dengan yang tertera pada KTP                                                                     |
|   4. | Page Layout and Navigation              | KO15   | Chatbot hanya memberikan opsi 'Mau' pada pertanyaan: "Kamu mau mengambil produk ini?". Tidak ada disediakan opsi untuk mencari produk lain dan ditanyakan pertimbangan lain |
|   5. | Scrolling, Paging and Links             | KO16   | Kesulitan pilih tanggal lahir                                                                                                                                               |
|   5. | Scrolling, Paging and Links             | KO17   | Pilihan yang disediakan perlu effort untuk menggeser seperti pilihan jumlah pengeluaran dan ahli waris                                                                      |

Daftar permasalahan yang berhasil diidentifikasikan dari open-ended questions yang terdapat pada kuesioner daring sebanyak 17 isu. Daftar isu permasalahan ini akan digabungkan dengan 41 isu yang diidentifikasikan dari usaibility testing. Daftar permasalahan yang diperoleh kemudian dianalisis untuk menyusun rekomendasi perbaikan desain antarmuka pada tahap selanjutnya.

### 5.6 Perancangan Rekomendasi Perbaikan Desain Antarmuka

Perancangan rekomendasi perbaikan desain antarmuka dimulai dengan melakukan analisis permasalahan dengan memetakan terhadap prinsip heuristic evaluation of conversational design. Setiap pernyataan permasalahan yang berhasil diidentifikasikan dari tahap kuesioner usability dan usability testing kemudian dikombinasi dan dianalisis. Pada tahap ini dilakukan kombinasi dari pernyataan permasalahan yang mirip serta eliminasi pernyataan permasalahan yang bukan merupakan masalah terkait user interface dan user experience. Pernyataan permasalahan yang dieliminasi dapat dilihat pada Tabel 5.10.

Tabel 5.10 Daftar Pernyataan Pemasalahan yang dieliminasi

|   No | Kode     | Permasalahan                                                                                                               | Alasan Eliminasi                                                                                                   |
|------|----------|----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
|   1. | KO1, KU2 | Rekomendasi produk asuransi muncul sangat lama dan harus di-refresh terlebih dahulu                                        | Permasalahan terkait masalah proses loading dan koneksi sehingga tidak dapat diakomodir dalam perbaikan antarmuka. |
|   2. | KO14     | Pertanyaan tempat lahir tidak dapat mengakomodir desa padahal sudah sesuai dengan yang tertera pada KTP                    | Permasalahan terkait data desa yang tidak terdapat pada database sehingga bersifat fungsional                      |
|   3. | KO8      | Penjelasan yang tidak dapat dipahami dan tidak relevan                                                                     | Permasalahan tidak menginformasikan bagian yang tidak dapat dipahami                                               |
|   4. | KU17     | Informasi tanggal lahir terlalu sensitif, lebih prefer pengisian usia                                                      | Informasi tanggal lahir wajib untuk dikumpulkan saat proses pembelian asuransi                                     |
|   5. | KU18     | Diberikan pilihan kendaraan mobil, namun asuransi yang direkomendasikan tidak ada perlindungan mobil atau kecelakaan mobil | Permasalahan terkait logika rekomendasi produk yang bersifat fungsional sehingga tidak                             |

|   No | Kode   | Permasalahan                                                            | Alasan Eliminasi                                                                                                                       |
|------|--------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
|      |        |                                                                         | dapat diakomodir dalam perbaikan antarmuka.                                                                                            |
|   6. | KU25   | Kecamatan dan kelurahan tidak bisa otomatis terisi setelah isi kode pos | Permasalahan terkait fungsi validasi kecamatan dan kelurahan berdasarkan kode pos dan perlu perbaikan dari sisi koding bukan antarmuka |

Hasil kombinasi pernyataan permasalahan yang akan diakomodir dalam perbaikan antarmuka berasal dari hasil kuesioner usability pada Tabel 5.9 dan hasil usability testing pada Lampiran 9. Kombinasi pernyataan permasalahan menghasilkan 25 analisis permasalahan yang telah dipetakan kepada prinsip heuristic evaluation of conversational design. Daftar analisis permasalahan yang berhasil dikombinasikan dapat dilihat pada Tabel 5.11.

Tabel 5.11 Daftar Permasalahan yang dipetakan pada Heuristic Evaluation of Conversational Design

| Kode Permasalahan   | Kode Pemasalahan (KO dan atau KU)   | Deskripsi Permasalahan                                                                                                                                 | Komponen                          |
|---------------------|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| P1                  | KU1, KU16, KO12, KO13               | Tombol Tanya SOVIA tidak berfungsi dan diharapkan memberikan fitur tanya jawab kepada SOVIA seperti kepada customer service                            | Help and Guidance                 |
| P2                  | KU3                                 | Judul "Informasi Produk" pada halaman Verfikasi Pesanan terlihat seperti textfield dan dikira dapat diketik                                            | Consistency and Standard          |
| P3                  | KU5, KO11                           | Tidak ada informasi mengenai asuransi dan istilah asuransi (seperti tertanggung, ahli waris, dll)                                                      | Help and Guidance                 |
| P4                  | KU6, KU9, KU10, KU11, KO7           | Tidak ada penjelasan mengenai produk yang direkomendasikan (masa pertanggungan, jenis produk asuransi, cakupan usia)                                   | Help and Guidance                 |
| P5                  | KU7, KU21, KO10                     | Chatbot tidak ada menginformasikan jaminan keamanan terhadap data sensitif yang ditanyakan                                                             | Trustworthiness                   |
| P6                  | KU8                                 | Pertanyaan nama dan jenis kelamin tidak perlu sebelum pengguna ditanyakan sudah punya akun atau belum                                                  | Trustworthiness                   |
| P7                  | KU12                                | Informasi "untuk tertanggung dibawah 17 tahun mohon memasukkan NIK" membingungkan dan tidak sesuai padahal telah mengisi tanggal lahir diatas 17 tahun | Flexibility and Efficiency of Use |
| P8                  | KU13, KU37, KU39                    | Pada halaman verifikasi, tidak ada perintah diatas checkbox yang menandakan checkbox bisa dipilih dan tampilannya abu-abu tidak terlihat bisa dipilih  | Consistency and Standard          |
| P9                  | KU14                                | Tidak ada informasi durasi pembayaran dari harga yang muncul (apakah bulanan atau sekali bayar) dari produk yang direkomendasikan                      | Help and Guidance                 |
| P10                 | KU19, KU20, KO6                     | Tidak ada pengenalan informasi fungsi dan tujuan dari SOVIA maupun Sequis Online diawal                                                                | Help and Guidance                 |

| Kode Permasalahan   | Kode Pemasalahan (KO dan atau KU)   | Deskripsi Permasalahan                                                                                                                                                                                                                          | Komponen                                              |
|---------------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| P11                 | KU22                                | Informasi "Alamat akan digunakan untuk pengiriman polis" tidak terbaca.                                                                                                                                                                         | User Control and Freedom                              |
| P12                 | KU23, KU27, KU29, KO2               | Fitur Rekomendasi Produk Lain tidak menampilkan produk yang berbeda                                                                                                                                                                             | Visibility of system status                           |
| P13                 | KU24                                | Posisi checklist diatas syarat dan ketentuan yang membingungkan karena dicek dulu tanpa baca isi syarat dan ketentuan                                                                                                                           | Consistency and Standard                              |
| P14                 | KU26, KO9                           | History chat hilang setelah berhasil login                                                                                                                                                                                                      | Context Preservation                                  |
| P15                 | KU28                                | Setelah memilih Lanjutkan pada pop-up pengisian alamat, chat tidak langsung terkirim dan harus diklik Send lagi                                                                                                                                 | Flexibility and Efficiency of Use                     |
| P16                 | KU30, KO16                          | Pemilihan tahun lahir harus memilih tahun lebih dari 3 kali klik                                                                                                                                                                                | Flexibility and Efficiency of Use                     |
| P17                 | KU31, KO17                          | PIlihan yang disediakan memerlukan effort untuk menggeser (seperti pilihan jumlah pengeluaran, jenis tertanggung dan jenis ahli waris)                                                                                                          | Flexibility and Efficiency of Use                     |
| P18                 | KU32                                | Link ringkasan produk tidak terllihat seperti link                                                                                                                                                                                              | Consistency and Standard                              |
| P19                 | KU33                                | Pilihan produk tambahan (Super Motor Protection/Super Holiday Protection) tidak terlihat bisa dipilih                                                                                                                                           | Consistency and Standard                              |
| P20                 | KU34, KU38                          | Checklist verifikasi terlalu banyak dan tampilan dalam radio button yang dikira hanya pilih salah satu. Tampilan checkbox untuk metode pembayaran menggunakan input type yang sama dengan checkbox verifikasi namun hanya bisa milih salah satu | Consistency and Standard                              |
| P21                 | KU35                                | Pesan validasi KTP harus 16 digit hanya muncul sesaat dan hampir tidak terlihat                                                                                                                                                                 | Help user Recognize, Diagnose and Recover from Errors |
| P22                 | KU36                                | Saat pengisian tanggal lahir muncul pesan: "Informasi usia masuk mulai usia 6-65 tahun" yang tidak terlihat jelas                                                                                                                               | Help user Recognize, Diagnose and Recover from Errors |

| Kode Permasalahan   | Kode Pemasalahan (KO dan atau KU)   | Deskripsi Permasalahan                                                                                                                                                      | Komponen                                              |
|---------------------|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| P23                 | KU39                                | Font pada checklist verifikasi terlalu kecil dan berbeda dengan ukuran font data yang lain                                                                                  | Consistency and Standard                              |
| P24                 | KU40                                | Pesan validasi: NIK harus diantara 16 dan 16 digit membingungkan                                                                                                            | Help user Recognize, Diagnose and Recover from Errors |
| P25                 | KO15                                | Chatbot hanya memberikan opsi 'Mau' pada pertanyaan: "Kamu mau mengambil produk ini?". Tidak ada disediakan opsi untuk mencari produk lain dan ditanyakan pertimbangan lain | User Control and Freedom                              |

Daftar permasalahan yang telah berhasil diidentifikasikan kemudian dianalisis rekomendasi perbaikan desain antarmuka yang sesuai dengan prinsip dari Shneiderman's Eight Golden Rules of Interface Design. Daftar solusi perbaikan dari chatbot SOVIA dapat dilihat pada Tabel 5.12.

Tabel 5.12 Daftar Rekomendasi Perbaikan Chatbot SOVIA

| Kode Perbaikan   | Kode Permasalahan   | Deskripsi Perbaikan                                                                                                                                                                                                                | Komponen Shneiderman              |
|------------------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| S1               | P1                  | Membuat tampilan SOVIA yang memungkinkan pengguna bertanya kepada SOVIA dengan memanfaatkan informasi pada FAQ sehingga pengguna dapat memilih kategori pertanyaan berdasarkan FAQ                                                 | Support internal locus of control |
| S2               | P2                  | Mengubah warna font judul pada halaman verifikasi produk menjadi lebih bold dan mengubah ukuran font menjadi yang lebih besar                                                                                                      | Strive for consistency            |
| S3               | P3                  | Menambahkan pilihan untuk memberikan penjelasan mengenai istilah asuransi saat chatbot sedang membicarakan istilah tersebut. Serta membuat penjelasan untuk setiap istilah asuransi ketika pengguna memilih untuk butuh penjelasan | Cater to universalizability       |

## Universitas Indonesia

| Kode Perbaikan   | Kode Permasalahan   | Deskripsi Perbaikan                                                                                                                                                                         | Komponen Shneiderman              |
|------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| S4               | P4                  | Menambahkan pilihan untuk memberikan penjelasan dari produk yang direkomendasikan. Serta menyiapkan kalimat penjelasan dari rekomendasi produk jika pengguna memilih butuh untuk dijelaskan | Cater to universalizability       |
| S5               | P5                  | Menambahkan penjelasan mengenai jaminan keamanan serta adanya pengawasan OJK oleh SOVIA setiap setelah menanyakan informasi sensitif                                                        | Offer informative feedback        |
| S6               | P6                  | Mengubah alur percakapan dengan menanyakan kepemilikan akun terlebih dahulu                                                                                                                 | Support internal locus of control |
| S7               | P7                  | Mengubah tampilan chat menjadi dua chat terpisah yaitu: Chat 1: Mohon isi no. KTP Chat 2: Jika tertanggung belum memiliki KTP atau berusia dibawah 17 tahun, silahkan isi no NIK pada KK    | Reduce short-term memory load     |
| S8               | P8                  | Menambahkan kalimat: "Silahkan centang pernyataan-pernyataan dibawah ini:"                                                                                                                  | Support internal locus of control |
| S9               | P9                  | Menambahkan informasi keterangan durasi pembayaran                                                                                                                                          | Support internal locus of control |
| S10              | P10                 | Menambahkan penjelasan pengenalan mengenai Sequis Online dan SOVIA pada awal chat                                                                                                           | Offer informative feedback        |
| S11              | P11                 | Pesan kegunaan informasi alamat dimunculkan pada riwayat chat SOVIA                                                                                                                         | Support internal locus of control |
| S12              | P12                 | Mengubah tampilan chat dengan memunculkan rekomendasi produk yang baru pada chat yang berbeda dengan rekomendasi produk sebelumnya                                                          | Permit easy reversal of actions   |
| S13              | P13                 | Mengubah posisi syarat ketentuan ke bagian atas dan checkbox ke bagian bawah                                                                                                                | Reduce short-term memory load     |
| S14              | P14                 | Mengubah tampilan dengan tetap menampilkan chat setelah berhasil login                                                                                                                      | Reduce short-term memory load     |
| S15              | P15                 | Mengubah teks tombol menjadi "Submit" sehingga alamat akan langsung tersubmit dari pop-up                                                                                                   | Reduce short-term memory load     |
| S16              | P16                 | Mengubah tampilan tahun lahir dalam bentuk list                                                                                                                                             | Support internal locus of control |

| Kode Perbaikan   | Kode Permasalahan   | Deskripsi Perbaikan                                                                                                                            | Komponen Shneiderman                        |
|------------------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| S17              | P17                 | Memunculkan pilihan pada layar chat sehingga tidak memerlukan effort menggeser                                                                 | Reduce short-term memory load               |
| S18              | P18                 | Menambahkan logo pdf dengan warna merah serta mengubah tampilan link menjadi lebih tebal dan underline                                         | Reduce short-term memory load               |
| S19              | P19                 | Mengubah warna checkbox dari suplemen dari abu-abu menjadi hitam agar terlihat lebih bisa dipilih. Dengan tampilan yang secara default terbuka | Strive for consistency                      |
| S20              | P20                 | Mengubah elemen menjadi radio button pada pilihan metode pembayaran dan checkbox pada pilihan verifikasi                                       | Strive for consistency                      |
| S21              | P21                 | Memunculkan pesan validasi KTP pada riwayat chat SOVIA                                                                                         | Prevent Error / Offer simple error handling |
| S22              | P22                 | Memunculkan pesan validasi usia masuk pada riwayat chat SOVIA                                                                                  | Prevent Error / Offer simple error handling |
| S23              | P23                 | Mengubah ukuran font pada checklist verifikasi yang lebih besar                                                                                | Strive for consistency                      |
| S24              | P24                 | Mengubah pesan validasi menjadi: "No. KTP harus 16 digit"                                                                                      | Prevent Error / Offer simple error handling |
| S25              | P25                 | Menambahkan pilihan "Tidak Sekarang" pada hasil rekomendasi yang diberikan.                                                                    | Permit easy reversal of actions             |

Rekomendasi solusi perbaikan yang telah disusun pada Tabel 5.12. kemudian dikelompokkan berdasarkan skenario tugas yang digunakan pada usability testing. Pengelompokkan solusi perbaikan berdasarkan tugas usability testing dapat membantu memudahkan untuk mengidentifikasikan setiap solusi perbaikan yang berhubungan dalam perancangan purwarupa. Beberapa tugas usability testing yang digunakan memiliki alur percakapan yang sama namun berbeda skenario tugas antara pengguna baru dan lama seperti tugas 3 dan 9, tugas 4 dan 10, 6 dan 11, serta 12 dan 13. Hasil seluruh pengelompokan solusi perbaikan dapat dilihat pada Tabel 5.13.

Tabel 5.13 Pengelompokkan Solusi Perbaikan Berdasarkan Skenario Tugas

| Tugas   | Deskripsi Tugas                                         | Kode Perbaikan   | Deskripsi Perbaikan                                                                                                                                                                                                                |
|---------|---------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.      | Melakukan pengisian informasi pribadi                   | S1               | Membuat tampilan SOVIA yang memungkinkan pengguna bertanya kepada SOVIA dengan memanfaatkan informasi pada FAQ sehingga pengguna dapat memilih kategori pertanyaan berdasarkan FAQ                                                 |
| 1.      | Melakukan pengisian informasi pribadi                   | S3               | Menambahkan pilihan untuk memberikan penjelasan mengenai istilah asuransi saat chatbot sedang membicarakan istilah tersebut. Serta membuat penjelasan untuk setiap istilah asuransi ketika pengguna memilih untuk butuh penjelasan |
| 1.      | Melakukan pengisian informasi pribadi                   | S5               | Menambahkan penjelasan mengenai jaminan keamanan serta adanya pengawasan OJK oleh SOVIA setiap setelah menanyakan informasi sensitif                                                                                               |
| 1.      | Melakukan pengisian informasi pribadi                   | S6               | Mengubah alur percakapan dengan menanyakan kepemilikan akun terlebih dahulu sebelum bertanya nama dan jenis kelamin                                                                                                                |
| 1.      | Melakukan pengisian informasi pribadi                   | S10              | Menambahkan penjelasan pengenalan mengenai Sequis Online dan SOVIA pada awal chat                                                                                                                                                  |
| 1.      | Melakukan pengisian informasi pribadi                   | S16              | Mengubah tampilan tahun lahir dalam bentuk list                                                                                                                                                                                    |
| 1.      | Melakukan pengisian informasi pribadi                   | S22              | Memunculkan pesan validasi usia masuk pada riwayat chat SOVIA                                                                                                                                                                      |
| 2       | Melakukan pengisian informasi kebutuhan produk asuransi | S17              | Memunculkan pilihan pada layar chat sehingga tidak memerlukan effort menggeser (tujuan perlindungan)                                                                                                                               |
| 3, 9    | Mengecek manfaat dan pertanggungan produk asuransi      | S4               | Menambahkan pilihan untuk memberikan penjelasan dari produk yang direkomendasikan. Serta menyiapkan kalimat penjelasan dari rekomendasi produk jika pengguna memilih butuh untuk dijelaskan                                        |
| 3, 9    | Mengecek manfaat dan pertanggungan produk asuransi      | S9               | Menambahkan informasi keterangan durasi pembayaran                                                                                                                                                                                 |
| 3, 9    | Mengecek manfaat dan pertanggungan produk asuransi      | S18              | Menambahkan logo pdf dengan warna merah serta mengubah tampilan link menjadi lebih tebal dan underline                                                                                                                             |
| 3, 9    | Mengecek manfaat dan pertanggungan produk asuransi      | S19              | Mengubah warna checkbox dari suplemen dari abu-abu menjadi hitam agar terlihat lebih bisa dipilih. Dengan tampilan yang secara default terbuka                                                                                     |

| Tugas   | Deskripsi Tugas                          | Kode Perbaikan   | Deskripsi Perbaikan                                                                                                                                                                      |
|---------|------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4, 10   | Memilih salah satu produk asuransi       | S12              | Mengubah tampilan chat dengan memunculkan rekomendasi produk yang baru pada chat yang berbeda dengan rekomendasi produk sebelumnya                                                       |
| 4, 10   | Memilih salah satu produk asuransi       | S25              | Menambahkan pilihan "Tidak Sekarang" pada hasil rekomendasi yang diberikan.                                                                                                              |
| 5       | Mengisi informasi tambahan tertanggung   | S11              | Pesan kegunaan informasi alamat dimunculkan pada riwayat chat SOVIA                                                                                                                      |
| 5       | Mengisi informasi tambahan tertanggung   | S15              | Mengubah teks tombol menjadi "Submit" sehingga alamat akan langsung tersubmit dari pop- up                                                                                               |
| 6, 11   | Mengisi informasi ahli waris             | S7               | Mengubah tampilan chat menjadi dua chat terpisah yaitu: Chat 1: Mohon isi no. KTP Chat 2: Jika tertanggung belum memiliki KTP atau berusia dibawah 17 tahun, silahkan isi no NIK pada KK |
| 6, 11   | Mengisi informasi ahli waris             | S21              | Memunculkan pesan validasi KTP pada riwayat chat SOVIA                                                                                                                                   |
| 6, 11   | Mengisi informasi ahli waris             | S24              | Mengubah pesan validasi menjadi: "No. KTP harus 16 digit"                                                                                                                                |
| 7       | Login ke dalam sistem Sequis Online      | S14              | Mengubah tampilan dengan tetap menampilkan chat setelah berhasil login                                                                                                                   |
| 12, 13  | Melakukan verifikasi data dan pembayaran | S2               | Mengubah warna font judul pada halaman verifikasi produk menjadi lebih bold dan mengubah ukuran font menjadi yang lebih besar                                                            |
| 12, 13  | Melakukan verifikasi data dan pembayaran | S8               | Menambahkan kalimat: "Silahkan centang pernyataan-pernyataan dibawah ini:"                                                                                                               |
| 12, 13  | Melakukan verifikasi data dan pembayaran | S13              | Mengubah posisi syarat ketentuan ke bagian atas dan checkbox ke bagian bawah                                                                                                             |
| 12, 13  | Melakukan verifikasi data dan pembayaran | S20              | Mengubah elemen menjadi radio button pada pilihan metode pembayaran dan checkbox pada pilihan verifikasi                                                                                 |
| 12, 13  | Melakukan verifikasi data dan pembayaran | S23              | Mengubah ukuran font pada checklist verifikasi yang lebih besar                                                                                                                          |

Kelompok solusi rekomendasi perbaikan berdasarkan skenario tugas pada Tabel 5.13 digunakan pada subbab 5.9 untuk menjelaskan rekomendasi perbaikan yang dilakukan untuk setiap tampilan yang dijalankan dalam satu skenario tugas. Hal ini bertujuan untuk menunjukkan beberapa perbaikan yang dilakukan dalam satu tampilan.

### 5.7 Perancangan Alur Percakapan Perbaikan

Hasil evaluasi chatbot SOVIA melalui kuesioner dan usability testing menunjukkan perlu ada perubahan alur percakapan dari chatbot SOVIA. Daftar perbaikan yang telah disusun pada Tabel 5.13 menunjukkan beberapa rekomendasi perbaikan yang memerlukan perubahan alur percakapan SOVIA yaitu kode perbaikan S1, S3, S4 dan S6 dengan rincian sebagai berikut:

1. Kode perbaikan S1 dan S3 memerlukan adanya penambahan alur percakapan yang memungkinkan pengguna mengajukan pertanyaan kepada chatbot SOVIA. Saat ini chatbot SOVIA belum memiliki kemampuan untuk menjawab pertanyaan dari pengguna. Alur percakapan yang ditambahkan adalah alur pertanyaan SOVIA yang memanfaatkan daftar pertanyaan dan jawaban yang tersedia pada FAQ pada website Super You
2. Kode perbaikan S4 membutuhkan penambahan alur percakapan untuk menjelaskan dari rekomendasi produk yang diberikan. Chatbot SOVIA saat ini hanya memberikan pilihan untuk mengambil produk yang direkomendasikan. Oleh karena itu, ada penambahan pilihan kepada pengguna untuk meminta chatbot SOVIA menjelaskan produk yang direkomendasikan. Alur percakapan yang ditambahkan adalah alur percakapan penjelasan produk yang direkomendasikan.
3. Kode perbaikan S6 memerlukan perubahan alur percakapan chatbot SOVIA. Kondisi saat ini dari chatbot SOVIA adalah SOVIA menanyakan nama dan jenis kelamin terlebih dahulu kemudian dilanjutkan dengan menanyakan kepemilikan akun. Perubahan yang dilakukan adalah menanyakan kepemilikan akun kemudian dilanjutkan dengan menanyakan keperluan pengguna mengakses SOVIA.

Berdasarkan kode perbaikan tersebut, sebelum melakukan perancangan purwarupa perbaikan dilakukan perancangan alur keseluruhan percakapan perbaikan dari chatbot SOVIA. Alur awal percakapan chatbot SOVIA saat ini setelah mengadopsi perbaikan dapat dilihat pada Gambar 5.17

Gambar 5.17 Alur Awal Percakapan Chatbot SOVIA Setelah Perbaikan

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000038_b629ccd84d1e477436ca76ecd0db1a240e196711b82bc35e5fd232c758abcee4.png)

Hasil perancangan alur awal percakapan chatbot SOVIA yang sudah mengadopsi rekomendasi perbaikan tersebut kemudian disusun rincian dialog chatbot SOVIA. Berdasarkan alur awal percakapan chatbot SOVIA, rincian percakapan chatbot SOVIA dapat dikelompokkan menjadi 4 kelompok yaitu:

1. Rincian percakapan awal chatbot SOVIA yang sesuai dengan alur awal percakapan chatbot SOVIA pada Gambar 5.17 dapat dilihat pada Tabel 5.14
2. Rincian percakapan sesuai alur pembelian pelanggan lama yang ditandai dengan angka 1 pada Gambar 5.17 dapat dilihat pada Lampiran 10
3. Rincian percakapan sesuai alur pembelian pelanggan baru yang ditandai dengan angka 2 pada Gambar 5.17 dapat dilihat pada Lampiran 11
4. Rincian percakapan sesuai alur tanya jawab SOVIA yang ditandai dengan angka 3 pada Gambar 5.17 dapat dilihat pada Lampiran 12

Tabel 5.14 Alur Awal Percakapan

|   No | Pesan                                                                                                                                                 | Input         | Keterangan                                            | Data                |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|---------------------|
|    1 | Hai! Selamat datang di Super You by Sequis Online. 😃                                                                                                 |               |                                                       |                     |
|    1 | Saya Sovia, saya asisten kamu yang akan membantu dan mendampingi seluruh proses pembelian asuransi online kamu pada website Super You                 |               |                                                       |                     |
|    1 | Super You merupakan website dari hasil inovasi PT Asuransi Jiwa Sequis Life untuk menawarkan produk asuransi online terbaru bagi kaum millennial      |               |                                                       |                     |
|    1 | Jangan khawatir. PT Asuransi Jiwa Sequis Life telah terdaftar dan diawasi oleh OJK (Otoritas Jasa Keuangan). Data dan transaksi kamu terjamin aman 🔐 |               |                                                       |                     |
|    1 | Sebelum saya lanjutkan, apakah kamu sudah punya akun pada Sequis Online?                                                                              | Pilihan:      |                                                       |                     |
|    1 | Sebelum saya lanjutkan, apakah kamu sudah punya akun pada Sequis Online?                                                                              | Sudah         | Lanjut ke tahap no 2                                  |                     |
|    1 | Sebelum saya lanjutkan, apakah kamu sudah punya akun pada Sequis Online?                                                                              | Belum         | Lanjut ke tahap no 6                                  |                     |
|    2 | Saya sudah punya akun                                                                                                                                 |               |                                                       |                     |
|    3 | Boleh saya tahu nama lengkap kamu?                                                                                                                    | Text field    |                                                       | Nama pemegang polis |
|    4 | Nama saya Stephanie                                                                                                                                   |               |                                                       |                     |
|    5 | Terima kasih Stephanie. Apa yang bisa saya bantu                                                                                                      | Pilihan:      |                                                       |                     |
|    5 | Anda?                                                                                                                                                 | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Baru |                     |

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000039_bb32a3e6b9099750d4197d877216795d742278c32851174e004bacb764d429cd.png)

|    |                                                                                           | Tanya SOVIA    | Lanjut ke alur percakapan Tanya SOVIA                 |                       |
|----|-------------------------------------------------------------------------------------------|----------------|-------------------------------------------------------|-----------------------|
|  6 | Saya akan bantu cek data kamu di Sequis Online 🗃. Silahkan masukkan username dan password | Text field     |                                                       | Username dan Password |
|  7 | --Pengguna memasukkan username dan password--                                             | Login Berhasil | Lanjut ke tahap 8                                     |                       |
|  7 | --Pengguna memasukkan username dan password--                                             | Login Gagal    | Ulangi tahap 6                                        |                       |
|  8 | Login berhasil. Apa yang bisa saya bantu Stephanie?                                       | Pilihan:       |                                                       |                       |
|  8 | Login berhasil. Apa yang bisa saya bantu Stephanie?                                       | Beli Asuransi  | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |                       |
|  8 | Login berhasil. Apa yang bisa saya bantu Stephanie?                                       | Tanya SOVIA    | Lanjut ke alur percakapan Tanya SOVIA                 |                       |

Keterangan:

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000040_1147a12d48d550b513f39ee51a87a381f4ebfd465161bfb3fb7de5c139d5d6c6.png)

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000041_7e1b9eeee01c8337079ac0627783b8b3b8b0b1912d078493b65b75b11c0068cf.png)

Pesan atau aksi yang disampaikan oleh pengguna Pesan yang disampaikan oleh chatbot SOVIA Teks Contoh data yang diinput pengguna

### 5.8 Perancangan Purwarupa Perbaikan

Pada tahap perancangan purwarupa dilakukan perancangan desain antarmuka sesuai dengan solusi perbaikan yang telah diidentifikasikan. Purwarupa dirancang menggunakan aplikasi Figma untuk menghasilkan purwarupa berupa clickable prototype. Penjelasan untuk setiap solusi perbaikan disampaikan dengan cara membandingkan tampilan chatbot SOVIA saat ini atau as-is screen dengan tampilan chatbot SOVIA setelah mengadaptasi solusi perbaikan atau to-be screen.

Perancangan purwarupa mengikuti perbaikan dari alur percakapan antara SOVIA dan pengguna. Hal ini berdampak pada satu skenario tugas dapat berisi beberapa tampilan sesuai dengan alur percakapan tersebut. Berikut dijelaskan setiap solusi perbaikan dalam setiap skenario tugas.

#### 5.8.1 Skenario Tugas 1

Skenario tugas 1 yaitu melakukan pengisian informasi pribadi. Rekomendasi solusi perbaikan untuk tugas 1 menghasilkan tiga tampilan yang mengalami perbaikan. Tampilan pertama adalah tampilan awal percakapan antara SOVIA dan pengguna. Tampilan kedua adalah tampilan SOVIA menawarkan fitur Tanya SOVIA. Tampilan ketiga adalah tampilan SOVIA menanyakan tanggal lahir dari pengguna. Berikut penjelasan rekomendasi perbaikan untuk setiap tampilan.

##### 1. Tampilan Awal Percakapan antara SOVIA dan Pengguna

Daftar rekomendasi solusi perbaikan pada tampilan awal percakapan SOVIA dapat dilihat pada Tabel 5.15. Beberapa isu yang dihadapi oleh pengguna dari tampilan saat ini pada skenario saat ini adalah pengguna kebingungan saat pertama kali menggunakan chatbot SOVIA dan tidak mendapatkan cukup informasi mengenai SOVIA dan Sequis Online. Hal ini juga didukung dengan kondisi saat ini ketika pengguna langsung ditanyakan mengenai nama dan jenis kelamin tanpa memahami fungsi dan manfaat dari SOVIA. Informasi mengenai asuransi dan produk Sequis Selain itu, pengguna juga membutuhkan jaminan keamanan dari pengisian data yang dilakukan melalui chatbot SOVIA. Isu lain yang dihadapi oleh pengguna adalah fungsi SOVIA yang masih terbatas pada pendampingan proses pembelian asuransi dan belum mampu membantu pengguna dengan memberikan jawaban dari pertanyaan.

Tabel 5.15 Daftar Rekomendasi Perbaikan Tampilan Awal Percakapan SOVIA

| Kode   | Permasalahan Saat Ini                                                                                 | Deskripsi Perbaikan                                                                                                                  | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S5     | Chatbot tidak ada menginformasikan jaminan keamanan terhadap data sensitif yang ditanyakan            | Menambahkan penjelasan mengenai jaminan keamanan serta adanya pengawasan OJK oleh SOVIA setiap setelah menanyakan informasi sensitif | Offer informative feedback                                      |
| S6     | Pertanyaan nama dan jenis kelamin tidak perlu sebelum pengguna ditanyakan sudah punya akun atau belum | Mengubah alur percakapan dengan menanyakan kepemilikan akun terlebih dahulu sebelum bertanya nama dan jenis kelamin                  | Support internal locus of control                               |
| S10    | Tidak ada pengenalan informasi fungsi dan tujuan dari SOVIA maupun Sequis Online diawal               | Menambahkan penjelasan pengenalan mengenai Sequis Online dan SOVIA pada awal chat                                                    | Offer informative feedback                                      |

Tampilan awal percakapan chatbot antara SOVIA dan pengguna saat ini untuk tugas 1 dapat dilihat pada Gambar 5.18. Isu-isu yang dialami pengguna chatbot SOVIA kemudian disusun komponen perbaikan pada beberapa tampilan riwayat chat sesuai yang ditanyakan pada alur percakapan. Tampilan pertama merupakan tampilan awal percakapan yang mengadopsi solusi perbaikan dengan kode S5, S6, dan S10. Tampilan pembukaan chat SOVIA yang telah mengadopsi solusi perbaikan S5, S6 dan S10 dapat dilihat pada Gambar 5.19.

Gambar 5.18 As-Is Screen Tugas 1

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000042_bcfc48c292a5117abb894854c1ce394b3a11dd7992390d67885a6aa9bed16727.png)

Pada Gambar 5.19 rekomendasi perbaikan pada awal percakapan SOVIA dengan menambahkan beberapa informasi untuk pengguna serta mengubah alur percakapan SOVIA. Kode rekomendasi perbaikan S10 menunjukkan penambahan riwayat chat SOVIA kepada pengguna berupa informasi mengenai fungsi SOVIA dan penjelasan singkat mengenai Sequis Online. Hal ini diharapkan dapat membantu pengguna memahami konteks percakapan dan manfaat dari SOVIA. Kode rekomendasi perbaikan S5 menunjukkan adanya penambahan riwayat chat SOVIA berupa jaminan keamanan mengenai data yang diisi melalui chatbot SOVIA. Hal ini dapat membantu meningkatkan kepercayaan pengguna terhadap SOVIA. Kode solusi perbaikan S6 menunjukkan perubahan alur percakapan SOVIA yang sebelumnya menanyakan nama dan jenis kelamin terlebih dahulu kemudian berubah menjadi menanyakan kepemilikan akun terlebih dahulu.

Gambar 5.19 To-Be Screen Awal Percakapan Chatbot SOVIA

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000043_100ec862248683fec1ae7352c00170a5f5cf6e31c8db27708866e990f3807b25.png)

##### 2. Tampilan Fitur Tanya SOVIA

Tampilan kedua dari skenario tugas pertama yang mengadopsi solusi perbaikan adalah tampilan chat SOVIA yang memberikan opsi fitur Tanya SOVIA. Tampilan ini dirancang untuk mengadopsi solusi perbaikan dengan kode S1 dan S3 yang dapat dilihat pada Tabel 5.16.

Tabel 5.16 Daftar Rekomendasi Perbaikan Fitur Tanya SOVIA

| Kode   | Permasalahan Saat Ini                                                                       | Deskripsi Perbaikan                                                                                                                                                                | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S1     | Tombol Tanya SOVIA tidak berfungsi dan diharapkan memberikan fitur tanya jawab kepada SOVIA | Membuat tampilan SOVIA yang memungkinkan pengguna bertanya kepada SOVIA dengan memanfaatkan informasi pada FAQ sehingga pengguna dapat memilih kategori pertanyaan berdasarkan FAQ | Support internal locus of control                               |

|    | seperti kepada customer service                                                                              |                                                                                                                                                                                                                                    |                             |
|----|--------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| S3 | Tidak ada informasi mengenai asuransi dan istilah asuransi (seperti tertanggung, ahli waris, dan lain- lain) | Menambahkan pilihan untuk memberikan penjelasan mengenai istilah asuransi saat chatbot sedang membicarakan istilah tersebut. Serta membuat penjelasan untuk setiap istilah asuransi ketika pengguna memilih untuk butuh penjelasan | Cater to universalizability |

Tampilan fitur Tanya SOVIA dirancang untuk mengakomodasi isu tidak adanya fungsi bertanya pada SOVIA. Isu ini ditanyakan oleh beberapa responden usability testing maupun responden kuesioner. Beberapa pengguna menghadapi chatbot SOVIA yang berjalan saat ini terlalu fokus untuk membantu proses pembelian asuransi namun pengguna merasa ada kebutuhan yang belum diselesaikan oleh SOVIA yaitu fungsi customer service. Oleh karena itu, fitur ini dirancang sebagai tahap awal penyelesaian dari pertanyaan pengguna dengan memanfaatkan konten yang tersedia dari fitur FAQ. Konten yang ada pada fitur FAQ disusun agar dapat diakses oleh pengguna melalui chatbot SOVIA. Selain itu, fitur ini juga memungkinkan membuat janji untuk dihubungi oleh tim customer service Super You jika pengguna merasa pertanyaan tidak dapat diselesaikan dari konten FAQ. Tampilan saat ini dari fitur Tanya SOVIA belum tersedia pada chatbot SOVIA. Oleh karena itu fitur Tanya SOVIA dirancang ditanyakan setelah pertanyaan kepemilikan akun pada alur awal percakapan SOVIA. Tampilan chatbot SOVIA yang telah mengadopsi solusi perbaikan fitur Tanya SOVIA dapat dilihat pada Gambar 5.20.

Gambar 5.20 To-Be Screen Fitur Tanya SOVIA

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000044_5e25a878783b90332b41b927ca2fdc08d0b25d20bd18ca2d83693d76a3fe9cbd.png)

##### 3. Tampilan Pertanyaan Tanggal Lahir SOVIA

Salah satu pertanyaan yang ditanyakan pada skenario tugas 1 adalah pertanyaan mengenai tanggal lahir dari tertanggung. Tampilan saat ini dari chatbot SOVIA saat menanyakan tanggal lahir memunculkan kesulitan bagi beberapa responden. Responden merasa pengisian tanggal lahir membutuhkan beberapa klik terutama jika dalam proses pembelian asuransi bagi orang tua yang membutuhkan klik yang lebih banyak saat pemilihan tahun lahir. Selain itu, ada informasi berupa batasan usia masuk tertanggung yang tidak terlihat karena berada pada posisi di bawah text field. Oleh karena itu rekomendasi perbaikan disusun untuk mengatasi isu-isu tersebut dan dapat dilihat pada Tabel 5.17.

Tabel 5.17 Daftar Rekomendasi Perbaikan Tampilan Pertanyaan Tanggal Lahir

| Kode   | Permasalahan Saat Ini                                                                                             | Deskripsi Perbaikan                                           | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|-----------------------------------------------------------------|
| S16    | Pemilihan tahun lahir harus memilih tahun lebih dari 3 kali klik                                                  | Mengubah tampilan tahun lahir dalam bentuk list               | Support internal locus of control                               |
| S22    | Saat pengisian tanggal lahir muncul pesan: "Informasi usia masuk mulai usia 6-65 tahun" yang tidak terlihat jelas | Memunculkan pesan validasi usia masuk pada riwayat chat SOVIA | Prevent Error / Offer simple error handling                     |

Tampilan kondisi saat ini chatbot SOVIA saat menanyakan tanggal lahir dapat dilihat pada Gambar 5.21 dan Gambar 5.22. Pada Gambar 5.21 terlihat posisi informasi mengenai batasan usia masuk tertanggung dan berwarna putih. Beberapa pengguna tidak menyadari informasi ini dan fokus untuk segera mengisi tanggal lahir. Gambar 5.22 menunjukkan fitur date picker yang digunakan untuk pengisian tanggal lahir. Pengguna membutuhkan klik hingga enam kali untuk mendapatkan tahun lahir 1990 dan lebih banyak lagi untuk memilih tahun lahir yang lebih lama.

Gambar 5.21 As-is Screen Pertanyaan Tanggal Lahir

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000045_4c176a440e070c3bd1721a6ce2033fff0f6f19a955408e12e05c3cfd9d108fa7.png)

Gambar 5.22 As-is Screen Pengisian Tanggal Lahir

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000046_a66109f7b202e92a348d037ee4bf962c69892107dec352a9d589f27d249107bd.png)

Gambar 5.23 To-Be Screen Pengisian Tanggal Lahir

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000047_03c8110bbe1fa5a8954978bd633967f7d4b5efcbea64d08d0446c0a726f90b6b.png)

Hasil perancangan purwarupa yang sesuai dengan rekomendasi perbaikan dapat dilihat pada Gambar 5.23. Rekomendasi perbaikan dengan kode S16 menunjukkan perbaikan format pengisian tanggal lahir yang menggunakan dropdown list untuk memudahkan pengguna mendapatkan tahun lahir yang diinginkan. Rekomendasi perbaikan dengan kode S22 menunjukkan adanya perubahan tampilan mengenai informasi batasan usia masuk tertanggung untuk produk asuransi tersebut.

#### 5.8.2 Skenario Tugas 2

Skenario tugas 2 adalah melakukan pengisian informasi kebutuhan produk asuransi. Pada tugas ini, pengguna diminta mengisi informasi terkait tertanggung atau pihak yang didaftarkan pada perlindungan asuransi. Isu yang dihadapi pada skenario tugas ini adalah pengguna kesulitan memilih tujuan pertanggungan asuransi. Daftar rekomendasi perbaikan yang dirancang dapat dilihat pada Tabel 5.18.

Tabel 5.18 Daftar Rekomendasi Perbaikan Skenario Tugas 2

| Kode   | Permasalahan Saat Ini                                                                                                                  | Deskripsi Perbaikan                                                                                                      | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S17    | Pilihan yang disediakan memerlukan effort untuk menggeser (seperti pilihan jumlah pengeluaran, jenis tertanggung dan jenis ahli waris) | Memunculkan pilihan pada layar chat sehingga tidak memerlukan effort menggeser pada pilihan tujuan perlindungan asuransi | Reduce short-term memory load                                   |

Tampilan saat ini dari pengisian tujuan perlindungan asuransi dapat dilihat pada Gambar 5.24. Tampilan tersebut menunjukkan adanya panah untuk menggeser yang berada tepat di atas salah satu opsi. Hal ini berdampak pengguna harus menggeser dan memilih opsi tersebut. Rekomendasi perbaikan dengan kode S17 yang dirancang adalah menampilkan opsi pada riwayat chat sehingga seluruh opsi yang diberikan dapat dengan mudah diakses oleh pengguna. Tampilan purwarupa yang telah mengadopsi perbaikan tersebut dapat dilihat pada Gambar 5.25.

Gambar 5.24 As-Is Screen Pengisian Tujuan Perlindungan Asuransi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000048_59b9ee2a1dc16777959d6fa589881a70df364ebd2ab38296e0edca9cc472af48.png)

Gambar 5.25 To-Be Screen Pengisian Tujuan Perlindungan Asuransi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000049_a5be7c7369433d8c617eefb59189611540a735bbd241d1f5b8b37a7ae6f80bf0.png)

#### 5.8.3 Skenario Tugas 3 dan 9

Skenario tugas 3 dan 9 bertujuan untuk mengecek manfaat dan pertanggungan produk asuransi. Skenario tugas 3 dijalankan oleh pengguna baru atau pengguna yang belum memiliki akun pada Sequis Online sedangkan skenario tugas 9 dijalankan oleh pengguna lama yang telah memiliki akun. Isu yang dihadapi responden saat menjalankan skenario tugas dan 9 terkait hasil rekomendasi produk asuransi yang diberikan tidak memberikan informasi yang cukup bagi pengguna. Daftar solusi rekomendasi perbaikan dari skenario tugas 3 dan 9 dapat dilihat pada Tabel 5.19.

Tabel 5.19 Daftar Rekomendasi Perbaikan Skenario Tugas 3 dan 9

| Kode   | Permasalahan Saat Ini                                                             | Deskripsi Perbaikan                                | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-----------------------------------------------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------|
| S9     | Tidak ada informasi durasi pembayaran dari harga yang muncul (apakah bulanan atau | Menambahkan informasi keterangan durasi pembayaran | Support internal locus of control                               |

| Kode   | Permasalahan Saat Ini                                                                                 | Deskripsi Perbaikan                                                                                                                                      | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
|        | sekali bayar) dari produk yang direkomendasikan                                                       |                                                                                                                                                          |                                                                 |
| S18    | Link ringkasan produk tidak terllihat seperti link                                                    | Menambahkan logo pdf dengan warna merah serta mengubah tampilan link menjadi lebih tebal                                                                 | Reduce short-term memory load                                   |
| S19    | Pilihan produk tambahan (Super Motor Protection/Super Holiday Protection) tidak terlihat bisa dipilih | Mengubah warna checkbox dari suplemen dari abu-abu menjadi hitam agar terlihat lebih bisa dipilih. Dengan tampilan yang terbuka saat muncul pertama kali | Strive for consistency                                          |

Tampilan saat ini dari hasil rekomendasi produk asuransi yang diberikan oleh SOVIA dapat dilihat pada Gambar 5.26. Tampilan tersebut menunjukkan tidak ada informasi durasi pembayaran dari biaya premi yang dimunculkan. Selain itu, beberapa responden usability testing tidak menyadari adanya tautan dokumen ringkasan produk karena tampilan tautan menggunakan warna yang buram sehingga tidak dikenali sebagai tautan. Isu lain yang dihadapi adalah pengguna tidak menyadari adanya manfaat tambahan yang dapat dipilih oleh pengguna. Hal ini disebabkan karena manfaat tambahan yang terdiri dari Super Motor Protection dan Super Holiday Protection muncul dengan tampilan abu-abu yang dipahami pengguna dalam bentuk tidak dapat diklik.

Gambar 5.26 As-Is Screen Rekomendasi Produk Asuransi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000050_ee4647a372a91c1b1a3c934a56aa617c91dbe34ab424e7fffc1137a0c22ba917.png)

Gambar 5.27 To-Be Screen Rekomendasi Produk Asuransi

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000051_1adcf223078724a73a03de19052ae9595693bd7d8b2318ae7574b6731e23cbc0.png)

Rekomendasi perbaikan kemudian dirancang untuk mengatasi isu-isu yang dihadapi oleh pengguna. Rekomendasi perbaikan dengan kode S9 menunjukkan penambahan teks durasi pembayaran untuk harga yang dimunculkan. Rekomendasi perbaikan dengan kode S19 mengubah tampilan agar dapat memudahkan pengguna mengenali bahwa opsi tersebut dapat dipilih. Perubahan tampilan dengan menampilkan pilihan dengan warna teks yang lebih gelap dan membuat tampilan manfaat tambahan terbuka. Sementara itu, rekomendasi perbaikan dengan kode S18 menunjukkan perbaikan berupa penggunaan warna teks hitam dan mengganti ikon pdf yang digunakan dengan ikon yang lebih mudah dikenali oleh pengguna. Tampilan rekomendasi produk yang sudah mengadaptasi rekomendasi solusi perbaikan dapat dilihat Gambar 5.27.

#### 5.8.4 Skenario Tugas 4 dan 10

Skenario tugas 4 dan 10 bertujuan untuk memilih salah satu produk asuransi. Tugas 4 merupakan skenario yang dijalankan oleh pengguna baru dan tugas 10 adalah skenario untuk pengguna lama. Perancangan purwarupa untuk solusi perbaikan dari isu-isu yang dihadapi pada skenario tugas 4 dan 10 menghasilkan dua tampilan. Pembagian tampilan ini untuk menunjukkan alur percakapan yang berbeda yang dipilih oleh pengguna. Tampilan pertama yang mengakomodasi isu-isu terkait kebutuhan penjelasan hasil rekomendasi produk asuransi. Sementara itu, tampilan kedua merupakan tampilan untuk pilihan Rekomendasikan Produk Lain yang dipilih pengguna.

1. Tampilan Penjelasan Hasil Rekomendasi Produk Asuransi

Tampilan fitur penjelasan hasil rekomendasi produk asuransi berasal dari isu pengguna yang sulit memahami rekomendasi produk yang diberikan. Selain itu, pengguna juga merasa terlalu diarahkan oleh chatbot SOVIA untuk memilih salah satu produk asuransi. Hasil usability testing menunjukkan adanya pengguna yang membutuhkan opsi untuk tidak mengambil atau membeli produk tersebut. Daftar rekomendasi perbaikan untuk isu-isu tersebut dapat dilihat pada Tabel 5.20.

Tabel 5.20 Daftar Rekomendasi Perbaikan Penjelasan Hasil Rekomendasi Tampilan saat ini dari chatbot SOVIA untuk hasil rekomendasi produk asuransi dapat dilihat pada Gambar 5.28. Pada tampilan tersebut terlihat tidak ada pilihan penjelasan dari rekomendasi produk yang diberikan. Selain itu, pilihan untuk tidak mengambil atau membeli produk yang direkomendasikan juga tidak tersedia.

| Kode   | Permasalahan Saat Ini                                                                                                                                                       | Deskripsi Perbaikan                                                                                                                                                                         | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S4     | Tidak ada penjelasan mengenai produk yang direkomendasikan (masa pertanggungan, jenis produk asuransi, cakupan usia)                                                        | Menambahkan pilihan untuk memberikan penjelasan dari produk yang direkomendasikan. Serta menyiapkan kalimat penjelasan dari rekomendasi produk jika pengguna memilih butuh untuk dijelaskan | Cater to universalizability                                     |
| S25    | Chatbot hanya memberikan opsi 'Mau' pada pertanyaan: "Kamu mau mengambil produk ini?". Tidak ada disediakan opsi untuk mencari produk lain dan ditanyakan pertimbangan lain | Menambahkan pilihan "Tidak Sekarang" pada hasil rekomendasi yang diberikan.                                                                                                                 | Permit easy reversal of actions                                 |

Gambar 5.28 As-Is Screen Pilihan Aksi Rekomendasi Produk

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000052_7f6def046067cf1e4c2ccf3dd458d430255aafd281093c59900f8a9d09f1455a.png)

Gambar 5.29 To-Be Screen Pilihan Aksi Rekomendasi dan Penjelasan Produk

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000053_41efb37885fdaabf9453ce13e8a10a477bd45f6369a4a6c9b04fec9b65b2ffd3.png)

Hasil perancangan purwarupa yang telah mengadaptasi rekomendasi perbaikan dapat dilihat pada Gambar 5.29. Rekomendasi perbaikan dengan kode S4 mengacu pada adanya tambahan opsi Jelaskan Produk Ini dan juga tampilan penjelasan yang diberikan oleh SOVIA setelah pengguna memilih opsi tersebut. Rekomendasi perbaikan dengan kode S25 mengacu pada adanya tambahan opsi Tidak Sekarang. Opsi ini akan mengarahkan SOVIA untuk menyimpan seluruh data yang telah diinput oleh pengguna dan menyimpan hasil rekomendasi yang telah diberikan agar dapat diakses oleh oleh pengguna.

##### 2. Tampilan Pilihan Rekomendasikan Produk Lain

Salah satu isu yang dihadapi pengguna dari skenario tugas 4 dan 10 adalah kebingungan dari hasil pilihan Rekomendasikan Produk Lain. Beberapa responden tidak menyadari perbedaan antara sebelum dan sesudah opsi ini dipilih. Responden lain menyadari adanya perbedaan dari opsi yang diberikan namun kesulitan untuk membandingkan dua hasil tersebut. Rekomendasi perbaikan purwarupa untuk isu ini dapat dilihat pada Tabel 5.21

Tabel 5.21 Daftar Rekomendasi Perbaikan dari Opsi Rekomendasikan Produk Lain

| Kode   | Permasahalahan Saat Ini                                             | Deskripsi Perbaikan                                                                                                                | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|---------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S12    | Fitur Rekomendasi Produk Lain tidak menampilkan produk yang berbeda | Mengubah tampilan chat dengan memunculkan rekomendasi produk yang baru pada chat yang berbeda dengan rekomendasi produk sebelumnya | Permit easy reversal of actions                                 |

Tampilan saat ini chatbot SOVIA sebelum opsi Rekomendasikan Produk Lain dipilih dapat dilihat pada Gambar 5.30. Pada tampilan tersebut terlihat bahwa produk yang direkomendasikan oleh SOVIA adalah Super Safe Protection Gold Plan dengan harga Rp 181.500. Tampilan saat ini chatbot SOVIA setelah opsi Rekomendasikan Produk Lain dipilih dapat dilihat pada Gambar 5.31. Setelah opsi tersebut dipilih, SOVIA memberikan rekomendasi produk yang berbeda yaitu Super Safe Protection Bronze Plan dengan harga Rp 67.000. Hal ini yang menyulitkan pengguna karena saat ini chatbot SOVIA tidak menampilkan rekomendasi produk pada riwayat percakapan.

Gambar 5.30 As-Is Screen Sebelum Pemilihan Opsi Rekomendasikan Produk Lain

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000054_15556fd0d2409ced91930fe5e1b9a661550f5a2cd2ab092c1c61d123615bf4f6.png)

Gambar 5.31 As-Is Screen Setelah Pemilihan Opsi Rekomendasikan Produk Lain

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000055_29099c0cf6905f246ba3aaf47fcc8843fd35af717b4c4c5eef050a9bd38f7e86.png)

Gambar 5.32 To-Be Screen Pemilihan Opsi Rekomendasikan Produk Lain

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000056_6ef5d2b1712f5885a7625eceac115a6e83073e348e331a0283b81b1240ec458a.png)

Tampilan purwarupa yang telah mengadopsi rekomendasi perbaikan setelah pemilihan opsi Rekomendasikan Produk Lain dapat dilihat pada Gambar 5.32. Tampilan tersebut menunjukkan rekomendasi produk baru ditampilkan pada riwayat percakapan yang berbeda. Pengguna dapat dengan mudah membandingkan produk rekomendasi yang terbaru dengan produk yang direkomendasikan sebelumnya.

#### 5.8.5 Skenario Tugas 5

Skenario tugas 5 bertujuan untuk mengisi informasi tambahan tertanggung. Pada tugas ini, isu yang diidentifikasi adalah kebingungan yang dihadapi pengguna saat pengisian alamat. Daftar rekomendasi perbaikan terkait isu pengisian alamat dapat dilihat pada Tabel 5.22

Tabel 5.22 Daftar Rekomendasi Perbaikan Pengisian Alamat

| Kode   | Permasalahan Saat Ini                                                                                           | Deskripsi Perbaikan                                                                       | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S11    | Informasi "Alamat akan digunakan untuk pengiriman polis" tidak terbaca.                                         | Pesan kegunaan informasi alamat dimunculkan pada riwayat chat SOVIA                       | Support internal locus of control                               |
| S15    | Setelah memilih Lanjutkan pada pop-up pengisian alamat, chat tidak langsung terkirim dan harus diklik Send lagi | Mengubah teks tombol menjadi "Submit" sehingga alamat akan langsung tersubmit dari pop-up | Reduce short-term memory load                                   |

Gambar 5.33 merupakan tampilan pop-up pengisian alamat yang terdiri dari beberapa data yaitu alamat, kota, kode pos, kecamatan, dan kelurahan. Pada gambar tersebut label pada tombol adalah Lanjutkan. Beberapa responden usability testing mengira setelah mengisi semua data kemudian menekan tombol Lanjutkan, data yang telah diisi akan langsung terkirim pada riwayat percakapan.

Gambar 5.33 As-Is Screen Pengisian Alamat

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000057_3b42e723338f3d9a73a446fe1a7235889611b55b8f3ede334c846100b98da0e6.png)

Pada Gambar 5.34 terlihat setelah pengguna menekan tombol Lanjutkan. Informasi alamat yang telah diisi tidak langsung terkirim pada riwayat chat dan pengguna perlu menekan tombol kirim untuk mengirim chat. Selain itu, Pada Gambar 5.34 juga terlihat ada informasi mengenai kegunaan dari data alamat namun ditampilkan di bawah text field dengan warna putih yang tidak terbaca oleh pengguna.

Gambar 5.34 As-Is Screen Setelah Melanjutkan Pengisian Alamat

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000058_52bc42fdcffdec5fda0e92565c8e40effa7c701fd97e530f666c9a6e91aa34d7.png)

Gambar 5.35 To-Be Screen Pengisian Alamat

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000059_364aa0a86d460dc1734f5e0c92de20dec08bdf761783cc9a6eae968996d2ebd8.png)

Tampilan pengisian alamat yang telah mengadopsi rekomendasi perbaikan dapat dilihat pada Gambar 5.35. Rekomendasi perbaikan dengan kode S11 menunjukkan perubahan informasi mengenai kegunaan data alamat ke dalam riwayat percakapan. Rekomendasi perbaikan dengan kode S15 menunjukkan perubahan label pada tombol pengisian alamat. Selain perbaikan dari sisi tampilan, perbaikan dari sisi fungsional juga perlu ditambahkan kepada tim pengembang Super You. Fungsi pengiriman data alamat setelah klik tombol Submit agar langsung tersimpan dan masuk ke dalam riwayat percakapan.

#### 5.8.6 Skenario Tugas 6 dan 11

Skenario tugas 6 dan 11 bertujuan untuk mengisi informasi ahli waris. Tugas 6 merupakan skenario yang dijalankan oleh pengguna baru dan tugas 11 adalah skenario untuk pengguna lama. Salah satu pertanyaan pada tugas pengisian informasi ahli waris adalah pengisian nomor KTP. Isu-isu yang dihadapi pengguna pada tugas 6 dan 11 berupa kebingungan saat pengisian nomor KTP. Daftar rekomendasi perbaikan pada proses pengisian nomor KTP dapat dilihat pada Tabel 5.23.

Tabel 5.23 Daftar Rekomendasi Perbaikan Pengisian Nomor KTP

| Kode   | Permasalahan Saat Ini                                                                                                                                  | Deskripsi Perbaikan                                                                                                                                                                   | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S7     | Informasi "untuk tertanggung dibawah 17 tahun mohon memasukkan NIK" membingungkan dan tidak sesuai padahal telah mengisi tanggal lahir diatas 17 tahun | Mengubah tampilan chat menjadi dua chat terpisah yaitu: Chat 1: Mohon isi no. KTP Chat 2: Jika tertanggung belum memiliki KTP atau berusia dibawah 17 tahun, silahkan isi no NIK pada | Reduce short-term memory load                                   |
| S21    | Pesan validasi KTP harus 16 digit hanya muncul sesaat dan hampir tidak terlihat                                                                        | KK Memunculkan pesan validasi KTP pada riwayat chat SOVIA                                                                                                                             | Prevent Error / Offer simple error handling                     |
| S24    | Pesan validasi: NIK harus diantara 16 dan 16 digit membingungkan                                                                                       | Mengubah pesan validasi menjadi: "No. KTP harus 16 digit"                                                                                                                             | Prevent Error / Offer simple error handling                     |

Tampilan saat ini chatbot SOVIA untuk pengisian nomor KTP dapat dilihat pada Gambar 5.36. Pada gambar tersebut terlihat chat dari SOVIA yang dinilai membingungkan oleh pengguna. Responden usability bingung data apa yang harus diisi antara nomor kartu keluarga (KK) atau nomor KTP. Gambar 5.37 juga menunjukkan pesan validasi dari nomor KTP yang dimasukkan oleh pengguna. Pesan validasi tersebut hanya muncul beberapa detik kemudian chatbot SOVIA meminta pengguna untuk mengisi ulang nomor KTP.

Gambar 5.36 As-Is Screen Pengisian Nomor KTP

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000060_64390e049a1ec9e60f154f157c97bd2fb989b3fe7709ab4c36596165895b4555.png)

Gambar 5.37 As-Is Screen Pesan Validasi Nomor KTP

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000061_dfca072d724f5e71d23689acb409fb97604e3b7896059b9f4b665a7739bea577.png)

Gambar 5.38 To-Be Screen Pengisian Nomor KTP

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000062_24b10fb512c65ef36d4c21b0d6271db5ea020b4af43713366c6708308efbe1ad.png)

Berdasarkan isu-isu yang diidentifikasikan saat pengisian nomor KTP, kemudian dirancang purwarupa yang mengadaptasi rekomendasi perbaikan yang diberikan. Hasil perancangan purwarupa setelah mengadaptasi rekomendasi perbaikan dapat dilihat pada Gambar 5.38. Rekomendasi perbaikan dengan kode S7 perubahan isi chat mengenai pengisian nomor KTP. Selain itu, pesan validasi yang membingungkan dan tidak terlihat pengguna kemudian diperbaiki dengan mengubah pesan validasi yang lebih mudah dimengerti pada kode solusi S21 dan menampilkan pesan validasi pada riwayat chat pada kode solusi S24.

#### 5.8.7 Skenario Tugas 7

Skenario tugas 7 yaitu login ke dalam sistem Sequis Online. Isu yang ditemukan pada skenario tugas ini adalah pengguna bingung setelah berhasil login. Hal ini disebabkan oleh riwayat percakapan sebelum login yang tidak dimunculkan setelah pengguna berhasil login. Rekomendasi perbaikan untuk isu ini dapat dilihat pada Tabel 5.24.

Tabel 5.24 Rekomendasi Perbaikan Riwayat Percakapan Setelah Login

| Kode   | Permasalahan Saat Ini                      | Deskripsi Perbaikan                                                    | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|--------------------------------------------|------------------------------------------------------------------------|-----------------------------------------------------------------|
| S14    | History chat hilang setelah berhasil login | Mengubah tampilan dengan tetap menampilkan chat setelah berhasil login | Reduce short-term memory load                                   |

Gambar 5.39 menunjukkan tampilan saat ini dari chatbot SOVIA ketika pengguna belum login. Pada gambar tersebut terlihat terdapat riwayat percakapan yang ada antara pengguna dan SOVIA sebelum pengguna login. Perbandingan dengan tampilan saat ini dari chatbot SOVIA

setelah pengguna login dapat dilihat pada Gambar 5.40. Pada gambar tersebut terlihat bahwa riwayat percakapan dimulai dari awal lagi dan riwayat percakapan sebelumnya hilang.

Gambar 5.39 As-Is Screen Sebelum Login

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000063_7fdc206140dd6fe49c663740aced7f7f9d1c40c476cad6a026532746ea4cafed.png)

Gambar 5.40 As-Is Screen Setelah Login

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000064_b05b3b769ea555127d2576cbf3cf6662ac2845297401c1b8ba194edb42f299e5.png)

Gambar 5.41 To-Be Screen Sebelum dan Setelah Login

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000065_690a47eb1ebe0b9a3f2e0f7552e0706abdf492c59400ff0ea1919c3ffd70f56e.png)

Tampilan riwayat percakapan chatbot SOVIA setelah berhasil login yang telah mengadopsi rekomendasi perbaikan dapat dilihat pada Gambar 5.41. Rekomendasi perbaikan dengan kode S14 menunjukkan riwayat percakapan dari sebelum hingga sesudah login. Status login berhasil juga ditambahkan untuk menunjukkan adanya perbedaan dari proses sebelum dan setelah login.

#### 5.8.8 Skenario Tugas 12 dan 13

Skenario tugas 12 bertujuan untuk melakukan verifikasi data sedangkan skenario tugas 13 untuk melakukan pembayaran. Dua skenario ini digabungkan karena tampilan untuk dua skenario ini menggunakan satu tampilan. Skenario tugas 12 fokus untuk melakukan pengecekan dari seluruh data yang telah dimasukkan selama proses percakapan dengan SOVIA. Selain itu, tujuan dari skenario tugas 12 adalah pengguna dapat mengisi persetujuan dari syarat dan ketentuan pembelian asuransi. Skenario tugas 13 fokus untuk memilih metode pembayaran dan memahami informasi pembayaran yang disediakan. Oleh karena itu, isu-isu yang dihadapi pengguna terkait proses pengecekan data, menyetujui syarat dan ketentuan, serta informasi metode pembayaran. Daftar rekomendasi perbaikan untuk skenario tugas 12 dan 13 dapat dilihat pada Tabel 5.25.

Tabel 5.25 Daftar Rekomendasi Perbaikan Skenario Tugas 12 dan 13

| Kode   | Permasalahan Saat Ini                                                                                                                                                                                                                           | Deskripsi Perbaikan                                                                                                           | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| S2     | Judul "Informasi Produk" pada halaman Verfikasi Pesanan terlihat seperti textfield dan dikira dapat diketik                                                                                                                                     | Mengubah warna font judul pada halaman verifikasi produk menjadi lebih bold dan mengubah ukuran font menjadi yang lebih besar | Strive for consistency                                          |
| S8     | Pada halaman verifikasi, tidak ada perintah diatas checkbox yang menandakan checkbox bisa dipilih dan tampilannya abu-abu tidak terlihat bisa dipilih                                                                                           | Menambahkan kalimat: "Silahkan centang pernyataan-pernyataan dibawah ini:"                                                    | Support internal locus of control                               |
| S13    | Posisi checklist diatas syarat dan ketentuan yang membingungkan karena dicek dulu tanpa baca isi syarat dan ketentuan                                                                                                                           | Mengubah posisi syarat ketentuan ke bagian atas dan checkbox ke bagian bawah                                                  | Reduce short-term memory load                                   |
| S20    | Checklist verifikasi terlalu banyak dan tampilan dalam radio button yang dikira hanya pilih salah satu. Tampilan checkbox untuk metode pembayaran menggunakan input type yang sama dengan checkbox verifikasi namun hanya bisa milih salah satu | Mengubah elemen menjadi radio button pada pilihan metode pembayaran dan checkbox pada pilihan verifikasi                      | Strive for consistency                                          |

| Kode   | Permasalahan Saat Ini                                                                      | Deskripsi Perbaikan                                             | Komponen Shneiderman's Eight Golden Rules of Interface Design   |
|--------|--------------------------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------|
| S23    | Font pada checklist verifikasi terlalu kecil dan berbeda dengan ukuran font data yang lain | Mengubah ukuran font pada checklist verifikasi yang lebih besar | Strive for consistency                                          |

Tampilan saat ini dari halaman verifikasi data dan pembayaran dapat dilihat pada Gambar 5.42. Hasil usability testing menunjukkan ketika pengguna melakukan verifikasi, adanya kecenderungan untuk menekan judul dari setiap bagian seperti menekan label Informasi Produk, Informasi Tertanggung dan Informasi Ahli Waris. Pengguna mengira judul tersebut merupakan text field yang dapat diketik atau diubah. Pengguna juga kebingungan dengan checklist yang harus diisi karena kalimat di atas checklist tidak berhubungan dengan checklist. Selain itu, pengguna juga bingung karena harus mengisi checklist terlebih dahulu dan bukan membaca informasi syarat dan ketentuan yang muncul di bagian bawah checklist.

Gambar 5.42 As-Is Screen Verifikasi dan Pembayaran

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000066_8ab2884cb902a9f1341f6533b60fedbe047213093354ebc34771e5cc78875673.png)

Saat pengguna memilih metode pembayaran, beberapa responden usability testing juga menunjukkan kebingungan dari tampilan checklist syarat dan ketentuan dan checklist metode pembayaran menggunakan format tampilan yang sama. Responden menyatakan bahwa checklist syarat ketentuan dapat dipilih lebih dari satu pilihan sedangkan checklist metode pembayaran hanya dapat memilih salah satu pilihan.

Gambar 5.43 To-Be Screen Verifikasi dan Pembayaran

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000067_6afd4ce10a33480600b074737bf7ed0f62e360607f637386eba6c54758ca4f5c.png)

Isu-isu yang telah diidentifikasikan diatasi dengan rekomendasi perbaikan yang diadaptasi pada Gambar 5.43. Rekomendasi perbaikan dengan kode S2 menunjukkan peningkatan keterangan warna teks dan garis di bawah teks juga dihapus untuk menghilangkan kesan judul tersebut dapat diubah. Kode perbaikan dengan kode S8 menunjukkan adanya penambahan kalimat perintah di atas checklist untuk mencentang syarat dan ketentuan. Rekomendasi perbaikan dengan kode S13 menunjukkan perubahan posisi dari informasi syarat dan ketentuan yang sebelumnya di bawah checklist menjadi di atas checklist. Hal ini dimaksudkan agar pengguna membaca isi syarat dan ketentuan terlebih dahulu kemudian menyetujui checklist yang tersedia. Rekomendasi perbaikan dengan kode S20 menunjukkan perubahan format tampilan dari checklist metode pembayaran yang sebelumnya menggunakan format tampilan yang sama dengan checklist syarat dan ketentuan kemudian berubah menjadi tampilan radio button. Rekomendasi perbaikan dengan kode S23 menunjukkan penambahan ukuran teks yang digunakan pada checklist syarat dan ketentuan.

### 5.9 Evaluasi Purwarupa Perbaikan

Hasil perancangan purwarupa perbaikan disusun dalam bentuk clickable-prototype yang dikembangkan menggunakan tools Figma. Selanjutnya prototype tersebut diuji kembali ke 16 orang responden usability testing. Evaluasi purwarupa perbaikan dilakukan dengan melakukan wawancara kontekstual untuk menilai pemahaman dan pendapat pengguna dari purwarupa perbaikan menggunakan skenario tugas yang telah disusun. Setelah wawancara kontekstual, responden mengisi kuesioner daring yang terdiri dari User Experience Questionnaire (UEQ) dan Chatbot Usability Questionnaire (CUQ).

Tabel 5.26 Perbandingan Mean Score dari UEQ

| Skala      | As-Is Mean Score   | To-Be Mean Score   |
|------------|--------------------|--------------------|
| Daya tarik | 1,13               | 1,86               |
| Kejelasan  | 1,23               | 1,92               |
| Efisiensi  | 1,03               | 1,77               |
| Ketepatan  | 0,84               | 1,63               |
| Stimulasi  | 1,00               | 1,34               |
| Kebaruan   | 0,72               | 1.22               |

Hasil pengolahan data UEQ dari evaluasi purwarupa perbaikan dapat dilihat pada Tabel 5.26. Kolom to-be mean score menunjukkan skor UEQ yang dihitung dari data evaluasi purwarupa perbaikan. Sementara itu, skor chatbot SOVIA sebelum mengadopsi perbaikan dapat dilihat pada kolom as-is mean score pada Tabel 5.26. Peningkatan skor yang dihasilkan setelah mengadopsi solusi perbaikan purwarupa terlihat pada semua skala penilaian UEQ. Berdasarkan data dari 16 responden usability testing, purwarupa perbaikan menghasilkan impresi positif dengan mean score untuk setiap skala &gt; 1. Selain itu, skor tertinggi dihasilkan pada skala kejelasan dengan skor 1,92 sedangkan skor dengan peningkatan yang paling tinggi dihasilkan pada skala ketepatan dengan peningkatan skor hingga 0,79.

Gambar 5.44 Grafik Benchmark Mean Score UEQ untuk Purwarupa Perbaikan

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000068_a55ad39e12a1a7adf37fc63a5a735127c9007bf7c0d7075d02ac37d83b72d7a5.png)

Mean score UEQ yang diperoleh dari hasil evaluasi purwarupa perbaikan kemudian dibandingkan dengan seluruh data set benchmark UEQ. Grafik skor UEQ dari purwarupa perbaikan dapat dilihat pada Gambar 5.44. Mean score yang diperoleh dari purwarupa chatbot SOVIA telah meningkat dengan skala daya tarik tergolong sangat baik atau excellent, skala kejelasan, efisiensi, ketepatan, dan kebaruan tergolong baik atau good, dan skala stimulasi tergolong di atas rata-rata atau above average. Secara keseluruhan, hasil ini menunjukkan peningkatan mean score serta tidak ada skala UEQ yang tergolong di bawah rata-rata atau below average dan buruk atau bad.

Tabel 5.27 Rincian Skor CUQ dari Purwarupa Perbaikan

| Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   | Responden (Rx)   | Skor CUQ   |
|------------------|------------|------------------|------------|------------------|------------|------------------|------------|
| R1               | 87,5       | R5               | 87,5       | R9               | 76,6       | R13              | 76,6       |
| R2               | 89.1       | R6               | 59,4       | R10              | 70,3       | R14              | 73,4       |
| R3               | 85,9       | R7               | 81,3       | R11              | 81,3       | R15              | 76,6       |
| R4               | 71,9       | R8               | 70,3       | R12              | 68,8       | R16              | 51,6       |

Selain penilaian UEQ, 16 responden usability testing juga mengevaluasi purwarupa perbaikan dengan Chatbot Usability Questionnaire (CUQ). Rincian skor CUQ dari setiap responden untuk purwarupa perbaikan chatbot SOVIA dapat dilihat pada Tabel 5.27. Skor median dari seluruh skor CUQ dari 16 responden adalah 76,6.

Gambar 5.45 Skor CUQ untuk Purwarupa Perbaikan

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000069_e8bec3f2967a80e8c31a6d2bf923b23057401fc9f83e9fea924831f76a47549c.png)

Hasil pengolahan data CUQ dapat dilihat pada Gambar 5.45. Skor CUQ yang dihasilkan dari data 16 responden adalah 75,5 ± 10,3. Skor ini mengalami peningkatan signifikan dari skor CUQ untuk chatbot SOVIA sebelum mengadopsi solusi perbaikan yang memiliki skor 55,8 ± 11.4. Meskipun skor CUQ masih dapat ditingkatkan menuju skor tertinggi CUQ yaitu 100, namun peningkatan signifikan skor CUQ setelah mengadopsi solusi perbaikan menunjukkan bahwa perancangan chatbot SOVIA sudah semakin sesuai dengan kebutuhan pengguna. Setelah implementasi chatbot SOVIA sesuai dengan perancangan purwarupa yang direkomendasikan perlu dilakukan evaluasi untuk menggali kebutuhan pengguna agar mencapai skor CUQ yang lebih tinggi.

Usability testing dan wawancara yang dilakukan menunjukkan adanya peningkatan usability dari chatbot SOVIA. Adanya komunikasi dengan manusia dinilai penting oleh pengguna untuk meningkatkan kepercayaan saat menggunakan chatbot SOVIA. Salah satu fitur yang menghubungkan chatbot SOVIA dengan manusia adalah fitur Tanya SOVIA. Pada fitur ini, pengguna dapat memilih pertanyaan dan menerima jawaban dari pertanyaan tersebut. Ketika pengguna tidak menemukan jawaban yang memuaskan, chatbot SOVIA dapat menghubungkan pengguna dengan tim customer service. Oleh karena itu, proses dari chatbot SOVIA ke tim customer service perlu dirancang untuk memastikan pengalaman yang telah dialami pada chatbot SOVIA tetap berjalan sesuai ekspektasi pengguna. Hasil dari proses transisi yang lancar dapat berdampak pada peningkatan usability dari chatbot SOVIA ke level usability yang lebih baik atau sempurna.

## BAB VI PENUTUP

Pada bab ini disusun kesimpulan dari bab-bab sebelumnya dan dibahas jawaban dari pertanyaan penelitian yang telah dirumuskan pada awal penelitian. Selain itu, pada bab ini juga dibahas saran untuk pengembang chatbot SOVIA dan penelitian selanjutnya.

### 6.1 Kesimpulan

Kesimpulan yang diperoleh dari penelitian evaluasi usability chatbot SOVIA dan rekomendasi desain perbaikan antarmuka sesuai dengan kebutuhan pengguna sebagai berikut:

1. Penelitian dimulai dengan melakukan evaluasi usability menggunakan kuesioner daring User Experience Questionnaire (UEQ) dan Chatbot Usability Questionnaire (CUQ) dengan melibatkan sebanyak 100 orang responden. Hasil dari UEQ sesuai Gambar 5.11 yaitu nilai user experience chatbot SOVIA untuk skala daya tarik, kejelasan, efisiensi, stimulasi dan kebaruan tergolong pada nilai di bawah rata-rata (below average) dan skala ketepatan tergolong pada nilai buruk (bad), Selain itu, analisis kuantitatif dari CUQ menghasilkan skor 54,.6 ± 10.2. Skor ini perlu ditingkatkan untuk mencapai skor lebih tinggi menuju skor 100. Hal ini menunjukkan chatbot SOVIA masih perlu perbaikan dari untuk mencapai nilai user experience pada kategori baik (good) dan skor CUQ yang lebih baik.
2. Analisis kualitatif dilakukan untuk mendukung hasil analisis kuantitatif dengan melakukan usability testing yang melibatkan 16 orang responden. Hasil usability testing menunjukkan bahwa tingkat frekuensi permasalahan yang dihadapi responden saat menjalankan skenario tugas adalah sebanyak lima skenario tugas yang tergolong dalam tingkat tiga yaitu frekuensi permasalahan 51-89%, tujuh skenario tugas yang tergolong dalam tingkat dua yaitu frekuensi permasalahan 11-50%, dan satu skenario tugas yang tergolong dalam tingkat satu yaitu frekuensi permasalahan ≤ 10%. Rincian sebaran frekuensi permasalahan yang dihadapi responden pada tahap usability testing dapat dilihat pada Tabel 5.8.
3. Data yang dikumpulkan melalui kuesioner daring dan usability testing kemudian dianalisis untuk menemukan isu-isu yang dihadapi responden pada subbab 5.5. Isu-isu yang diidentifikasi dari data kuesioner daring sebanyak 17 isu dan rincian daftar isu dapat dilihat pada Tabel 5.9. Selain itu dilakukan pengelompokan dari daftar isu dan

- rincian pengelompokan isu dapat dilihat pada Gambar 5.15. Kelompok isu organisasi informasi dan konten menjadi kelompok isu paling banyak dihadapi responden yaitu sebanyak 47%. Isu-isu yang diidentifikasi dari data usability testing yaitu 40 isu dan rincian daftar isu dari tahap usability testing dapat dilihat pada Lampiran 9. Kelompok isu usability testing dapat dilihat pada Gambar 5.16 dengan kelompok isu organisasi informasi dan konten dengan persentase 46%, kelompok isu tampilan daftar dan teks sebanyak 22%, dan kelompok isu tampilan halaman dan navigasi sebanyak 12%. Tiga kelompok isu tersebut menjadi kelompok isu paling banyak dihadapi responden. Daftar isu yang berhasil diidentifikasikan dari data kuesioner daring dan usability testing kemudian digabungkan untuk mendapatkan daftar permasalahan yang akan diperbaiki. Hasil penggabungan dan eliminasi isu-isu yang memiliki arti yang sama menghasilkan daftar permasalahan pada Tabel 5.11 yang terdiri dari 25 permasalahan chatbot SOVIA yang telah dipetakan pada evaluasi heuristik dari desain percakapan.
4. Setelah mengetahui daftar permasalahan chatbot SOVIA yang dihadapi pengguna, kemudian disusun rekomendasi solusi perbaikan yang sesuai dengan panduan usability guidelines pada subbab 5.6. Daftar solusi perbaikan yang direkomendasikan untuk chatbot SOVIA dapat dilihat pada Tabel 5.12 yang terdiri dari 25 solusi perbaikan. Selanjutnya dilakukan perancangan perbaikan purwarupa untuk setiap skenario tugas yang telah disusun sebelumnya pada subbab 5.8. Hasil pada tahap ini adalah clickableprototype yang dapat dievaluasi pengguna pada tahap selanjutnya. Selain itu, untuk mendukung alur percakapan yang mengakomodasi isu-isu terkait organisasi informasi dan konten maka penelitian ini juga melakukan perancangan alur percakapan perbaikan yang dapat dilihat pada subbab 5.7
5. Evaluasi purwarupa perbaikan dilakukan kepada 16 responden usability testing dengan melakukan wawancara kontekstual dan menggunakan kuesioner daring yang terdiri dari UEQ dan CUQ. Hasil pengolahan data UEQ menunjukkan peningkatan mean score dengan skala daya tarik tergolong sangat baik atau excellent, skala kejelasan, efisiensi, ketepatan, dan kebaruan tergolong baik atau good, dan skala stimulasi tergolong di atas rata-rata atau above average. Hasil ini menunjukkan impresi positif karena mean score UEQ yang diperoleh &gt; 1 dan tidak ada skala UEQ yang tergolong di bawah rata-rata atau below average dan buruk atau bad. Selain itu, skor CUQ yang diperoleh juga mengalami peningkatan signifikan dari 55,8 ± 11.4 dan 75,5 ± 10,3.

### 6.2 Saran

Saran dari penelitian ini diberikan kepada pengembang chatbot SOVIA, manajemen PT Asuransi Sequis Life sertapeneliti selanjutnya sebagai berikut.

#### 6.2.1 Saran untuk Pengembang Chatbot SOVIA

Pengembang chatbot SOVIA perlu meningkatkan kualitas dari chatbot SOVIA untuk memaksimalkan manfaat chatbot SOVIA bagi pengguna. Saran dari penelitian ini yang diberikan kepazada tim pengembang chatbot SOVIA adalah sebagai berikut.

1. Perbaikan chatbot SOVIA sesuai dengan isu-isu yang tidak terkait user interface atau user experience dan menjadi isu yang dieliminasi pada Tabel 5.10 untuk meningkatkan kepuasan pengguna dari chatbot SOVIA
2. Hasil rekomendasi perbaikan desain antarmuka dan perbaikan alur percakapan dapat dijadikan referensi untuk pengembangan chatbot SOVIA untuk mengakomodasi kebutuhan pengguna dari chatbot SOVIA.
3. Setelah pengembangan chatbot SOVIA sesuai rekomendasi perbaikan yang diberikan pada penelitian ini perlu dilakukan evaluasi secara teratur untuk menjaga tingkat usability dari chatbot SOVIA.

#### 6.2.2 Saran untuk Manajemen PT Asuransi Sequis Life

Usability yang baik dari chatbot SOVIA diharapkan dapat memberikan manfaat bagi organisasi. Oleh karena itu, manajemen PT Asuransi Sequis Life perlu melakukan evaluasi tujuan serta target capaian dari chatbot SOVIA bagi organisasi baik dari sisi finansial dan kepuasan pelanggan. Hal ini dapat berpengaruh pada kinerja chatbot SOVIA yang lebih terpantau sesuai target capaian yang telah ditetapkan.

Untuk meningkatkan usability dari chatbot SOVIA ke level yang lebih baik atau sempurna, manajemen PT Asuransi Sequis Life dapat menyusun proses transisi dari chatbot SOVIA ke tim customer service yang. Hal ini perlu dilakukan untuk memastikan pengalaman yang telah dialami pada chatbot SOVIA tetap berjalan sesuai ekspektasi pengguna. Tim customer service menjadi tim yang paling berhubungan dengan proses yang dihadapi oleh pengguna saat menggunakan chatbot SOVIA. Oleh karena itu, pengalaman yang lancar dan tanpa hambatan akan dirasakan pengguna saat menggunakan chatbot SOVIA dan dilanjutkan pada proses dari tim customer service. Untuk mendukung pengalaman yang lancar tersebut, manajemen juga perlu menetapkan standar operasional untuk mengatur proses yang dialami pengguna.

#### 6.2.3 Saran untuk Peneliti Selanjutnya

Penelitian terkait evaluasi usability chatbot memiliki kesempatan luas untuk dikembangkan dari berbagai sisi. Peneliti selanjutnya dapat meneliti dari sisi arsitektur informasi dari alur percakapan yang disampaikan oleh pengguna dan chatbot SOVIA. Selain itu, penelitian menggunakan metode evaluasi usability chatbot yang lain juga dapat dilakukan untuk menemukan kualitas chatbot yang masih dapat ditingkatkan. Penelitian menggunakan Chatbot Usability Questionnaire (CUQ) pada chatbot Indonesia masih terbatas dan perlu digunakan pada berbagai jenis chatbot seperti pada e-commerce, pemerintahan, atau aplikasi berbasis mobile lainnya. Penelitian yang tidak terkait usability juga dapat dilakukan pada chatbot SOVIA seperti penelitian mengenai evaluasi fungsional dan analisis kepuasan pelanggan dari chatbot SOVIA.

## DAFTAR PUSTAKA

- AAUI. (2019). Indonesia General Insurance Market Update 2019 General Insurance Association of Indonesia (AAUI) Indonesia Economic Performance.
- AFTECH. (2019). FinTech Landscape di Indonesia Prepared by Asosiasi Fintech Indonesia. https://klcfiles.kemenkeu.go.id/2019/08/4-Reynold-Wijaya-Fintech-Landscape-diIndonesia.pdf
- Bahja, M., Hammad, R., &amp; Butt, G. (2020). A User-Centric Framework for Educational Chatbots Design and Development. Lecture Notes in Computer Science (Including Subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics), 12424 LNCS, 32-43. https://doi.org/10.1007/978-3-030-60117-1\_3
- Beaton, D. E., &amp; Guillemin, F. (2000). Guidelines for the Process of Cross-Cultural Adaptation of Self-Report Measures. SPINE, 25(24), 3186-3191. https://doi.org/10.1097/00007632-200012150-00014
- Chung, K., Cho, H. Y., &amp; Park, J. Y. (2021). A chatbot for perinatal women⇔s and partners⇔ obstetric and mental health care: development and usability evaluation study. JMIR Medical Informatics, 9(3), e18607. https://doi.org/10.2196/18607
- Chung, S. J., &amp; Lee, H. (2020). Visual presentation of mental healthcare chatbots for user experience. Journal of the HCI Society of Korea, 15(2), 39-45. https://doi.org/10.17210/jhsk.2020.06.15.2.39
- Creswell, J. W. (2014). Research Design: Qualitative, Quantitative, and Mixed Methods Approaches. In SAGE Publications (Fourth Edi).
- Denecke, K., Hochreutener, S. L., Pöpel, A., &amp; May, R. (2018). Self-Anamnesis with a Conversational User Interface: Concept and Usability Study. Methods of Information in Medicine, 57(5-6), 243-252. https://doi.org/10.1055/s-0038-1675822
- Denecke, K., Vaaheesan, S., &amp; Arulnathan, A. (2015). A Mental Health Chatbot for Regulating Emotions (SERMO) - Concept and Usability Test. IEEE Transactions on Emerging Topics in Computing, 14(8), 1. https://doi.org/10.1109/TETC.2020.2974478
- Denecke, K., &amp; Warren, J. (2020). How to evaluate health applications with conversational user interface? Studies in Health Technology and Informatics, 270, 976-980. https://doi.org/10.3233/SHTI200307
- Diaper, D., &amp; Stanton, N. A. (2003). The Handbook of Task Analysis for Human-Computer Interaction. In The Handbook of Task Analysis for Human-Computer Interaction. https://doi.org/10.1201/b12470
- DSResearch. (2019). Moving Towards A New Era In Indonesia's Financial Industry | Fintech Report 2019. 34131, 1-10.
- Følstad, A., Skjuve, M., &amp; Brandtzaeg, P. B. (2019). Different chatbots for different purposes: Towards a typology of chatbots to understand interaction design. Lecture Notes in Computer Science (Including Subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics), 11551 LNCS, 145-156. https://doi.org/10.1007/978-3-030-17705-8\_13
- Foundation, I. D. (n.d.). Usability Testing. Retrieved May 29, 2021, from

- https://www.interaction-design.org/literature/topics/usability-testing
- George, D., &amp; Mallery, P. (2003). SPSS for Windows Step by Step: A Simple Guide and Reference (11.0 Update) (Fourth Edi).
- Go, E., &amp; Sundar, S. S. (2019). Humanizing chatbots: The effects of visual, identity and conversational cues on humanness perceptions. Computers in Human Behavior, 97(June 2018), 304-316. https://doi.org/10.1016/j.chb.2019.01.020
- Han, S., &amp; Yang, H. (2018). Understanding adoption of intelligent personal assistants: A parasocial relationship perspective. Industrial Management and Data Systems, 118(3), 618-636. https://doi.org/10.1108/IMDS-05-2017-0214
- Holmes, S., &amp; Bond, R. (2020). The Chatbot Usability Questionnaire. https://www.ulster.ac.uk/research/topic/computer-science/artificialintelligence/projects/cuq
- Holmes, S., Moorhead, A., Bond, R., Zheng, H., Coates, V., &amp; McTear, M. (2019). Usability testing of a healthcare chatbot: Can we use conventional methods to assess conversational user interfaces? Proceedings of the 31st European Conference on Cognitive Ergonomics (ECCE), 207-214. https://doi.org/10.1145/3335082.3335094
- Jain, M., Kota, R., Kumar, P., &amp; Patel, S. (2018). Convey: Exploring the use of a context view for chatbots. CHI Conference on Human Factors in Computing Systems, 1-6. https://doi.org/10.1145/3173574.3174042
- Kadariya, D., Venkataramanan, R., Yip, H. Y., Kalra, M., Thirunarayanan, K., &amp; Sheth, A. (2019). KBot: Knowledge-enabled personalized chatbot for asthma self-management. IEEE International Conference on Smart Computing, SMARTCOMP, 138-143. https://doi.org/10.1109/SMARTCOMP.2019.00043
- Kitchenham, B., Pearl Brereton, O., Budgen, D., Turner, M., Bailey, J., &amp; Linkman, S. (2009). Systematic literature reviews in software engineering - A systematic literature review. Information and Software Technology, 51(1), 7-15. https://doi.org/10.1016/j.infsof.2008.09.009
- Koetter, F., Blohm, M., Drawehn, J., Kochanowski, M., Goetzer, J., Graziotin, D., &amp; Wagner, S. (2019). Conversational Agents for Insurance Companies: From Theory to Practice. Lecture Notes in Computer Science (Including Subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics), 11978 LNAI, 338-362. https://doi.org/10.1007/978-3-030-37494-5\_17
- Langevin, R., Lordon, R. J., Avrahami, T., Cowan, B. R., Hirsch, T., &amp; Hsieh, G. (2021). Heuristic Evaluation of Conversational Agents. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems, 1-15. https://doi.org/10.1145/3411764.3445312
- Liu, Q., Huang, J., Wu, L., Zhu, K., &amp; Ba, S. (2020). CBET: design and evaluation of a domain-specific chatbot for mobile learning. Universal Access in the Information Society, 19(3), 655-673. https://doi.org/10.1007/s10209-019-00666-x
- Lopatovska, I., Griffin, A. L., Gallagher, K., Ballingall, C., Rock, C., &amp; Velazquez, M. (2020). User recommendations for intelligent personal assistants. Journal of Librarianship and Information Science, 52(2), 577-591. https://doi.org/10.1177/0961000619841107

- Lowdermilk, T. (2013). User-Centered Design: A Developer's Guide to Building UserFriendly Applications. O'Reilly Media, Incorporated.
- Maniou, T. A., &amp; Veglis, A. (2020). Employing a chatbot for news dissemination during crisis: Design, implementation and evaluation. Future Internet, 12(12), 1-14. https://doi.org/10.3390/FI12070109
- Marchewka, J. T. (2015). Information Technology Project Management, 5th Edition.
- Marenkov, J., Robal, T., &amp; Kalja, A. (2017). A Tool for Design-Time Usability Evaluation of Web User Interfaces. Advances in Databases and Information Systems, 10509 LNCS(August 2017), 394-407. https://doi.org/10.1007/978-3-319-66917-5\_26
- Martin, J., Muñoz-Romero, C., &amp; Ábalos, N. (2017). Chatbottest - Improve Your Chatbot's Design. https://chatbottest.com/
- McTear, M. (2021). Conversational AI: Dialogue Systems, Conversational Agents, and Chatbots. Morgan &amp; Claypool.
- Meier, P., Beinke, J. H., Fitte, C., Behne, A., &amp; Teuteberg, F. (2020). Feelfit - Design and evaluation of a conversational agent to enhance health awareness. 40th International Conference on Information Systems, ICIS 2019, November, 1-17. https://aisel.aisnet.org/icis2019/is\_health/is\_health/22
- Moore, R. J., &amp; Arar, R. (2017). Conversational UX Design: A Practitioner's Guide to the Natural Conversation Framework. ACM Books. https://doi.org/10.1145/3304087
- Ngamjarussrivichai, P., Jeemali, P., &amp; Panitsettakorn, W. (2018). Designing an online marketing investment evaluation system case study of cosmetics manufacturing company. Proceedings of 2018 5th International Conference on Business and Industrial Research: Smart Technology for Next Generation of Information, Engineering, Business and Social Science, ICBIR 2018, 469-474. https://doi.org/10.1109/ICBIR.2018.8391243
- OJK. (2019a). Buku 4 Perasuransian Seri Literasi Keuangan Perguruan Tinggi. Journal of Visual Languages &amp; Computing, 11(3), 55. https://www.mculture.go.th/mculture\_th/download/king9/Glossary\_about\_HM\_King\_Bhumibol\_Aduly adej's\_Funeral.pdf
- OJK. (2019b). Survei Nasional Literasi dan Inklusi Keuangan 2019. Survey Report, 1-26. www.ojk.go.id
- PBI. (2017). Peraturan Bank Indonesia tentang Penyelenggaraan Teknologi Finansial. PBI No.19/12/PBI/2017. Gubernur Bank Indonesia.
- Piao, M., Kim, J., Ryu, H., &amp; Lee, H. (2020). Development and usability evaluation of a healthy lifestyle coaching chatbot using a habit formation model. Healthcare Informatics Research, 26(4), 255-264. https://doi.org/10.4258/hir.2020.26.4.255
- Poggenpohl, S. (2007). Thoughtful Interaction Design: A Design Perspective on Information Technology. In Visible Language (Vol. 41, Issue 1).
- Pricilla, C., Lestari, D. P., &amp; Dharma, D. (2018). Designing Interaction for Chatbot-Based Conversational Commerce with User-Centered Design. ICAICTA 2018 - 5th International Conference on Advanced Informatics: Concepts Theory and Applications, 244-249. https://doi.org/10.1109/ICAICTA.2018.8541320

- PT Asuransi Jiwa Sequis Life. (2020a). Laporan Bulanan Digital Marketing Super You.
- PT Asuransi Jiwa Sequis Life. (2020b). Laporan Bulanan Kinerja Website Super You.
- PT Asuransi Jiwa Sequis Life. (2020c). Laporan Hasil Customer Research PT Asuransi Jiwa Sequis Life.
- Rauschenberger, M., Schrepp, M., Perez-Cota, M., Olschner, S., &amp; Thomaschewski, J. (2013). Efficient Measurement of the User Experience of Interactive Products. How to use the User Experience Questionnaire (UEQ).Example: Spanish Language Version. International Journal of Interactive Multimedia and Artificial Intelligence, 2(1), 39. https://doi.org/10.9781/ijimai.2013.215
- Santos, J., Rodrigues, J. J. P. C., Casal, J., Saleem, K., &amp; Denisov, V. (2018). Intelligent Personal Assistants Based on Internet of Things Approaches. IEEE Systems Journal, 12(2), 1793-1802. https://doi.org/10.1109/JSYST.2016.2555292
- Santoso, H., Schrepp, M., Kartono Isal, R. Y., Yudha Utom, A., &amp; Priyogi, B. (2016). Measuring the User Experience of the Student-Centered e-Learning Environment. The Journal of Educators Online, 13(1), 58-79. https://doi.org/10.9743/jeo.2016.1.5
- Saunders, M., Lewis, P., &amp; Thornhill, A. (2016). Research Methods for Business Students Seventh Edition. In Pearson (Seventh). Pearson Education Limited. https://www.pearson.com/uk/educators/higher-education-educators/program/SaundersResearch-Methods-for-Business-Students-7th-Edition/PGM1089011.html
- Sauro, J., &amp; Lewis, J. (2016). Quantifying the User Experience: Practical Statistics for User Research. Morgan Kaufmann.
- Schrepp, M., Hinderks, A., &amp; Thomaschewski, J. (2017). Construction of a Benchmark for the User Experience Questionnaire (UEQ). International Journal of Interactive Multimedia and Artificial Intelligence, 4(4), 40. https://doi.org/10.9781/ijimai.2017.445
- Schrepp, M., Hinderks, A., &amp; Thomaschewski, J. (2020). User Experience Questionnaire. https://www.ueq-online.org/
- Sekaran, U., &amp; Bougie, R. (2016). Research Method for Business Textbook: A Skill Building Approach. John Wiley &amp; Sons Ltd., 1-420.
- Sequis, L. (n.d.). Tentang Sequis Life. Retrieved June 6, 2021, from https://www.sequis.co.id/id/tentang-sequis/life/profil-perusahaan
- Sharfina, Z., &amp; Santoso, H. B. (2017). An Indonesian adaptation of the System Usability Scale (SUS). 2016 International Conference on Advanced Computer Science and Information Systems, ICACSIS 2016, 145-148. https://doi.org/10.1109/ICACSIS.2016.7872776
- Sharp, H., Rogers, Y., &amp; Preece, J. (2019). Interaction Design 5th edition. 400. http://prof.mau.ac.ir/images/Uploaded\_files/Jenny Preece, Helen Sharp, Yvonne RogersInteraction Design\_ Beyond Human-Computer Interaction-Wiley (2015)[369707].PDF
- Shevat, A. (2017). Designing Bots: Creating Conversational Experiences. O'Reilly Media. https://books.google.co.id/books?id=v9skDwAAQBAJ
- Shneiderman, B., &amp; Plaisant, C. (2004). Designing the User Interface: Strategies for Effective Human-Computer Interaction (4th Edition). Pearson Addison Wesley.

- Stuij, S. M., Drossaert, C. H. C., Labrie, N. H. M., Hulsman, R. L., Kersten, M. J., Van Dulmen, S., Smets, E. M. A., De Haes, H., Pieterse, A., Van Weert, J., &amp; Christoph, N. (2020). Developing a digital training tool to support oncologists in the skill of information-provision: A user centred approach. BMC Medical Education, 20(1), 1-17. https://doi.org/10.1186/s12909-020-1985-0
- Sugisaki, K., &amp; Bleiker, A. (2020). Usability guidelines and evaluation criteria for conversational user interfaces: A heuristic and linguistic approach. ACM International Conference Proceeding Series, 309-319. https://doi.org/10.1145/3404983.3405505
- SuperYou. (n.d.). Tentang Super You. Retrieved June 3, 2021, from https://superyou.co.id/tentang-kami
- Swiss Re Institute. (2019). World Insurance: The Great Pivot East Continues. Sigma, 3. https://www.swissre.com/dam/jcr:b8010432-3697-4a97-ad8b6cb6c0aece33/sigma3\_2019\_en.pdf
- Usability.gov. (n.d.-a). Task Analysis. Retrieved April 7, 2021, from https://www.usability.gov/how-to-and-tools/methods/task-analysis.html
- Usability.gov. (n.d.-b). Usability Evaluation Basics. Retrieved May 1, 2021, from https://www.usability.gov/what-and-why/usability-evaluation.html
- Usability.gov. (n.d.-c). Usability Test. Retrieved April 7, 2021, from https://www.usability.gov/how-to-and-tools/methods/usability-testing.html
- Van Pinxteren, M. M. E., Pluymaekers, M., &amp; Lemmink, J. G. A. M. (2020). Human-like communication in conversational agents: a literature review and research agenda. Journal of Service Management, 31(2), 203-225. https://doi.org/10.1108/JOSM-062019-0175
- Widodo, M., Irawan, M. I., &amp; Sukmono, R. A. (2019). Extending UTAUT2 to explore digital wallet adoption in Indonesia. 2019 International Conference on Information and Communications Technology, ICOIACT 2019, 878-883. https://doi.org/10.1109/ICOIACT46704.2019.8938415
- Wilson, L. (2019). 30-Minute Website Marketing: A Step By Step Guide. Emerald Publishing Limited. https://books.google.co.id/books?id=MJO0DwAAQBAJ

Lampiran 1 Wawancara Identifikasi Masalah

Transkrip Wawancara

| Narasumber   | Evan Tanotogono & Ghassani Hanifati      |
|--------------|------------------------------------------|
| Jabatan      | Head of Digital Channel & UI/UX Designer |
| Tanggal      | 21 September 2020                        |

Kode:

ET : Evan Tanotogono

CE : Corry Elsa

No Kode Pertanyaan/Jawaban

1 CE Bagaimana penjualan asuransi Super You di PT Asuransi Jiwa Sequis Life?

ET Sequis sedang membuat inovasi produk asuransi yang bernama Super

You. Penjualan produk secara digital melalui website Super You (ET13).

Awalnya penjualan asuransi oleh Sequis Life didominasi oleh penjualan melalui agen asuransi. Namun harga produk asuransi menjadi lebih mahal karena harus membayar fee untuk agen asuransi. Dua tahun lalu Sequis juga melakukan riset untuk mengetahui mengapa masyarakat Indonesia kurang tertarik dengan produk asuransi. Dari riset internal tersebut ditemukan bahwa masyarakat merasa cara jual produk yang tidak nyaman karena sistemnya melalui agen, dan jangkauan produk yang masih terbatas sehingga akses produk asuransi yang tidak merata. Selain itu, serta produk asuransi yang kompleks karena begitu banyak istilah-istilah dan aturan. Karena alasanalasan ini maka Sequis akhirnya membuat inovasi produk asuransi digital yang bernama Super You untuk membantu orang-orang untuk membeli asuransi

Apa tantangan yang dihadapi dalam penjualan asuransi secara digital?

Perusahaan sudah investasi digital marketing untuk menaikkan awareness orang-orang tentang produk Super You. Namun, investasi digital marketing mahal tapi orang-orang kabur dilihat dari konversi sesi yang masuk ke website hingga menjadi polis masih rendah.

2 CE

ET

ET Kemungkinannya ada beberapa hal, orang tidak tertarik sama produk asuransi atau orang tidak tahu mau kemana dan ngapain di website. Akhirnya orang yang sudah masuk, tapi clueless atau bingung. Customer tidak tahu produk asuransi atau tidak tahu benefit atau tidak tahu proses. Intinya SOVIA belum bisa membantu kebingungan customer yang akhirnya menghilangkan peluang mendapatkan sales (ET01). Selain itu, target pengguna dari SOVIA adalah milenial yang lebih paham teknologi dan bisa menggunakan chatbot atau terbiasa dengan teknologi. Tapi seperti yang tadi dijelaskan, pengguna milenial juga masih banyak yang bingung setelah masuk SOVIA dan akhirnya keluar dari SOVIA. Dari sini jika dilihat dari sisi pengguna, ada kemungkinan bahwa pengguna di Indonesia yang belum terbiasa dengan teknologi digital personal assistant (ET06).

- 3 CE ET Apakah memang website Super You belum mengakomodir kebutuhan customer?

Perubahan bisnis asuransi menjadi digital itu sulit. Karena proses beli produk asuransi yang panjang. Bisnis asuransi adalah business of risk dan memiliki banyak limitations. Penjualan asuransi secara digital menjadi sulit untuk membuat proses beli yang panjang tersebut ke dalam chatbot. Selain itu, serta produk asuransi yang kompleks karena begitu banyak istilah-istilah dan aturan (ET10). Sehingga untuk memenuhi kebutuhan customer perlu memperbaiki proses penjualan asuransi secara digital. Perlu solusi yang mampu mengedukasi, memberikan panduan dan merekomendasi produk asuransi yang sesuai bagi customer. Target kita adalah membangun personalized AI seperti personal assistant yang mampu membantu kebingungan customer (ET02).

- 4 CE Bagaimana perusahaan mengukur keberhasilan penjualan asuransi digital?

ET Untuk saat ini pengukuran keberhasilan penjualan asuransi digital dilihat dari conversion traffic menjadi sales dan nilai bounce rate. Dengan conversion traffic menjadi sales yang semakin tinggi dan nilai bounce rate yang makin rendah artinya investasi marketing berhasil karena

Lampiran 2 Wawancara Identifikasi Akar Masalah

## Transkrip Wawancara

| Narasumber   | Evan Tanotogono         |
|--------------|-------------------------|
| Jabatan      | Head of Digital Channel |
| Tanggal      | 28 September 2020       |

Kode:

ET : Evan Tanotogono

CE : Corry Elsa

## No Kode Pertanyaan/Jawaban

1 CE Apakah target awal dari penjualan asuransi secara digital?

ET Tujuan awal penjualan asuransi digital adalah agar asuransi can help more people. Produk ini seharusnya bisa menolong orang, tapi orang merasa produknya terlalu mahal. Persepsi masyarakat terkait asuransi adalah

1. Saat ini, asuransi berhasil dijual melalui agen. Produk menjadi lebih mahal. Sehingga produk yang dijual di website lebih murah 10 kali lipat tanpa agen
2. Asuransi ribet. Karena produk harus dijustifikasi komisi agen, maka produk harus ditambahkan hal-hal lain
3. Don't trust insurance. Banyak pengalaman orang yang sulit dalam proses klaim asuransi. Sehingga masyarakat tidak lagi percaya untuk berinvestasi pada asuransi

Karena hal ini, perusahaan membuat inovasi produk digital. With digital insurance you reach more people. Value yang kita tawarkan:

Akses ke seluruh Indonesia. Melampaui agen yang hanya memiliki akses terbatas. Fair. Tidak push certain product. Customer bisa pilih sendiri produk yang dibutuhkan. Less vulnerable to human error yang biasa dilakukan oleh agen. Tentu saja harga lebih murah (ET12)

Dengan value yang ditawarkan, perusahaan berekspektasi bisa mencapai RoAS &gt; 100%. Harapan kita juga sesi yang masuk ke website bisa convert jadi sales minimal 3-5%. Angka ini kita compare dari ecommerce yang dari session convert to sales bisa mencapai 3% (ET03). Nah kita bahkan jarang mencapai hingga 2%. Ini yang bikin kita makin yakin customer confused in our website.

- 2 CE Bagaimana kenyataan dari penjualan asuransi Super You?
- ET
- Ternyata setelah running, in term of Roas tidak tercapai. Logikanya produk udah murah dan lebih gampang harusnya orang beli. Tetapi ternyata tidak.

Ada hal yang tidak berjalan sesuai kebutuhan customer. Awalnya kita berpikir bahwa untuk menstimulasi masyarakat untuk membeli produk asuransi adalah dengan menawarkan simple product, cheap price. Ternyata, produk mudah dan murah ga cukup menarik customer (ET09). Ketika kita menjelaskan produk secara langsung seperti misalnya ke teman, orang mau beli. Sehingga masalahnya disni, orang-orang ga cuma butuh produk murah aja. Tapi juga butuh peranan agen untuk menjelaskan produk ini. Tapi kan kita ga akan bisa jual produk murah, kalo harus bayar agen lagi. Makanya kita tetep milih jual produk yang murah dan mudah melalui online. Nah solusi SOVIA yang diharapkan dapat membantu customer ternyata juga belum sesuai dengan kebutuhan pengguna (ET04).

Awalnya kita pikir penjualan produk murah ga perlu membujuk org untuk beli. Tinggal melakukan digital marketing, ajak orang ke website kita. Terus liat produk murah, langsung beli dong. Ternyata mereka butuh explanation. Kita berhasil membuat orang masuk ke website tapi kehilangan session. Mereka akhirnya mencari fungsi agen di website untuk menjelaskan produk. Karena tidak ditemukan, akhirnya kita lost calon nasabah. Ini yang bikin kita untuk bikin inovasi humanification in the web untuk mereplikasi fungsi agen. Untuk angka RoAS kita untuk bulan Agustus hanya mencapai 22% dan belum pernah mencapai target. Dan angka konversi dari session menjadi payment hanya tidak pernah mencapai 2% (ET05).

3 CE Apakah tidak ada fitur live chat customer service di website?

ET Karena kita tujuannya untuk menjual produk yang murah sehingga perlu menghilangkan biaya-biaya lainnya seperti agen. Nah apalagi tim customer service yang juga perlu kita pangkas, kita saat ini memang ada tim CS tapi sangat terbatas dan tidak available untuk memenuhi seluruh kebutuhan masyarakat. Tim CS saat ini fokus untuk membantu after sales penjualan. Dan juga melakukan telemarketing. Karena kita awalnya fokus untuk mendapatkan customer agar masuk ke website (ET11). Fitur live chat atau sejenisnya untuk membantu customer service belum tersedia, itu juga yang meningkatkan tingginya load kerja tim customer service (ET15). Sebenarnya chatbot SOVIA yang kita buat itu untuk dapat menjadi jembatan awal sebelum ke CS, jadi pengguna dapat melalui proses pembelian via SOVIA dengan panduan dari SOVIA. Sayangnya ya SOVIA yang diharapkan bisa menggantikan live chat belum sesuai fungsi yang diinginkan pengguna. Selain fungsinya, pengalaman pengguna dalam menggunakan digital personal assistant dapat berpengaruh terhadap kelanjutan proses pembelian asuransi. Masalah UX dari SOVIA yang tidak sesuai dengan keinginan customer bisa juga mempengaruhi hal ini. Karena tim UX kita juga sudah lihat bagaimana video rekaman experience pengguna sebelum pengguna keluar dari SOVIA (ET16).

4 CE Dari sisi organisasi, apakah ada hal yang mendukung kondisi ini?

ET Satu hal masalah dari produk asuransi ini memang masyarakat yang kurang memiliki pemahaman terkait benefit, plan, dan produk asuransi sendiri. Organisasi belum memiliki program edukasi yang cukup untuk masyarakat agar semakin memahami produk asuransi (ET14). Salah satu kesalahan kita juga adalah kita tidak menyadari akan kebutuhan peran agen dalam penjualan produk asuransi online. Kita fokus pada pembuatan produk asuransi murah dan penjualan secara digital. Akhirnya kita kesalahan strategi dan melewatkan strategi pengembangan digital personal assistant yang sesuai kebutuhan customer. Terlalu fokus untuk menyediakan produk yang mudah dan murah tapi tidak menilai aspek kebutuhan customer terhadap peran digital personal assistant SOVIA (ET07).

- 5 CE Apakah harapan dari penelitian ini?
- ET Harapannya ada panduan bagi tim IT untuk memperbaiki personal assistant atau humanification web yang mampu menggantikan peran agen asuransi.

Kita harapannya mengetahui masalah dari SOVIA dan fungsi dan fitur yang sesuai dengan kebutuhan pengguna agar dapat membantu proses pembelian (ET08).

## Lampiran 3 Screenshot Konversi Session dari Aplikasi Hotjar Super You

1. Konversi dari halaman beranda ke halaman Customer service
2. Konversi dari halaman beranda ke halaman form pembelian produk

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000070_4bd8b31b8df60edee465ea932680cdf1f95317b383085212a459cea4d25ed763.png)

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000071_ccb95d21c80b1b2a15d81d2fdb6dc2745b977e6e27581799ed568b2949d7a02f.png)

3. Konversi dari halaman beranda, kemudian ke halaman pilih produk, dan kemudian halaman isi data customer
4. Screenshot halaman dashboard tracking website Super You

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000072_8749bbbdb31d89b9e157569c6224d006a8ba8304f610d941843e650327ac9be7.png)

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000073_d538acf2cd9ea3727acd377e24d50a714f0580e33e63c9e506e04049d5959bcd.png)

Jun-Aug 2020

Visitor vs Session = 50.22%

Estimate Paid = ~20% of checkout

5. Screenshot dashboard Google Analytic.

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000074_52d8fa01e8b85a934783b6b7f8ce26a4c12069de41d3f19e87858621ab57980d.png)

Lampiran 4 Hasil Penerjemahan Awal Chatbot Usability Questionnaire (CUQ)

|   No. | Pertanyaan                                                           |
|-------|----------------------------------------------------------------------|
|    1. | Personaliti chatbot realistis dan menarik ketika digunakan           |
|    2. | Chatbot terkesan terlalu robotik                                     |
|    3. | Chatbot memberi sambutan ketika pengaturan awal                      |
|    4. | Chatbot terkesan tidak bersahabat                                    |
|    5. | Chatbot mampu menjelaskan ruang lingkup dan tujuannya dengan baik    |
|    6. | Chatbot tidak menunjukkan tujuan penggunaannya                       |
|    7. | Chatbots mudah untuk dioperasikan                                    |
|    8. | Orang mudah bingung ketika menggunakan chatbot                       |
|    9. | Chatbot memahami saya dengan baik                                    |
|   10. | Chatbot tidak mampu membaca sebagian besar input saya                |
|   11. | Tanggapan Chatbot bermanfaat, tepat dan informatif                   |
|   12. | Tanggapan Chatbot tidak relevan                                      |
|   13. | Chatbot dapat menangani semua jenis kesalahan atau error dengan baik |
|   14. | Chatbot tidak dapat menangani kesalahan apa pun                      |
|   15. | Chatbot sangat mudah digunakan                                       |
|   16. | Chatbot sangat kompleks digunakan                                    |

Lampiran 5 Hasil Back Translation Chatbot Usability Questionnaire (CUQ)

|   No | Pertanyaan                                              |
|------|---------------------------------------------------------|
|   1. | Chatbot's personality is realistic and fun to use       |
|   2. | Chatbot seems too robotic                               |
|   3. | Chatbot gives greeting during initial setup             |
|   4. | Chatbot seems unfriendly                                |
|   5. | Chatbot can explain its scope and purpose well          |
|   6. | Chatbot does not indicate its purpose                   |
|   7. | Chatbot is easy to operate                              |
|   8. | People often get confused when using chatbot            |
|   9. | Chatbot understands me well                             |
|  10. | Chatbot is unable to read most of my input              |
|  11. | Chatbot responses are helpful, accurate and informative |
|  12. | Chatbot is irrelevant                                   |
|  13. | Chatbot can handle all kinds of error well              |
|  14. | Chatbot cannot handle any kind of errors                |
|  15. | Chatbot is extremely easy to use                        |
|  16. | Chatbot is extremely complex to use                     |

Lampiran 6 Hasil Face Validity Terjemahan Kuesioner CUQ

|               |   1 |   2 |    | 3 4   |   5 | 6 7   |   8 |   9 | 10   | 11 12   |   13 | 14 15   | 16 Saran Perbaikan                                                                                                                 |
|---------------|-----|-----|----|-------|-----|-------|-----|-----|------|---------|------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| Partisipan 1  |   2 |   5 |  5 | 5     |   5 | 5 5   |   5 |   5 | 5 5  | 5       |    5 | 5 5     | 5 P1: Chatbot terkesan realistis dan menarik untuk digunakan                                                                       |
| Partisipan 2  |   4 |   5 |  5 | 5     |   5 | 5 5   |   5 |   5 | 5 5  | 5       |    3 |         | 3 5 5                                                                                                                              |
| Partisipan 3  |   4 |   4 |  2 | 4     |   4 | 4 4   |   4 |   4 | 4 4  | 4       |    4 | 4 4     | 4 P3: Chabot memberi sambutan pada awal komunikasi                                                                                 |
| Partisipan 4  |   3 |   4 |  4 | 4     |   4 | 4 4   |   4 |   4 | 4 4  | 4       |    4 | 3 4     | 4                                                                                                                                  |
| Partisipan 5  |   4 |   5 |    | 5 5   |   5 | 5 5   |   5 |   5 | 5    | 5 5     |    3 | 2 4     | 4 P14: Chatbot tidak dapat menangani kesalahan dari pengguna                                                                       |
| Partisipan 6  |   2 |   4 |  4 | 5     |   4 | 3 5   |   5 |   5 | 5    | 5 5     |    4 | 3 5     | 5 P1: Karakter chatbot terkesan realistis dan menarik untuk digunakan P14: Chatbot tidak berhasil menyelesaikan error yang terjadi |
| Partisipan 7  |   5 |   5 |  5 | 5     |   5 | 4 5   |   5 |   5 | 5    | 5 5     |    4 | 5 5     | 5                                                                                                                                  |
| Partisipan 8  |   4 |   4 |  4 | 4     |   4 | 4 4   |   4 |   4 | 4 4  | 4       |    2 | 2 4     | 3 P13: Chatbot dapat menjawab semua jenis keluhan pengguna dengan baik P14: Chatbot tidak menjawab keluhan pengguna                |
| Partisipan 9  |   3 |   5 |  2 | 4     |   3 | 4 5   |   3 |   3 | 5 3  | 5       |    3 | 3 5     | 3 P3: chatbot sangat komunikatif saat pembukaan                                                                                    |
| Partisipan 10 |   5 |   4 |  5 | 4     |   4 | 4 5   |   4 |   4 | 4    | 5 5     |    5 | 2 5     | 3 P14: Chatbot tidak dapat menangani kesalahan atau error apa pun dari pengguna                                                    |

Keterangan:

P1-P16 adalah butir pertanyaan dari kuesioner CUQ

Skala penilaian: 5 = Sangat Mengerti, 4 = Mengerti, 3 = Netral, 2 = Tidak Mengerti, 1 = Sangat Tidak Mengerti

Lampiran 7 Rincian Skenario Tugas untuk Usability Test

| No                     | Modul                           | Skenario                                                                                                                                                                                                                                                                                             | Task                                                    | Indikator Keberhasilan                                                                                      | Asumsi                                                                                                               |
|------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Skenario Pengguna Baru | Skenario Pengguna Baru          | Skenario Pengguna Baru                                                                                                                                                                                                                                                                               | Skenario Pengguna Baru                                  | Skenario Pengguna Baru                                                                                      | Skenario Pengguna Baru                                                                                               |
| 1                      | Modul pengisian informasi awal  | Anda adalah pelanggan baru yang belum memiliki akun pada situ Sequis Online. Silahkan lakukan komunikasi dengan chatbot dan isi jawab semua pertanyaan hingga Anda mendapatkan pertanyaan mengenai perlindungan super.                                                                               | Melakukan pengisian informasi pribadi                   | Mengisi nama, jenis kelamin, email, tanggal lahir, status pernikahan.                                       | Website super you dan sovia telah diakses oleh user                                                                  |
| 2                      | Modul pengisian informasi awal  | Anda telah mengisi informasi pribadi. Sekarang lanjutkan pengisian informasi perlindungan                                                                                                                                                                                                            | Melakukan pengisian informasi kebutuhan produk asuransi | Memilih tujuan perlindungan, total pengeluaran sebulan, aktivitas diwaktu senggang, pilihan transportasi    | Pengguna telah melakukan pengisian informasi pribadi                                                                 |
| 3                      | Modul pemilihan produk asuransi | Anda telah mengisi informasi awal. Rekomendasi produk asuransi juga telah diberikan. Sebelum memilih produk asuransi Anda perlu memahami seluruh informasi mengenai produk asuransi yang ditawarkan, silahkan cek manfaat dan pertanggungan produk asuransi. Pilih tambahan proteksi yang ditawarkan | Mengecek manfaat dan pertanggungan produk asuransi      | Mengunduh dokumen ringkasan produk. Mencentang tambahan proteksi yang diberikan (Super motor/Super Holiday) | Pengguna telah mengisi informasi pribadi dan informasi produk asuransi Rekomendasi produk telah diberikan oleh SOVIA |
| 4                      | Modul pemilihan produk asuransi | Anda telah memahami seluruh informasi mengenai produk asuransi yang ditawarkan. Anda setuju untuk mengambil produk tersebut dan melanjutkan proses pembelian                                                                                                                                         | Memilih salah satu produk asuransi                      | Seluruh informasi produk asuransi telah dipahami dan disetujui                                              |                                                                                                                      |

| No                     | Modul                              | Skenario                                                                                                                                                                                                                                                                                                              | Task                                               | Indikator Keberhasilan                                                                                      | Asumsi                                                                                                               |
|------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
|                        | Skenario Pengguna Baru             | Skenario Pengguna Baru                                                                                                                                                                                                                                                                                                | Skenario Pengguna Baru                             | Skenario Pengguna Baru                                                                                      | Skenario Pengguna Baru                                                                                               |
| 5                      | Modul pengisian informasi tambahan | Anda telah memilih produk asuransi. Selanjutnya Anda akan mengisi informasi tambahan tentang diri Anda untuk melanjutkan proses pembelian asuransi sampai Anda mendapatkan pertanyaan mengenai ahli waris.                                                                                                            | Mengisi informasi tambahan tertanggung             | Mengisi no.telp, no.KTP, alamat, dan kota lahir                                                             | Produk asuransi telah dipilih                                                                                        |
| 6                      |                                    | Anda telah mengisi informasi detail tentang diri Anda. Selanjutnya isilah informasi mengenai ahli waris dari tertanggung                                                                                                                                                                                              | Mengisi informasi ahli waris                       | Mengisi pilihan ahli waris, nama, tanggal lahir dan no. KTP dari ahli waris                                 | Informasi tambahan terkait tertanggung telah terisi                                                                  |
| Skenario Pengguna Lama | Skenario Pengguna Lama             | Skenario Pengguna Lama                                                                                                                                                                                                                                                                                                | Skenario Pengguna Lama                             | Skenario Pengguna Lama                                                                                      | Skenario Pengguna Lama                                                                                               |
| 7                      | Modul pengisian informasi awal     | Anda adalah pelanggan lama yang sudah memiliki akun pada situ Sequis Online. Isilah informasi yang ditanyakan oleh SOVIA dan login dengan email dan password yang telah diberikan                                                                                                                                     | Login ke dalam sistem Sequis Online                | Berhasil login sesuai dengan email dan password yang sudah diinput                                          | Email dan password sudah diberikan                                                                                   |
| 8                      |                                    | Anda telah berhasil login. Selanjutnya Anda akan memilih asuransi baru bagi Ayah/Ibu Anda. Isilah informasi asuransi untuk Ayah/Ibu Anda                                                                                                                                                                              | Mengisi informasi pribadi keluarga Anda            | Mengisi nama, tanggal lahir, NIK dari Ibu Anda. Dan muncul halaman rekomendasi produk                       | Pengguna telah berhasil login dengan akun yang dimiliki                                                              |
| 9                      | Modul pemilihan produk asuransi    | Anda telah mengisi informasi pribadi keluarga Anda. Rekomendasi produk asuransi juga telah diberikan. Sebelum memilih produk asuransi Anda perlu memahami seluruh informasi mengenai produk asuransi yang ditawarkan, silahkan cek manfaat dan pertanggungan produk asuransi. Pilih tambahan proteksi yang ditawarkan | Mengecek manfaat dan pertanggungan produk asuransi | Mengunduh dokumen ringkasan produk. Mencentang tambahan proteksi yang diberikan (Super motor/Super Holiday) | Pengguna telah mengisi informasi pribadi dan informasi produk asuransi Rekomendasi produk telah diberikan oleh SOVIA |

| No                     | Modul                           | Skenario                                                                                                                                                                                                                               | Task                               | Indikator Keberhasilan                                                                                    | Asumsi                                                 |
|------------------------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| Skenario Pengguna Baru | Skenario Pengguna Baru          | Skenario Pengguna Baru                                                                                                                                                                                                                 | Skenario Pengguna Baru             | Skenario Pengguna Baru                                                                                    | Skenario Pengguna Baru                                 |
| 10                     |                                 | Anda telah memahami seluruh informasi mengenai produk asuransi yang ditawarkan. Anda setuju untuk mengambil produk tersebut dan melanjutkan proses pembelian                                                                           | Memilih salah satu produk asuransi | Produk dipilih dan dilanjutkan ke tahap pengisian informasi ahli waris                                    | Pengguna telah setuju mengambil produk yang ditawarkan |
| 11                     | Modul verifikasi dan pembayaran | Anda telah memilih produk asuransi yang direkomendasikan. Selanjutnya silahkan mengisi informasi ahli waris dari tertanggung                                                                                                           | Mengisi informasi ahli waris       | Mengisi tujuan ahli waris, nama, tanggal lahir dari ahli waris. Muncul pertanyaan lanjutkan ke pembayaran | Pengguna telah memilih produk asuransi                 |
| 12                     | Modul verifikasi dan pembayaran | Anda telah mengisi informasi ahli waris dan melanjutkan untuk pembayaran. Sebelum melakukan pembayaran, Anda mengecek informasi yang telah diinput. Setujui segala syarat dan ketentuan setelah Anda selesai melakukan verifikasi data | Melakukan verifikasi data          | Mencentang seluruh kalimat persetujuan yang muncul                                                        | Pengguna telah mengisi informasi ahli waris            |
| 13                     | Modul verifikasi dan pembayaran | Anda telah melakukan verifikasi data. Pilih metode pembayaran dan lanjutkan proses pembayaran                                                                                                                                          | Memilih metode pembayaran          | Memilih metode pembayaran dan menekan tombol lanjutkan pembayaran                                         | Pengguna telah melakukan verifikasi data               |

## Lampiran 8 Tampilan Seluruh Kuesioner Usability Daring

|   No. | Kelompok   | Keterangan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    1. | Pembukaan  | Halo rekan-rekan, Kuesioner ini merupakan salah satu bagian dari penelitian yang bertujuan untuk melakukan evaluasi usability digital personal assistant SOVIA untuk produk asuransi pada website Super You di PT Asuransi Jiwa Sequis Life. Kuesioner ini terdiri dari 4 bagian yang terdiri dari: 1. Pertanyaan Umum terdiri dari 9 butir pertanyaan mengenai segmen partisipan 2. Usability Experience Questionnaire (UEQ) terdiri dari 26 butir pertanyaan menilai experience dari SOVIA 3. Chatbot Usability Questionnaire (CUQ) terdiri dari 16 butir pertanyaan yang menilai usability SOVIA sebagai chatbot 4. Pertanyaan Spesifik yang berisi 3 butir pertanyaan yang membutuhkan jawaban yang lebih mendalam dari partisipan Sebelum melakukan penilaian usability dari personal digital assistant SOVIA, silahkan Anda melakukan eksplorasi dan menggunakan SOVIA pada link berikut: https://superyou.co.id/sovia?p=general&r=main-sovia Anda dapat mengikuti beberapa skenario tugas berikut untuk mengeksplorasi kapabilitas dari SOVIA: 1. Melakukan pengisian data awal 2. Memilih produk asuransi yang sesuai kebutuhan 3. Mengisi data penerima manfaat dari produk 4. Melakukan verifikasi data Estimasi waktu pengisian kuesioner ini adalah 15 menit. Mohon sediakan waktu Anda untuk melakukan eksplorasi SOVIA hingga pengisian kuesioner. Saya sangat mengapresiasi dan berterima kasih atas bantuan Anda dalam pengisian kuesioner ini. Salam |
|    2. |            | Nama                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

|    | Bagian 1 - Pertanyaan Umum   | Email                                                                                                                                         |
|----|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
|    | Bagian 1 - Pertanyaan Umum   | Nomor Handphone                                                                                                                               |
|    | Bagian 1 - Pertanyaan Umum   | Jenis Kelamin                                                                                                                                 |
|    | Bagian 1 - Pertanyaan Umum   | Usia                                                                                                                                          |
|    | Bagian 1 - Pertanyaan Umum   | Pekerjaan                                                                                                                                     |
|    | Bagian 1 - Pertanyaan Umum   | Apakah Anda memiliki asuransi swasta di luar asuransi wajib seperti BPJS?                                                                     |
|    | Bagian 1 - Pertanyaan Umum   | Apakah Anda pernah membeli asuransi secara online?                                                                                            |
|    | Bagian 1 - Pertanyaan Umum   | Apa saja jenis asuransi yang Anda miliki saat ini?                                                                                            |
|    | Bagian 1 - Pertanyaan Umum   | Setelah mengisi kuesioner ini akan dilakukan wawancara untuk mendalami jawaban Anda. Apakah Anda bersedia untuk mengikuti wawancara tersebut? |
| 3. | Bagian 2 - UEQ               | UEQ1: Menyusahkan - Menyenangkan                                                                                                              |
| 3. | Bagian 2 - UEQ               | UEQ2: Tak dapat dipahami - Dapat dipahami                                                                                                     |
| 3. | Bagian 2 - UEQ               | UEQ3: Kreatif - Monoton UEQ4: Mudah dipelajari - Sulit dipelajari                                                                             |
| 3. | Bagian 2 - UEQ               | UEQ5: Bermanfaat - Kurang bermanfaat                                                                                                          |
| 3. | Bagian 2 - UEQ               | UEQ6: Membosankan - Mengasyikkan                                                                                                              |
| 3. | Bagian 2 - UEQ               | UEQ7: Tidak menarik - Menarik                                                                                                                 |
| 3. | Bagian 2 - UEQ               | UEQ8: Tak dapat diprediksi - Dapat diprediksi                                                                                                 |
| 3. | Bagian 2 - UEQ               | UEQ9: Cepat - Lambat                                                                                                                          |
| 3. | Bagian 2 - UEQ               | UEQ10: Berdaya cipta - Konvensional                                                                                                           |
| 3. | Bagian 2 - UEQ               | UEQ11: Menghalangi - Mendukung                                                                                                                |
| 3. | Bagian 2 - UEQ               | UEQ12: Baik - Buruk                                                                                                                           |
| 3. | Bagian 2 - UEQ               | UEQ13: Rumit - Sederhana                                                                                                                      |
| 3. | Bagian 2 - UEQ               | UEQ14: Tidak disukai - Menggembirakan                                                                                                         |
| 3. | Bagian 2 - UEQ               | UEQ15: Lazim - Terdepan                                                                                                                       |
| 3. | Bagian 2 - UEQ               | UEQ16: Tidak nyaman - Nyaman                                                                                                                  |
| 3. | Bagian 2 - UEQ               | UEQ17: Aman - Tidak aman                                                                                                                      |
| 3. | Bagian 2 - UEQ               | UEQ18: Memotivasi - Tidak memotivasi                                                                                                          |
| 3. | Bagian 2 - UEQ               | UEQ19: Memenuhi ekspektasi - Tidak memenuhi ekspektasi                                                                                        |
| 3. | Bagian 2 - UEQ               | UEQ20: Tidak efisien - Efisien                                                                                                                |
| 3. | Bagian 2 - UEQ               | UEQ21: Jelas - Membingungkan                                                                                                                  |

|    |            | UEQ22: Tidak praktis - Praktis                                              |
|----|------------|-----------------------------------------------------------------------------|
|    |            | UEQ23: Terorganisasi - Berantakan                                           |
|    |            | UEQ24: Atraktif - Tidak atraktif                                            |
|    |            | UEQ25: Ramah Pengguna - Tidak ramah pengguna                                |
|    |            | UEQ26: Konservatif - Inovatif                                               |
| 3. | Bagian 3 - | Karakter chatbot realistis dan menarik ketika digunakan                     |
| 3. | CUQ        | Chatbot terkesan terlalu robotik                                            |
| 3. |            | Chatbot memberi sambutan pada awal komunikasi                               |
| 3. |            | Chatbot terkesan tidak bersahabat                                           |
| 3. |            | Chatbot mampu menjelaskan ruang lingkup dan tujuannya dengan baik           |
| 3. |            | Chatbot tidak menunjukkan tujuan penggunaannya                              |
| 3. |            | Chatbot mudah untuk dioperasikan                                            |
| 3. |            | Orang mudah bingung ketika menggunakan chatbot                              |
| 3. |            | Chatbot memahami saya dengan baik                                           |
| 3. |            | Chatbot tidak mampu membaca sebagian besar input saya                       |
| 3. |            | Tanggapan Chatbot bermanfaat, tepat dan informatif                          |
| 3. |            | Tanggapan Chatbot tidak relevan                                             |
| 3. |            | Chatbot dapat menangani semua jenis keluhan pengguna dengan baik            |
| 3. |            | Chatbot tidak dapat menangani kesalahan apa pun dari pengguna               |
| 3. |            | Chatbot sangat mudah digunakan                                              |
| 3. |            | Chatbot sangat kompleks digunakan                                           |
| 4. | Bagian 4 - | Berikan komentar Anda secara umum terkait chatbot SOVIA                     |
| 4. | Open-Ended | Apa saja kesulitan yang Anda alami saat menggunakan fitur chatbot tersebut? |
| 4. | Quesions   | Bagaimana pendapat Anda terkait tampilan fitur chatbot tersebut?            |

Lampiran 9 Daftar Permasalahan yang ditemukan dari Usability Testing

|   No | Kategori                                | Kode   | Permasalahan                                                                                                                                         |
|------|-----------------------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------|
|   1. | Accessibility and Compatibility         | KU1    | Fitur Tanya SOVIA tidak berfungsi dan bisa diarahkan untuk berfungsi fungsi tanya jawab yang lebih interaktif                                        |
|   1. | Accessibility and Compatibility         | KU2    | Hasil produk rekomendasi muncul terlalu lama                                                                                                         |
|   2. | Heading, Titles and Labels              | KU3    | Pada halaman verifikasi, heading seperti "Informasi Produk" tidak terlihat berbeda dengan text field dan dikira bisa diketik                         |
|   3. | Organisation of Information and Content | KU4    | Chat sebelum pertanyaan total pengeluaran per bulan terlalu panjang dan tidak berhubungan dengan pertanyaan mengenai pengeluaran.                    |
|   3. | Organisation of Information and Content | KU5    | Informasi mengenai asuransi dan istilah asuransi (seperti tertanggung, ahli waris, dll) tidak ada                                                    |
|   3. | Organisation of Information and Content | KU6    | Penjelasan mengenai produk yang direkomendasikan tidak tersedia                                                                                      |
|   3. | Organisation of Information and Content | KU7    | Chatbot tidak ada menginformasikan jaminan keamanan terhadap data sensitif yang ditanyakan                                                           |
|   3. | Organisation of Information and Content | KU8    | Pertanyaan nama dan jenis kelamin tidak perlu sebelum pengguna ditanyakan sudah punya akun atau belum                                                |
|   3. | Organisation of Information and Content | KU9    | Tidak ada informasi jenis produk asuransi pada box produk rekomendasi (jiwa, kesehataan, dll)                                                        |
|   3. | Organisation of Information and Content | KU10   | Tidak ada informasi masa pertanggungan pada produk rekomendasi                                                                                       |
|   3. | Organisation of Information and Content | KU11   | Tidak ada informasi batasan cakupan usia                                                                                                             |
|   3. | Organisation of Information and Content | KU12   | Informasi untuk tertanggung dibawah 17 tahun mohon memasukkan NIK membingungkan dan tidak sesuai padahal telah mengisi tanggal lahir diatas 17 tahun |
|   3. | Organisation of Information and Content | KU13   | Tidak ada perintah diatas chatbot yang menandakan checkbox bisa dipilih                                                                              |
|   3. | Organisation of Information and Content | KU14   | Tidak ada informasi durasi pembayaran dari harga yang muncul (apakah bulanan atau sekali bayar)                                                      |

|   No | Kategori                   | Kode   | Permasalahan                                                                                                               |
|------|----------------------------|--------|----------------------------------------------------------------------------------------------------------------------------|
|      |                            | KU15   | Pengisian informasi detail pembayaran terpisah dari pemilihan metode pembayaran                                            |
|      |                            | KU16   | Chatbot tidak bisa menjawab pertanyaan seperti ke customer service                                                         |
|      |                            | KU17   | Informasi tanggal lahir terlalu sensitif, lebih prefer pengisian usia                                                      |
|      |                            | KU18   | Diberikan pilihan kendaraan mobil, namun asuransi yang direkomendasikan tidak ada perlindungan mobil atau kecelakaan mobil |
|      |                            | KU19   | Tidak ada informasi fungsi dan tujuan dari SOVIA diawal                                                                    |
|      |                            | KU20   | Tidak ada informasi mengenai produk Sequis Online diawal                                                                   |
|      |                            | KU21   | Tidak ada informasi jaminan keamanan dari data yang ditanyakan                                                             |
|      |                            | KU22   | Informasi "Alamat akan digunakan untuk pengiriman polis" tidak terbaca.                                                    |
|   4. | Page Layout and Navigation | KU23   | Fitur Rekomendasi Produk Lain tidak menampilkan produk yang berbeda                                                        |
|   4. | Page Layout and Navigation | KU24   | Posisi checklist diatas syarat dan ketentuan yang membingungkan karena dicek dulu tanpa baca isi syarat dan ketentuan      |
|   4. | Page Layout and Navigation | KU25   | Kecamatan dan kelurahan tidak bisa otomatis terisi setelah isi kode pos                                                    |
|   4. | Page Layout and Navigation | KU26   | History chat hilang setelah berhasil login                                                                                 |
|   4. | Page Layout and Navigation | KU27   | Perubahan Rekomendasi Produk Lain tidak muncul pada history chat                                                           |
|   5. | Screen-based controls      | KU28   | Setelah memilih Lanjutkan pada pop-up pengisian alamat, chat tidak langsung terkirim dan harus diklik Send lagi            |
|   5. | Screen-based controls      | KU29   | Fitur Pilih Produk Lain dan Rekomendasi Produk Lain yang tidak berfungsi sehingga tidak tahu perbedaannya                  |
|   6. |                            | KU30   | Pemilihan tahun lahir harus memilih tahun lebih dari 3 kali klik                                                           |

|   No | Kategori                  | Kode   | Permasalahan                                                                                                                            |
|------|---------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------|
|   7. | Scrolling, Paging and     | KU31   | Arrow dan pilihan jenis tertanggung menyulitkan untuk memilih jenis tertanggung yang tepat                                              |
|      | Links                     | KU32   | Link ringkasan produk tidak terllihat seperti link                                                                                      |
|      | Text Appearance and Lists | KU33   | Pilihan produk tambahan (Super Motor Protection/Super Holiday Protection) tidak terlihat bisa dipilih                                   |
|      |                           | KU34   | Checklist verifikasi terlalu banyak dan tampilan dalam radio button yang dikira hanya pilih salah satu                                  |
|      |                           | KU35   | Pesan validasi KTP harus 16 digit hanya muncul sesaat dan hampir tidak terlihat                                                         |
|      |                           | KU36   | Saat pengisian tanggal lahir muncul pesan: "Informasi usia masuk mulai usia 6-65 tahun" yang tidak terlihat jelas                       |
|      |                           | KU37   | Tampilan checkbox yang abu-abu tidak seperti bisa dipilih                                                                               |
|      |                           | KU38   | Tampilan checkbox untuk metode pembayaran menggunakan input type yang sama dengan checkbox verifikasi namun hanya bisa milih salah satu |
|      |                           | KU39   | Font pada checklist verifikasi terlalu kecil dan berbeda dengan ukuran font data yang lain                                              |
|      |                           | KU40   | Pesan validasi: NIK harus diantara 16 dan 16 digit membingungkan                                                                        |

Lampiran 10 Alur Percakapan Pembelian Pengguna Lama

|   No | Percakapan                                                                                                            | Input                      | Keterangan         | Data                      |
|------|-----------------------------------------------------------------------------------------------------------------------|----------------------------|--------------------|---------------------------|
|    1 | Saya ingin beli asuransi                                                                                              |                            |                    |                           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Pilihan:                   |                    | Tujuan Asuransi           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Saya sendiri               | Lanjut ke tahap 11 |                           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Ayah Saya                  | Lanjut ke tahap 3  |                           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Ibu Saya                   | Lanjut ke tahap 3  |                           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Saudara Laki-laki Saya     | Lanjut ke tahap 3  |                           |
|    2 | Untuk siapakah perlindungan super ini?                                                                                | Saudara Perempuan Saya     | Lanjut ke tahap 3  |                           |
|    3 | Saya mau beli asuransi untuk Ayah Saya                                                                                |                            |                    |                           |
|    4 | Siapa nama Ayah kamu?                                                                                                 | Text Field                 |                    | Nama Tertanggung          |
|    5 | Nama Ayah saya Marco                                                                                                  |                            |                    |                           |
|    6 | Kapan Ayah kamu lahir?                                                                                                | Datepicker                 |                    | Tanggal Lahir Tertanggung |
|    7 | Tanggal lahir Ayah saya 23 Juni 1965                                                                                  |                            |                    |                           |
|    8 | Silahkan masukkan no KTP Ayah kamu                                                                                    | Text Field                 |                    | No KTP Tertanggung        |
|    9 | Jika tertanggung dibawah 17 Tahun, mohon untuk memasukkan nomor NIK yang tertera pada KK (Kartu Keluarga)             |                            |                    |                           |
|   10 | No KTP Ayah saya 12345678900987654                                                                                    |                            |                    |                           |
|   11 | Terima kasih Stephanie!                                                                                               |                            |                    |                           |
|   11 | Saya sedang mencari perlindungan super yang cocok untuk kamu 🗃                                                        |                            |                    |                           |
|   11 | Untuk orang-orang berjiwa muda dan petualang seperti kamu, produk Super Safe + Super Motor Bronze Plan paling sesuai! |                            |                    |                           |
|   11 | Kamu mau mengambil perlindungan super ini?                                                                            | Pilihan:                   |                    |                           |
|   11 | Kamu mau mengambil perlindungan super ini?                                                                            | Ambil                      | Lanjut ke tahap 12 |                           |
|   11 | Kamu mau mengambil perlindungan super ini?                                                                            | Rekomendasikan Produk Lain | Lanjut ke tahap 21 |                           |
|   11 | Kamu mau mengambil perlindungan super ini?                                                                            | Jelaskan Produk Ini        | Lanjut ke tahap 22 |                           |

|    |                                                                                    | Tidak Sekarang                | Lanjut ke tahap 20                         |                          |
|----|------------------------------------------------------------------------------------|-------------------------------|--------------------------------------------|--------------------------|
| 12 | Saya mau ambil                                                                     |                               |                                            |                          |
| 13 | Pilihan super, Stephanie! 👍                                                       |                               |                                            |                          |
|    | Perlindungan Super Safe + Super Motor Bronze Plan kamu sudah tersimpan             |                               |                                            |                          |
|    | Selanjutnya saya butuh data terkait ahli waris untuk melanjutkan proses pembelian. |                               |                                            |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Pilihan:                      |                                            |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Saya Sendiri                  | Lanjut ke tahap 19                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Istri Tertanggung             | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Ibu Tertanggung               | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Ayah Tertanggung              | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Anak Laki-laki Tertanggung    | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Anak Perempuan Tertanggung    | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Saudara Laki-laki Tertanggung | Lanjut ke tahap 14                         |                          |
|    | Siapa yang akan menjadi ahli waris dari tertanggung?                               | Saudara Perempuan Tertanggung | Lanjut ke tahap 14                         |                          |
| 14 | Ahli waris adalah Ayah Tertanggung                                                 |                               |                                            |                          |
| 15 | Siapa nama ahli waris?                                                             | Text Field                    |                                            | Nama Ahli Waris          |
| 16 | Nama ahli waris adalah John                                                        |                               |                                            |                          |
| 17 | Silahkan masukkan tanggal lahir ahli waris                                         | Datepicker                    |                                            | Tanggal Lahir Ahli Waris |
| 18 | Tanggal lahir ahli waris 23 Juni 1940                                              |                               |                                            |                          |
| 19 | Satu langkah lagi untuk bisa jalani hidup super kamu Stephanie!                    | Pilihan:                      |                                            |                          |
|    | Sebelum melakukan pembayaran silahkan klik tombol ini untuk verifikasi             | Verifikasi                    | Lanjut ke halaman Verfikasi dan Pembayaran |                          |

|    |                                                                                                                                                                                          | Jangan Sekarang            | Lanjut ke tahap 20   |    |
|----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------------|----|
| 20 | Oke Stephanie. Data Pesanan kamu telah tersimpan. Kamu dapat melanjutkan pesanan kapanpun kamu mau.                                                                                      |                            |                      |    |
|    | Terima kasih Stephanie!                                                                                                                                                                  |                            |                      |    |
|    | --AKHIR PERCAKAPAN--                                                                                                                                                                     |                            |                      |    |
|    | Untuk orang-orang berjiwa muda dan petualang seperti kamu, produk Super Safe + Super Motor Bronze Plan paling sesuai!                                                                    |                            |                      | 21 |
|    | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Pilihan:                   |                      |    |
|    | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Ambil                      | Lanjut ke tahap 12   |    |
|    | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Rekomendasikan Produk Lain | Ulangi tahap 21      |    |
|    | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Jelaskan Produk Ini        | Lanjut ke tahap 22   |    |
|    | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Tidak Sekarang             | Lanjut ke tahap 20   |    |
| 22 | Oke Stephanie                                                                                                                                                                            |                            |                      |    |
| 22 | Super Safe + Super Motor BRONZE termasuk asuransi kecelakaan diri dengan manfaat tambahan asuransi kecelakaan bermotor.                                                                  |                            |                      |    |
| 22 | Produk rekomendasi ini memberikan perlindungan atas risiko biaya medis, meninggal dunia dan cacat total & tetap yang disebab kecelakaan. Klik link berikut untuk informasi lebih lengkap |                            |                      |    |
| 22 | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Pilihan:                   |                      |    |
| 22 | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Ambil                      | Lanjut ke tahap 12   |    |
| 22 | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Tidak Sekarang             | Lanjut ke tahap 20   |    |

Keterangan:

Teks Pesan atau aksi yang disampaikan oleh pengguna Pesan yang disampaikan oleh chatbot SOVIA Contoh data yang diinput pengguna

Lampiran 11 Alur Percakapan Pembelian Pengguna Baru

|   No | Percakapan                                                                  | Input                  | Keterangan         | Data                             |
|------|-----------------------------------------------------------------------------|------------------------|--------------------|----------------------------------|
|    1 | Saya ingin beli asuransi                                                    |                        |                    |                                  |
|    2 | Oke Stephanie. Saya akan bantu kamu untuk membeli proses pembelian asuransi |                        |                    |                                  |
|      | Boleh saja tahu jenis kelamin kamu?                                         | Pilihan:               |                    | Jenis Kelamin Pemegang Polis     |
|      |                                                                             | Perempuan              |                    |                                  |
|      |                                                                             | Laki-laki              |                    |                                  |
|    3 | Saya adalah Perempuan                                                       |                        |                    |                                  |
|    4 | Silahkan masukkan alamat email kamu                                         | Text Field             |                    | Email Pemegang Polis             |
|    5 | stephanie@gmail.com                                                         |                        |                    |                                  |
|    6 | Kapankah kamu lahir?                                                        | Datepicker             |                    | Tanggal Lahir Pemegang Polis     |
|    7 | Tanggal lahir saya 23 Juni 1990                                             |                        |                    |                                  |
|    8 | Apakah kamu sudah menikah?                                                  | Pilihan:               |                    | Status Pernikahan Pemegang Polis |
|      |                                                                             | Sudah                  | Lanjut ke tahap 9  |                                  |
|      |                                                                             | Belum                  | Lanjut ke tahap 11 |                                  |
|    9 | Saya sudah menikah                                                          |                        |                    |                                  |
|   10 | Untuk siapakah perlindungan super ini?                                      | Pilihan:               |                    | Tujuan Asuransi                  |
|      |                                                                             | Saya sendiri           | Lanjut ke tahap 20 |                                  |
|      |                                                                             | Suami Saya             | Lanjut ke tahap 13 |                                  |
|      |                                                                             | Anak Laki-laki Saya    | Lanjut ke tahap 13 |                                  |
|      |                                                                             | Anak Perempuan Saya    | Lanjut ke tahap 13 |                                  |
|      |                                                                             | Ayah Saya              | Lanjut ke tahap 13 |                                  |
|      |                                                                             | Ibu Saya               | Lanjut ke tahap 13 |                                  |
|      |                                                                             | Saudara Laki-laki Saya | Lanjut ke tahap 13 |                                  |

![Image](Contoh%20KA%20tentang%20UI%20UX%20-%20Corry%20Elsa%20Noviyanti_artifacts/image_000075_25580f2e2b63998d14f225021aa66865fabaef78c11e4946014999c10c1f6c63.png)

|   No | Percakapan                                                                                                                            | Input                  | Keterangan         | Data                                 |
|------|---------------------------------------------------------------------------------------------------------------------------------------|------------------------|--------------------|--------------------------------------|
|   11 | Saya belum menikah                                                                                                                    | Saudara Perempuan Saya | Lanjut ke tahap 13 |                                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Pilihan:               |                    | Tujuan Asuransi                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Saya sendiri           | Lanjut ke tahap 20 |                                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Ayah Saya              | Lanjut ke tahap 13 |                                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Ibu Saya               | Lanjut ke tahap 13 |                                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Saudara Laki-laki Saya | Lanjut ke tahap 13 |                                      |
|   12 | Untuk siapakah perlindungan super ini?                                                                                                | Saudara Perempuan Saya | Lanjut ke tahap 13 |                                      |
|   13 | Saya mau beli asuransi untuk Ayah Saya                                                                                                |                        |                    |                                      |
|   14 | Siapa nama Ayah kamu?                                                                                                                 | Text Field             |                    | Nama Tertanggung                     |
|   15 | Nama Ayah saya Marco                                                                                                                  |                        |                    |                                      |
|   16 | Kapan Ayah kamu lahir?                                                                                                                | Datepicker             |                    | Tanggal Lahir Tertanggung            |
|   17 | Tanggal lahir Ayah saya 23 Juni 1965                                                                                                  |                        |                    |                                      |
|   18 | Silahkan masukkan no KTP Ayah kamu                                                                                                    | Text Field             |                    | No KTP Tertanggung                   |
|   18 | Jika tertanggung dibawah 17 Tahun, mohon untuk memasukkan nomor NIK yang tertera pada KK (Kartu Keluarga)                             |                        |                    |                                      |
|   19 | No KTP Ayah saya 12345678900987654                                                                                                    |                        |                    |                                      |
|   20 | Agar saya bisa memilih perlindungan super yang sesuai untuk kamu, saya perlu tahu berapa perkiraan total pengeluaranmu dalam sebulan. | Pilihan:               |                    | Pengeluaran per Bulan Pemegang Polis |
|   20 | Saya pasti merahasiakan informasi penting ini 🔐                                                                                      | 1-3 juta               | Lanjut ke tahap 21 |                                      |
|   20 | Saya pasti merahasiakan informasi penting ini 🔐                                                                                      | 3-6 juta               | Lanjut ke tahap 21 |                                      |
|   20 | Saya pasti merahasiakan informasi penting ini 🔐                                                                                      | 6-10 juta              | Lanjut ke tahap 21 |                                      |
|   20 | Saya pasti merahasiakan informasi penting ini 🔐                                                                                      | 10 juta ke atas        | Lanjut ke tahap 21 |                                      |
|   21 | Total pengeluaran saya 3-6 juta per bulan                                                                                             |                        |                    |                                      |
|   22 | Di waktu senggang, apa yang biasanya kamu lakukan?                                                                                    | Pilihan:               |                    | Hobi Pemegang Polis                  |
|   22 | Di waktu senggang, apa yang biasanya kamu lakukan?                                                                                    | Bersantai di rumah     | Lanjut ke tahap 23 |                                      |

|   No | Percakapan                                                                                                            | Input Jalan-jalan bersama   | Keterangan         | Data                         |
|------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------|--------------------|------------------------------|
|   23 | Saya suka bersantai dirumah                                                                                           | teman/keluarga              | Lanjut ke tahap 23 |                              |
|   24 | Transportasi apa yang biasanya kamu gunakan saat bepergian?                                                           | Pilihan:                    |                    |                              |
|   24 | Transportasi apa yang biasanya kamu gunakan saat bepergian?                                                           | Mobil                       | Lanjut ke tahap 25 | Transportasi Pemegang Polis  |
|   24 | Transportasi apa yang biasanya kamu gunakan saat bepergian?                                                           | Motor                       | Lanjut ke tahap 25 |                              |
|   24 | Transportasi apa yang biasanya kamu gunakan saat bepergian?                                                           | Transportasi Umum           | Lanjut ke tahap 25 |                              |
|   25 | Saya suka naik mobil                                                                                                  |                             |                    |                              |
|   26 | Terima kasih Stephanie!                                                                                               |                             |                    |                              |
|   26 | Saya sedang mencari perlindungan super yang cocok untuk kamu 🗃                                                        |                             |                    |                              |
|   26 | Untuk orang-orang berjiwa muda dan petualang seperti kamu, produk Super Safe + Super Motor Bronze Plan paling sesuai! |                             |                    |                              |
|   26 | Kamu mau mengambil perlindungan super ini?                                                                            | Pilihan:                    |                    |                              |
|   26 | Kamu mau mengambil perlindungan super ini?                                                                            | Ambil                       | Lanjut ke tahap 27 |                              |
|   26 | Kamu mau mengambil perlindungan super ini?                                                                            | Rekomendasikan Produk Lain  | Lanjut ke tahap 45 |                              |
|   26 | Kamu mau mengambil perlindungan super ini?                                                                            | Jelaskan Produk Ini         | Lanjut ke tahap 44 |                              |
|   26 | Kamu mau mengambil perlindungan super ini?                                                                            | Tidak Sekarang              | Lanjut ke tahap 43 |                              |
|   27 | Saya mau ambil                                                                                                        |                             |                    |                              |
|   28 | Pilihan super, Stephanie! 👍                                                                                          |                             |                    |                              |
|   28 | Perlindungan Super Safe + Super Motor Bronze Plan kamu sudah tersimpan                                                |                             |                    |                              |
|   28 | Selanjutnya saya butuh data pribada kamu untuk melanjutkan proses pembelian.                                          |                             |                    |                              |
|   28 | Masukkan no. telp yang dapat dihubungi                                                                                | Text Field                  |                    | Nomor telepon Pemegang Polis |
|   29 | No telepon saya 089898989898                                                                                          |                             |                    |                              |

|   No | Percakapan                                                             | Input                         | Keterangan         | Data                      |
|------|------------------------------------------------------------------------|-------------------------------|--------------------|---------------------------|
|   30 | Masukkan nomor KTP Anda                                                | Text Field                    |                    | No KTP Pemegang Polis     |
|   31 | No KTP saya 1111222233334444                                           |                               |                    |                           |
|   32 | Tuliskan alamat lengkap tempat tinggal anda sekarang                   | Text Field                    |                    | Alamat Pemegang Polis     |
|   33 | Alamat saya Jalan Sudirman Kecamatan Setiabudi Kelurahan Karet Jakarta |                               |                    |                           |
|   34 | Di mana kamu lahir?                                                    | Text Field                    |                    | Kota Lahir Pemegang Polis |
|   35 | Saya lahir di Jakarta                                                  |                               |                    |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Pilihan:                      |                    | Relasi Ahli Waris         |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Saya Sendiri                  | Lanjut ke tahap 42 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Istri Tertanggung             | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Ibu Tertanggung               | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Ayah Tertanggung              | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Anak Laki-laki Tertanggung    | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Anak Perempuan Tertanggung    | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Saudara Laki-laki Tertanggung | Lanjut ke tahap 37 |                           |
|   36 | Siapa yang akan menjadi ahli waris dari tertanggung?                   | Saudara Perempuan Tertanggung | Lanjut ke tahap 37 |                           |
|   37 | Ahli waris adalah Ayah Tertanggung                                     |                               |                    |                           |
|   38 | Siapa nama ahli waris?                                                 | Text Field                    |                    | Nama Ahli Waris           |
|   39 | Nama ahli waris adalah John                                            |                               |                    |                           |
|   40 | Silahkan masukkan tanggal lahir ahli waris                             | Datepicker                    |                    | Tanggal Lahir Ahli Waris  |
|   41 | Tanggal lahir ahli waris 23 Juni 1940                                  |                               |                    |                           |
|   42 | Satu langkah lagi untuk bisa jalani hidup super kamu Stephanie!        | Pilihan:                      |                    |                           |

|   No | Percakapan                                                                                                                                                                               | Input                      | Keterangan                                 | Data   |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|--------------------------------------------|--------|
|      | Sebelum melakukan pembayaran silahkan klik tombol ini untuk verifikasi                                                                                                                   | Verifikasi                 | Lanjut ke halaman Verfikasi dan Pembayaran |        |
|      |                                                                                                                                                                                          | Jangan Sekarang            | Lanjut ke tahap 43                         |        |
|   43 | Oke Stephanie. Data Pesanan kamu telah tersimpan. Kamu dapat melanjutkan pesanan kapanpun kamu mau.                                                                                      |                            |                                            |        |
|      | Terima kasih Stephanie!                                                                                                                                                                  |                            |                                            |        |
|      | --AKHIR PERCAKAPAN--                                                                                                                                                                     |                            |                                            |        |
|   44 | Oke Stephanie                                                                                                                                                                            |                            |                                            |        |
|      | Super Safe + Super Motor BRONZE termasuk asuransi kecelakaan diri dengan manfaat tambahan asuransi kecelakaan bermotor.                                                                  |                            |                                            |        |
|      | Produk rekomendasi ini memberikan perlindungan atas risiko biaya medis, meninggal dunia dan cacat total & tetap yang disebab kecelakaan. Klik link berikut untuk informasi lebih lengkap |                            |                                            |        |
|      | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Pilihan:                   |                                            |        |
|      |                                                                                                                                                                                          | Ambil                      | Lanjut ke tahap 28                         |        |
|      |                                                                                                                                                                                          | Tidak Sekarang             | Lanjut ke tahap 43                         |        |
|   45 | Untuk orang-orang berjiwa muda dan petualang seperti kamu, produk Super Safe + Super Motor Bronze Plan paling sesuai!                                                                    |                            |                                            |        |
|      | Kamu mau mengambil perlindungan super ini?                                                                                                                                               | Pilihan:                   |                                            |        |
|      |                                                                                                                                                                                          | Ambil                      | Lanjut ke tahap 28                         |        |
|      |                                                                                                                                                                                          | Rekomendasikan Produk Lain | Ulangi tahap 45                            |        |
|      |                                                                                                                                                                                          | Jelaskan Produk Ini        | Lanjut ke tahap 44                         |        |
|      |                                                                                                                                                                                          | Tidak Sekarang             | Lanjut ke tahap 43                         |        |

Keterangan:

Pesan atau aksi yang disampaikan oleh pengguna

Teks Pesan yang disampaikan oleh chatbot SOVIA Contoh data yang diinput pengguna

Lampiran 12 Alur Percakapan Tanya Jawab Chatbot SOVIA

|   No | Percakapan                                                                                   | Input                                          | Keterangan         | Data   |
|------|----------------------------------------------------------------------------------------------|------------------------------------------------|--------------------|--------|
|    1 | Saya ingin bertanya dengan SOVIA                                                             |                                                |                    |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Pilihan:                                       |                    |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Pertanyaan terkait Asuransi                    | Lanjut ke tahap 4  |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Terkait Asuransi Online dari Super You         | Lanjut ke tahap 6  |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Persyaratan Asuransi Online                    | Lanjut ke tahap 8  |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Proses Beli Asuransi Super You                 | Lanjut ke tahap 10 |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Proses Bayar Asuransi Super You                | Lanjut ke tahap 12 |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Terkait Akun dan Polis                         | Lanjut ke tahap 14 |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Cara Klaim Asuransi                            | Lanjut ke tahap 16 |        |
|    2 | Oke Stephanie. Topik apa yang ingin Anda tanyakan?                                           | Pertanyaan saya tidak ada dalam pilihan topik  | Lanjut ke tahap 18 |        |
|    3 | --Pengguna memilih topik pertanyaan--                                                        |                                                |                    |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Pilihan:                                       |                    |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah itu asuransi?                           | Lanjut ke tahap 27 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah itu premi asuransi?                     | Lanjut ke tahap 28 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah itu polis asuransi?                     | Lanjut ke tahap 29 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apa perbedaaan pemegang polis dan tertanggung? | Lanjut ke tahap 30 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah itu uang pertanggungan?                 | Lanjut ke tahap 31 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah itu ahli waris?                         | Lanjut ke tahap 32 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Apa itu klaim?                                 | Lanjut ke tahap 33 |        |
|    4 | Untuk pertanyaan tentang asuransi ada 7 pilihan. Silakan pilih pertanyaan yang kamu butuhkan | Pertanyaan saya tidak ada dalam pilihan        | Lanjut ke tahap 18 |        |
|    5 | --Pengguna memilih topik pertanyaan--                                                        |                                                |                    |        |

|   No | Percakapan                                                                                                            | Input                                                                                      | Keterangan         | Data   |
|------|-----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|--------------------|--------|
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pilihan:                                                                                   |                    |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apa itu Asuransi Online?                                                                   | Lanjut ke tahap 34 |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apa perbedaan Asuransi Online dengan asuransi lain?                                        | Lanjut ke tahap 35 |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apa kelebihan membeli Asuransi Online?                                                     | Lanjut ke tahap 36 |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apa saja produk asuransi yang ditawarkan Super You?                                        | Lanjut ke tahap 37 |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Mengapa beli Asuransi Online Super You?                                                    | Lanjut ke tahap 38 |        |
|    6 | Untuk pertanyaan terkait asuransi online dari Super You ada 5 pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pertanyaan saya tidak ada dalam pilihan                                                    | Lanjut ke tahap 18 |        |
|    7 | --Pengguna memilih topik pertanyaan--                                                                                 |                                                                                            |                    |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pilihan:                                                                                   |                    |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Siapakah yang berhak menjadi Pemegang Polis? Apa perlu persyaratan asuransi tertentu?      | Lanjut ke tahap 39 |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Siapakah yang dimaksud sebagai Tertanggung? Apakah memerlukan persyarat asuransi tertentu? | Lanjut ke tahap 40 |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah saya dapat membeli asuransi Super You untuk keluarga?                               | Lanjut ke tahap 41 |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apakah saya dapat membeli asuransi dari Super You atas nama kawan, rekan, atau pegawai?    | Lanjut ke tahap 42 |        |
|    8 | Untuk pertanyaan tentang syarat asuransi online ada 4 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pertanyaan saya tidak ada dalam pilihan                                                    | Lanjut ke tahap 18 |        |
|    9 | --Pengguna memilih topik pertanyaan--                                                                                 |                                                                                            |                    |        |
|   10 |                                                                                                                       | Pilihan:                                                                                   |                    |        |

|   No | Percakapan                                                                                                                   | Input                                                                                                                               | Keterangan         | Data   |
|------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|--------------------|--------|
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Saya belum mengetahui Produk Asuransi yang sesuai bagi saya.                                                                        | Lanjut ke tahap 43 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Bagaimana cara untuk beli asuransi dari Super You?                                                                                  | Lanjut ke tahap 44 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Mengapa saya wajib input nama dan usia ketika membeli produk asuransi?                                                              | Lanjut ke tahap 45 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Apakah saya dapat beli berbagai produk perlindungan dalam sekali transaksi?                                                         | Lanjut ke tahap 46 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Apakah terdapat nilai minimum Premi Asuransi dari produk perlindungan saya?                                                         | Lanjut ke tahap 47 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Apakah terdapat nilai maksimum Uang Pertanggungan dari produk perlindungan saya?                                                    | Lanjut ke tahap 48 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Apakah saya dapat mengganti Uang Pertanggungan atau mengganti nilai Premi Asuransi sesudah membeli?                                 | Lanjut ke tahap 49 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Saya pernah membeli produk asuransi dari Super You. Apakah saya dapat menambah produk perlindungan lain pada transaksi selanjutnya? | Lanjut ke tahap 50 |        |
|      | Untuk pertanyaan tentang pembelian asuransi Super You ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan  | Pertanyaan saya tidak ada dalam pilihan                                                                                             | Lanjut ke tahap 18 |        |
|   11 | --Pengguna memilih topik pertanyaan--                                                                                        |                                                                                                                                     |                    |        |
|   12 | Untuk pertanyaan tentang pembayaran asuransi Super You ada 7 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pilihan:                                                                                                                            |                    |        |
|   12 | Untuk pertanyaan tentang pembayaran asuransi Super You ada 7 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Metode pembayaran yang ada pada Super You                                                                                           | Lanjut ke tahap 51 |        |

|   No | Percakapan                                                                                                                             | Input                                                                                      | Keterangan         | Data   |
|------|----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|--------------------|--------|
|      |                                                                                                                                        | Apakah saya dapat mengubah mode pembayaran (dari bulanan menjadi tahunan atau sebaliknya)? | Lanjut ke tahap 52 |        |
|      |                                                                                                                                        | Bagaimana cara membayar dari ATM?                                                          | Lanjut ke tahap 53 |        |
|      |                                                                                                                                        | Bagaimana cara membayar dari Indomaret?                                                    | Lanjut ke tahap 54 |        |
|      |                                                                                                                                        | Bagaimana cara membayar dengan Kartu Kredit?                                               | Lanjut ke tahap 55 |        |
|      |                                                                                                                                        | Bagaimana cara membayar dengan GoPay?                                                      | Lanjut ke tahap 56 |        |
|      |                                                                                                                                        | Saya ingin mengganti metode pembayaran.                                                    | Lanjut ke tahap 57 |        |
|      |                                                                                                                                        | Pertanyaan saya tidak ada dalam pilihan                                                    | Lanjut ke tahap 18 |        |
|   13 | --Pengguna memilih topik pertanyaan--                                                                                                  |                                                                                            |                    |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Pilihan:                                                                                   |                    |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Apa itu My Account?                                                                        | Lanjut ke tahap 58 |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Bagaimana cara masuk ke halaman My Account?                                                | Lanjut ke tahap 59 |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Saya telah membeli perlindungan Super You, namun saya belum menerima e-polis.              | Lanjut ke tahap 60 |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Bagaimana cara mengubah password atau kata sandi?                                          | Lanjut ke tahap 61 |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Saya tak dapat mengingat password atau kata sandi saya.                                    | Lanjut ke tahap 62 |        |
|   14 | Untuk pertanyaan tentang pengaturan akun dan data polis asuransi ada 8 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan | Bagaimana mengubah data kartu kredit saya?                                                 | Lanjut ke tahap 63 |        |

|   No | Percakapan                                                                                                                                                                                            | Input                                                                                                                           | Keterangan         | Data   |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|--------------------|--------|
|      |                                                                                                                                                                                                       | Apakah saya dapat mengubah Ahli Waris?                                                                                          | Lanjut ke tahap 64 |        |
|      |                                                                                                                                                                                                       | Saya ingin melakukan pembatalan dari polis saya.                                                                                | Lanjut ke tahap 65 |        |
|      |                                                                                                                                                                                                       | Pertanyaan saya tidak ada dalam pilihan                                                                                         | Lanjut ke tahap 18 |        |
|   15 | --Pengguna memilih topik pertanyaan--                                                                                                                                                                 |                                                                                                                                 |                    |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Pilihan:                                                                                                                        |                    |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Kapan saya dapat mengajukan klaim asuransi yang saya miliki?                                                                    | Lanjut ke tahap 66 |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Apa daftar data, dokumen dan formulir yang wajib ada ketika klaim dari asuransi?                                                | Lanjut ke tahap 67 |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Saya telah memiliki polis asuransi diluar Super You. Apakah mungkin saya dapat memasukkan klaim lebih dari satu (double claim)? | Lanjut ke tahap 68 |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Apa saya perlu memasukkan dokumen asli ketika mengajukan klaim dari asuransi?                                                   | Lanjut ke tahap 69 |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Apa saya dapat memasukkan klaim asuransi dari luar negeri?                                                                      | Lanjut ke tahap 70 |        |
|   16 | Untuk pertanyaan tentang klaim asuransi ada 5 pilihan pertanyaan. Silakan pilih pertanyaan yang kamu butuhkan                                                                                         | Pertanyaan saya tidak ada dalam pilihan                                                                                         | Lanjut ke tahap 18 |        |
|   17 | --Pengguna memilih topik pertanyaan--                                                                                                                                                                 |                                                                                                                                 |                    |        |
|   18 | Mohon maaf Stephanie. Pertanyaan kamu tidak dapat dibantu sama SOVIA. Tapi jangan khawatir Super Team siap membantu kamu. Silahkan hubungi Super Team melalui chat Whatsapp pada nomor 0899-2325-566. |                                                                                                                                 |                    |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                       | Input               | Keterangan Data               |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-------------------------------|
|      | Jika kamu memilih untuk dibantu via telepon oleh tim Super You, kami siap membantu.                                                                                                                                                                                                                              |                     |                               |
|      | Silahkan masukkan alamat email kamu yang masih aktif                                                                                                                                                                                                                                                             | Text field          | Email untuk dihubungi         |
|   19 | Alamat Email saya stephanie@gmail.com                                                                                                                                                                                                                                                                            |                     |                               |
|   20 | Silahkan masukkan juga no telepon yang bisa Super Team hubungi                                                                                                                                                                                                                                                   | Text field          | Nomor telepon untuk dihubungi |
|   21 | Saya dapat dihubungi di 0899999999                                                                                                                                                                                                                                                                               |                     |                               |
|   22 | Kapan sebaiknya Super Team menghubungi kamu?                                                                                                                                                                                                                                                                     | Datepicker          | Tanggal untuk dihubungi       |
|   23 | Saya dapat dihubungi pada tanggal 20 Juni 2021                                                                                                                                                                                                                                                                   |                     |                               |
|   24 | Jam berapa kamu ingin dihubungi?                                                                                                                                                                                                                                                                                 | Pilihan:            | Waktu untuk dihubungi         |
|      |                                                                                                                                                                                                                                                                                                                  | Pagi Jam 08 - 12 AM |                               |
|      |                                                                                                                                                                                                                                                                                                                  | Sore Jam 1 - 5 PM   |                               |
|   25 | Saya dapat dihubungi pada pukul 08 - 12 AM                                                                                                                                                                                                                                                                       |                     |                               |
|   26 | Data Anda berhasil disimpan. Super Team akan menghubungi secepatnya.                                                                                                                                                                                                                                             |                     |                               |
|      | Terima kasih Stephanie                                                                                                                                                                                                                                                                                           |                     |                               |
|      | --AKHIR PERCAKAPAN--                                                                                                                                                                                                                                                                                             |                     |                               |
|   27 | Secara sederhana, definisi asuransi adalah persetujuan dua pihak antara Tertanggung dengan Penanggung. Tertanggung adalah pihak yang diproteksi oleh Super You serta Penanggung adalah Super You sebagai perusahaan yang menawarkan asuransi online. Perjanjian mencakup: a) Tertanggung membayar Premi Asuransi |                     |                               |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                  | Input         | Keterangan                                            | Data   |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | setiap bulan atau tahun kepada Penanggung dalam durasi disetujui, dan b) Jika risiko yang diproteksi seperti sakit, terjadi kecelakaan, mengalami meninggal dunia atau yang lain dialami Tertanggung dalam durasi yang disetujui, Penanggung wajib membayar Manfaat Asuransi berdasarkan Uang Pertanggungan yang disetujui. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   28 | Premi Asuransi merupakan nilai uang yang dibayar oleh Tertanggung atau Pemegang Polis ke pihak Penanggung. Premi dapat dibayar bulanan atau tahunan dalam durasi yang disetujui.                                                                                                                                            |               |                                                       |        |
|   28 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Pilihan:      |                                                       |        |
|   28 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   28 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                         | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   29 | Polis Asuransi berisi kesepakatan yang menjamin Tertanggung sebagai customer dari                                                                                                                                                                                                                                           |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Input         | Keterangan                                            | Data   |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Penanggung yaitu Super You. E-polis adalah jenis polis asuransi yang digunakan Super You                                                                                                                                                                                                                                                                                                                                                                          |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   30 | Orang yang membeli, membayar serta memegang Polis Asuransi disebut Pemegang Polis sedangkan orang yang diproteksi dalam Polis Asuransi disebut Tertanggung Misalnya: Anda beli perlindungan untuk diri sendiri. Hal ini menunjukkan bahwa pemegang polis dan tertanggung adalah satu individu yaitu Anda. Sedangkan ketika Anda beli asuransi untuk istri atau orang lain. Ini berarti Anda menjadi pemegang polis dan yang menjadi Tertanggung adalah istri Anda |               |                                                       |        |
|   30 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Pilihan:      |                                                       |        |
|   30 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   30 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                               | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |

|   No | Percakapan                                                                                                                                                                                                                                     | Input         | Keterangan                                            | Data   |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|   31 | Jumlah Manfaat Asuransi yang dibayar ketika risiko diproteksi dan disepakati sesuai Polis Asuransi dialami Tertanggung disebut Uang Pertanggungan. Jumlah Manfaat Asuransi ini disampaikan ke Ahli Waris.                                      |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   32 | Orang yang memperoleh Manfaat Asuransi saat risiko dari Tertanggung dialami berdasarkan Polis Asuransi disebut Ahli Waris. Perlu dipastikan Polis Asuransi dalam status aktif atau inforce sehingga Manfaat Asuransi bisa diperoleh Ahli Waris |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   33 | Otoritas Jasa Keuangan (OJK) menyebut klaim merupakan pengajuan ganti rugi oleh Tertanggung ke pihak Penanggung sesuai hal yang dialami dan yang ditanggung dalam polis.                                                                       |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                       | Input         | Keterangan                                            | Data   |
|------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Jadi bila risiko yang diproteksi dialami, Tertanggung dan Ahli Waris dapat memasukkan klaim kepada Penanggung yaitu Super You                                                                                                                    |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   34 | Asuransi online yaitu produk perlindungan yang ditawarkan dan didistribusikan secara digital. Pada website Super You seluruh proses dijalankan secara online dari proses pembelian, pembayaraan asuransi, hingga penerimaan Polis secara online. |               |                                                       |        |
|   34 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Pilihan:      |                                                       |        |
|   34 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   34 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                              | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   35 | Secara umum, seluruh produk yang ditawarkan tetap mengikuti prinsip-prinsip asuransi yang berlaku. Yang membedakan hanya jalur distribusinya. Asuransi online menawarkan nasabah untuk beli produk asuransi tanpa pihak ketiga.                  | Calon         |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Input         | Keterangan                                            | Data   |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | nasabah cukup mengunjungi situs asuransi online dan memiliki kontrol dalam memilih dan menganalisis, serta membeli produk.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   36 | Pada zaman yang modern, Super You memahami bahwa pengguna butuh inovasi dalam produk finansial yang sederhana dan dapat diakses dengan mudah. Hal ini juga didukung dengan kondisi masyarakat sudah fasih dengan belanja online. Berbagai produk dan layanan dapat dipesan melalui satu kali klik pada gawai, hal ini juga berlaku untuk produk asuransi. Untuk itu, inovasi Super You memungkinkan customer menganalisis, menilai dan mengelola sendiri harga produk asuransi, dan secara online bertransaksi melalui gawai. Keamanan transaksi juga terjamin karena Super You menggunakan layanan dari perusahaan pembayaran digital terpercaya, dan diawasi dan telah terdaftar oleh Otoritas Jasa Keuangan (OJK). |               |                                                       |        |
|   36 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Pilihan:      |                                                       |        |
|   36 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Input         | Keterangan                                            | Data   |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   37 | Produk yang ditawarkan Super You terdiri dari Produk Asuransi yang Utama sebanyak 4 jenis dan Tambahan Produk Asuransi atau Rider (Add-on) sebanyak 2 jenis yang bisa dipilih dan dikombinasikan sesuai kebutuhan Anda! Produk yang ditawarkan Super You yaitu: 1) Asuransi kecelakaan pribadi atau Super Safe, dengan tambahan Rider seperti: Asuransi kecelakaan motor atau Super Motor serta Asuransi liburan atau Super Holiday 2) Asuransi jiwa atau Super Holiday 3) Asuransi jiwa dan penyakit kritis atau Super Strong 4) Asuransi jiwa dan kesehatan atau My Hospital Protection Super You berkomitmen untuk berinovasi dalam menghasilkan produk lain bagi berbagai kebutuhan. Informasi lebih lanjut mengenai setiap produk asuransi dan harga premi, Anda dapat akses nama produk. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Input       | Keterangan                            | Data   |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|---------------------------------------|--------|
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Tanya SOVIA | Lanjut ke alur percakapan Tanya SOVIA |        |
|   38 | Beli asuransi online yang ditawarkan dari Super You memberikan manfaat yaitu: 1. Akses yang mudah dan proses yang cepat. Cukup dengan tiga tahapan saja, Anda dapat memperoleh asuransi dari Super You. Semua history transaksi dan daftar polis asuransi yang Anda punya dapat diakses pada halaman Akun Profil. 2. Anda dapat membeli asuransi bagi keluarga secara sekaligus 3) Kamu bisa mengelola secara mandiri jumlah premi yang diinginkan setiap bulan. Anda dapat memilih asuransi dengan premi termurah tanpa ada biaya tambahan apapun. 4) Proses yang cepat. Kamu dapat terlindungi segera hanya dengan beberapa klik dari pemilihan produk asuransi, isi data diri, hingga pembayaran terkonfirmasi. 5) Mudah disetujui. Pengajuan perlindungan kamu dapat langsung disetujui tanpa pertanyaan kesehatan. 6) Proses perpanjangan yang mudah. Perlindungan berlaku dalam 1 (satu) tahun dan |             |                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                            | Input         | Keterangan                                            | Data   |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Anda dapat memilih untuk diperpanjang secara otomatis.                                                                                                                                                                                                                                                                                                |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                   | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                       | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                       | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   39 | Orang yang bisa beli produk asuransi pada website Super You adalah Pengguna dengan usia lebih dari 17 tahun serta mempunyai tanda pengenal atau KTP                                                                                                                                                                                                   | nomor         |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                   | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                       | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                       | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   40 | Syarat menjadi tertanggung sesuai dengan kepemilikan produk asuransinya Untuk produk Super Strong, Tertanggung wajib berusia di antara 17 hingga 55 tahun. Untuk produk Super Safe, Tertanggung wajib berusia pada rentang 6 bulan hingga 65 tahun. Untuk produk Super Life atau My Hospital, Tertanggung wajib berusia di antara 17 hingga 59 tahun. |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                  | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   41 | Pada website Super You, Anda juga dapat membeli asuransi bagi keluarga inti Anda. Keluarga inti yang dimaksud terdiri dari suami, istri, anak, ibu, ayah, kakak dan adik. Wajib diperhatikan adalah anggota keluarga perlu mematuhi seluruh persyaratan asuransi untuk menjadi Tertanggung. |               |                                                       |        |
|   41 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Pilihan:      |                                                       |        |
|   41 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   41 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   42 | Sebagai Pemegang Polis, Anda hanya dapat membeli produk perlindungan untuk anggota inti saja yaitu pasangan, anak, orangtua atau saudara kandung. Jika rekan atau pegawai Anda yang ingin membeli asuransi Super You, silahkan arahkan untuk memiliki akun secara terpisah.                 |               |                                                       |        |
|   42 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                         | Pilihan:      |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Input         | Keterangan                                            | Data   |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   43 | Ada dua hal yang dapat Anda lakukan jika tidak dapat mengetahui produk perlindungan yang sesuai yaitu: 1) Silahkan buka halaman seluruh produk yang ditawarkan Super You. Pada halaman ini Anda dapat memperoleh informasi tentang produk- produk dari Super You serta memilih secara mandiri dari informasi yang tersedia. Jika memerlukan informasi yang lebih lengkap, Anda dapat memilih "Pilih Plan Ini" kemudian baca bagian kiri yang berisi Ringkasan Produk. 2) Gunakan chatbot SOVIA (Sequis Online Virtual Assistant) di sini jika Anda masih perlu informasi lebih lanjut. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   44 | Berikut tahapan untuk membeli produk asuransi Super You:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |               |                                                       |        |

| Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Input   | Keterangan   | Data   |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|--------------|--------|
| No 1) Buka halaman utama dari website Super You, kemudian pilih tombol "Dapatkan Sekarang." 2) Kemudian isi informasi Tertanggung dan isi tanggal lahir, kemudian pilih tombol "Cek Sekarang." 3) Lalu klik produk asuransi serta plan yang Anda butuhkan. 4) Masukkan informasi Pemegang Polis, Tertanggung, serta Ahli Waris. Jika Anda kurang memahami beda dari Pemegang Polis dan Tertanggung, silakan akses FAQ di bagian Tentang Asuransi. 5) Cek nomor handphone Pemegang Polis dan verifikasi yang telah kamu masukkan. 6) Isi kata sandi atau password akun Anda. 7) Anda selanjutnya dibawa ke halaman Review dan yang harus Anda lakukan yaitu: Memastikan Anda telah memasukkan informasi yang benar. Pastikan Ringkasan Produk serta harga Premi sesuai yang Anda pilih. Setujui pernyataan dan pastikan Anda sudah membaca dan memahami. Isi mode pembayaran yang sesuai (per bulan atau per tahun). |         |              |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Isi metode pembayaran yang sesuai. Super You menawarkan pilihan metode pembayaran dengan kartu debit/kredit, atau melalui ATM Mandiri, ATM Permata, atau Indomaret, bahkan Go-Pay. Silahkan pilih "Lanjut." 8) Anda kemudian dilanjutkan pada halaman Pembayaran. Silahkan bayar berdasarkan dengan metode yang dipilih sebelumnya. 9) Ketika pembayaran berhasil terverfikasi, e- polis dicetak. Anda dapat segera membuka halaman profil dan mendownload e-polis. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                 | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                 | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                 | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   45 | Kami perlu tanggal lahir Tertanggung (pihak yang jiwanya diasuransikan) untuk menghitung harga premi yang menyesuaikan dengan usia Tertanggung.                                                                                                                                                                                                                                                                                                                     |               |                                                       |        |
|   45 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                 | Pilihan:      |                                                       |        |
|   45 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                 | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                      | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|   46 | Ya, penggabunggan jumlah serta jenis produk dapat dilakukan sesuai kebutuhan. Anda dapat melakuka pembelian berbagai produk sekaligus untuk memberikan proteksi yang maksimal. Yang wajib dipahami adalah terdapat nilai maksimum Manfaat Asuransi atau Uang Pertanggungan untuk setiap Tertanggung yaitu sebesar Rp1,5 miliar. | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   46 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Pilihan:      |                                                       |        |
|   46 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   46 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   47 | Tidak terdapat nilai batas minimal pembelian dari produk Super You. Anda dapat beli untuk satu produk saja.                                                                                                                                                                                                                     |               |                                                       |        |
|   47 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Pilihan:      |                                                       |        |
|   47 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   47 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                             | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |

|   No | Percakapan                                                                                                                                                                                                                                    | Input         | Keterangan                                            | Data   |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|   48 | Untuk setiap Tertanggung, nilai batas maksimal Manfaat Asuransi atau Uang Pertanggungan yang bisa diterima yaitu Rp1,5 miliar. Proses tidak bisa dilanjutkan jika nilai Uang Pertanggungan lebih dari Rp 1,5 milyar untuk setiap Tertanggung. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                           | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                               | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                               | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   49 | Polis yang telah dicetak pada sistem tidak dapat diganti. Tetapi, untuk meningkatkan nilai Uang Pertanggungan, Anda bisa membeli tambahan produk melalui proses yang dialami ketika transaksi pertama.                                        |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                           | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                               | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                               | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   50 | Ya, tambahan produk asuransi baik yang sama maupun yang berbeda dapat dilakukan dengan batasan nilai uang pertanggungan belum lebih dari Rp1,5 miliar untuk setiap Tertanggung. Pada transaksi selanjutnya, aplikasi                          |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | memunculkan batas Uang Pertanggungan yang dapat Anda pilih.                                                                                                                                                                                                                                                                                                                                                                                                                     |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   51 | Website Super You dapat menggunakan pembayaran dengan kartu kredit Visa & Mastercard, VA atau Virtual Account, seluruh gerai Indomaret, serta dengan Go-Pay. Sesuai aturan dari OJK, Super You tidak menjalankan proses penyimpanan informasi kartu kredit Anda. Super You dengan perusahaan layanan pembayaran digital bekerja sama untuk menjamin proses pembelian yang aman. Silahkan memastikan kartu kredit Anda dalam status aktif dan tidak melewati masa berlaku kartu. |               |                                                       |        |
|   51 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Pilihan:      |                                                       |        |
|   51 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|   51 | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                             | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   52 | Mode pembayaran yang dipilih ketika pembelian tercetak pada e-polis secara                                                                                                                                                                                                                                                                                                                                                                                                      | otomatis.     |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Dan jika telah tercetak maka mode pembayaran tidak bisa diganti lagi.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   53 | Mandiri Tahapan pembayaran melalui ATM Mandiri yaitu: 1. Dari menu utama, pilih Bayar/Beli 2. Di menu Bayar/Beli, pilih Lainnya 3. Lalu pilih Multi Payment 4. Ketik kode perusahaan yaitu 88308 6. Selanjutnya isi kode referensi 7. Masukkan jumlah pembayaran sesuai pesanan 8. Di layar konfirmasi pembayaran, pilih Benar 9. Transaksi Selesai Permata Tahapan membayar dengan ATM Permata adalah: 1. Dari menu utama, pilih Transaksi Lainya 2. Selanjutnya, pilih menu Pembayaran 3. Lalu pilih Pembayaran Lainnya 4. Lalu pilih Virtual Account 5. Masukkan virtual account/nomor tagihan 6. Di layar konfirmasi, pilih Benar |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Input         | Keterangan                                            | Data   |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | 7. Lalu pilih rekening untuk membayar 8. Transaksi Selesai Bank Lain Silahkan membayar pada jaringan ATM Bersama ataut Prima & Alto, bila Anda tidak ada rekening Bank Mandiri atau Permata. Tahapan yang dilakukan yaitu: 1. Dari layar utama, pilih Transaksi Lainnya 2. Lalu pilih menu Transfer 3. Selanjutnya pilih Ke Bank Lain 4. Masukkan kode Bank yaitu 013 5. Lalu isi jumlah nominal yang dibayarkan sesuai pesanan 6. Isi nomor virtual account 7. Di halaman konfirmasi, pilih Benar 8. Transaksi Selesai |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   54 | Pembayaran dapat melalui seluruh gerai Indomaret di Indonesia. Bila Indomaret yang dikunjungi memiliki jasa i-Kios Indomaret, maka Anda bisa membayar dengan alat i-Kios Indomaret. Tahapan yang dilakukan yaitu: 1. Pada tampilan awal, klik Payment Point.                                                                                                                                                                                                                                                            |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                                                                                                                                                                                                   | Input         | Keterangan                                            | Data   |
|------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | 2. Lalu klik menu untu membayar Insurance. 3. Selanjutnya klik opsi pembayaran Sequis Online. 4. Isi nomor handphone dan Kode Pembayaran Anda. 5. Cek ringkasan transaksi pada resi apakah sudah sesuai, lalu bayar pada kasir 6. Transaksi selesai. Bila gerai Indomaret tidak memiliki jasa i-Kios Indomaret, silahkan bayar langsung pada kasir Indomaret dan beri nomor handphone serta Kode Pembayaran. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                          | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                          | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                                                                                                                                                                                          | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   55 | Isi data kartu pada halaman pembayaran untuk pembayaran dengan kartu kredit dan perlu dipastikan kartu Anda dalam status aktif. Sesuai aturan OJK, seluruh informasi kartu kredit tidak diproses dan disimpan, sehingga transaksi dijamin aman.                                                                                                                                                              |               |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                               | Input         | Keterangan                                            | Data   |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                      | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                          | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                          | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   56 | Jika mengakses Super You dari smartphone Anda, Anda akan otomatis membuka aplikasi Gojek. Untuk akses dari desktop, buka aplikasi Gojek, dan pilih "Pay." kemudian muncul QR code yang bisa di-scan dari aplikasi Gojek secara langsung. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                      | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                                          | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                                          | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   57 | Tahapan untuk mengubah metode pembayaran: 1. Silahkan login 2. Buka halaman profil kemudian pilih pembayaran di bagian kiri. 3. Pilih status pembayaran kemudian                                                                         | klik ubah     |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | pembayaran. 4. Pilih tombol ganti pembayaran 5. Klik metode pembayaran sesuai keinginan dan pilih Lanjut                                                                                                                  |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                       | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                           | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                           | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   58 | MyAccount merupakan halaman pada website Super You yang berisi fungsi untuk mengakses serta mengganti data pribadi. Di dalamnya juga berisi Data Customer, Informasi Mengenai Polis, dan e-Polis serta Riwayat Transaksi. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                       | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                                           | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                                           | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   59 | Pilih "Masuk" pad bagian kanan atas, kemudian isi e-mail dan password. Password yang baru dikirimkan ke e-mail untuk keamanan, jangan lupa mengganti password.                                                            |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                       | Pilihan:      |                                                       |        |

|   No | Percakapan                                                                                                                                                                                         | Input         | Keterangan                                            | Data   |
|------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      |                                                                                                                                                                                                    | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                    | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   60 | Sesudah verifikasi pembayaran aplikasi akan mencetak e-polis secara otomatis. e-Polis dapat diakses dengan cara login, kemudian pilih "e- Polis & Histori Transaksi". Anda bisa mengunduh e-Polis. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                    | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                    | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   61 | Untuk mengganti kata kunci, silahkan login, pilih "Cek Akun", kemudian pilih menu "Data Nasabah" selanjutnya pilih "Ubah Kata Sandi."                                                              |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                | Pilihan:      |                                                       |        |
|      |                                                                                                                                                                                                    | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                                                                    | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   62 | Pilih button "Masuk" pada pojok kanan browser, kemudian pilih tautan "Lupa                                                                                                                         | pada          |                                                       |        |

|   No | Percakapan                                                                                                                                                                                                                              | Input         | Keterangan                                            | Data   |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | Password". Isi e-mail terdaftar pada Super You. Tahapan untuk mengatur ulang kata sandi atau password dikirimkan ke email Anda                                                                                                          |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   63 | Silahkan kirim e-mail ke superyou@sequislife.com menggunakan subjek "Pengajuan penggantian kartu kredit". Isi nomor polis serta nama pemegang polis. Tim Super You segera menghubungi untuk proses pengubahan kartu kredi Anda          |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Pilihan:      |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   64 | Silahkan kirim e-mail ke superyou@sequislife.com menggunakan subjek "Pengajuan perubahan data polis". Masukkan nomor polis, nama pemegang polis serta data yang ingin diubah. Tim Super You segera menghubungi untuk proses selanjutnya |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                                                                                                                     | Pilihan:      |                                                       |        |

|   No | Percakapan                                                                                                                                        | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      |                                                                                                                                                   | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                   | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   65 | Setelah masuk ke akun Super You baru pembatalan polis asuransi dapat dilakukan. Pilih Pembatalan polis dari halaman profil, kemudian pilih polis. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                               | Pilihan:      |                                                       |        |
|      |                                                                                                                                                   | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                   | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   66 | Syarat klaim asuransi bisa dilakukan adalah polis telah melalui waiting period. Durasi waiting period dapat diketahui dari e-Polis.               |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                                                               | Pilihan:      |                                                       |        |
|      |                                                                                                                                                   | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                                                   | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   67 | Daftar yang diperlukan dalam proses klaim diakses di sini. Anda juga bisa memperoleh                                                              | bisa          |                                                       |        |

|   No | Percakapan                                                                                                     | Input         | Keterangan                                            | Data   |
|------|----------------------------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|      | formulir klaim pada tautan itu atau pada menu Klaim pad dashboard.                                             |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   68 | Pengajuan double claim dapat dilakukan. Uang Pertanggungan sesuai nilai yang tercantum e-Polis.                | pada          |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |
|   69 | Kamu dapat melampirkan foto copy dokumen yang telah dilegalisir ketika mengajukan klaim asuransi di Super You. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                                            | Pilihan:      |                                                       |        |
|      |                                                                                                                | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                                                | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |

|   No | Percakapan                                                                                  | Input         | Keterangan                                            | Data   |
|------|---------------------------------------------------------------------------------------------|---------------|-------------------------------------------------------|--------|
|   70 | Tentu bisa. Proses dan cara pengajuan klaim sama seperti klaim rumah sakit di dalam negeri. |               |                                                       |        |
|      | Apa yang bisa saya bantu Stephanie?                                                         | Pilihan:      |                                                       |        |
|      |                                                                                             | Beli Asuransi | Lanjut ke alur percakapan Beli Asuransi Pengguna Lama |        |
|      |                                                                                             | Tanya SOVIA   | Lanjut ke alur percakapan Tanya SOVIA                 |        |

Keterangan: Teks Pesan atau aksi yang disampaikan oleh pengguna Pesan yang disampaikan oleh chatbot SOVIA Contoh data yang diinput pengguna
