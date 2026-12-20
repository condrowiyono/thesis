# Temuan: ukuran berbasis MRE pada sampel Bab 4

Catatan ini adalah cadangan untuk sidang. Isinya tidak ada di naskah, notebook 02, atau slide.

## Singkatan

| Singkatan | Kepanjangan | Arti |
|---|---|---|
| MRE | *magnitude of relative error* | \|realisasi − estimasi\| / realisasi, per proyek |
| MdMRE | *median magnitude of relative error* | median MRE |
| MMRE | *mean magnitude of relative error* | rata-rata MRE |
| PRED(25) | *prediction at level 25%* | proporsi proyek dengan MRE paling besar 25% |
| BRE | *balanced relative error* | \|realisasi − estimasi\| / nilai yang lebih kecil di antara keduanya |
| MdBRE | *median balanced relative error* | median BRE |

## Pertanyaan

Estimasi dan realisasi pada penelitian ini bersatuan sama. Mengapa kedua kelompok proyek tidak dibandingkan
dengan ukuran berbasis MRE, yaitu MdMRE, MMRE, dan PRED(25)?

## Jawaban singkat

Ukuran berbasis MRE sudah dihitung pada sampel yang sama. MdMRE dan PRED(25) tidak membedakan proyek lintas
situs dari proyek satu situs, dan MMRE bahkan menilai proyek lintas situs lebih baik. Besar kesalahan kedua
kelompok serupa; yang berbeda adalah arahnya. Arah hanya terlihat pada rasio bertanda, yaitu ukuran
konsistensi pada penelitian ini.

## Data dan cara hitung

- Sampel: 1.398 proyek sampel Bab 4, terdiri atas 953 proyek satu situs dan 445 proyek lintas situs.
- MRE = |realisasi − estimasi| / realisasi. MdMRE adalah mediannya dan MMRE adalah rata-ratanya.
- PRED(25) = proporsi proyek dengan MRE paling besar 25%.
- Rasio = realisasi / estimasi, sama dengan Bab 4.
- Nilai p berasal dari uji permutasi di dalam tim, sama dengan Bab 4 (10.000 permutasi).
- Pemeriksaan: skrip mengulang median rasio Bab 4 dengan tepat, yaitu 1,023 dan 1,237.

## Hasil 1: besar kesalahan hampir sama

| Ukuran | Satu situs | Lintas situs | Selisih (lintas − satu) | Nilai p |
|---|---|---|---|---|
| MdMRE | 0,500 | 0,462 | −0,038 | 0,2723 |
| MMRE | 1,035 | 0,692 | −0,343 | 0,0115 |
| PRED(25) | 27,6% | 26,3% | −1,3 poin | 0,5862 |
| Proyek yang meleset 25% atau lebih, ke arah mana pun | 74,3% | 77,8% | +3,5 poin | 0,0706 |

Median kesalahan mutlak kedua kelompok sekitar 50%. Hanya sekitar seperempat proyek berada dalam 25% dari
nilai sebenarnya. MdMRE proyek lintas situs lebih tinggi daripada proyek satu situs pada 5 dari 13 tim.

MMRE proyek lintas situs lebih rendah dan selisihnya signifikan. Hasil ini sesuai dengan kelemahan MMRE yang
dicatat Jørgensen (2022) dan sudah dikutip pada Subbab 3.5: MMRE menguntungkan estimasi yang terlalu rendah.
Bila realisasi jauh di atas estimasi, pembaginya besar sehingga MRE tidak dapat melebihi 1. Bila realisasi
di bawah estimasi, MRE tidak berbatas.

## Hasil 2: arah kesalahan berbeda

| Ukuran | Satu situs | Lintas situs | Selisih (lintas − satu) | Nilai p |
|---|---|---|---|---|
| Median rasio (Bab 4) | 1,023 | 1,237 | +0,214 | 0,0001 |
| Realisasi 25% atau lebih di atas estimasi | 40,0% | 49,9% | +9,9 poin | < 0,0001 |
| Realisasi 25% atau lebih di bawah estimasi | 34,3% | 27,9% | −6,4 poin | 0,0008 |

Pada proyek satu situs, kesalahan terbagi hampir rata ke atas dan ke bawah. Pada proyek lintas situs,
kesalahan bergeser ke atas. MRE memakai nilai mutlak, sehingga pergeseran ini tidak terlihat. Angka 40,0%
dan 49,9% sama dengan yang tertulis pada Subbab Rancangan Rekomendasi di Bab 4.

## Yang didukung dan yang tidak

- Didukung: estimasi proyek lintas situs lebih sering terlalu rendah. Ini temuan tentang bias.
- Tidak didukung: estimasi proyek lintas situs kurang akurat. Besar kesalahannya tidak berbeda.
- Kata "lebih jauh" pada P2 bersandar pada pergeseran median rasio seluruh kelompok (1,237 dibandingkan dengan
  1,023). Di antara proyek yang realisasinya sudah di atas estimasi, median rasionya hampir sama: 1,762 pada
  proyek lintas situs dan 1,777 pada proyek satu situs. Di antara proyek yang realisasinya di bawah estimasi,
  median rasionya 0,625 dan 0,539. Kedua selisih bersyarat ini tidak diuji.

## Kalimat jawaban untuk sidang

**T: Estimasi dan realisasi satuannya sama. Mengapa tidak memakai MRE, yaitu MdMRE, MMRE, dan PRED(25)?**

J: Saya memakai rasio realisasi terhadap estimasi karena rasio menunjukkan arah kesalahan. MRE memakai nilai
mutlak, sehingga arah itu tidak terlihat. Meskipun begitu, saya tetap menghitung MRE pada sampel yang sama
sebagai pemeriksaan.

**T: Apa hasilnya bila MRE dihitung?**

J: MdMRE dan PRED(25) tidak membedakan kedua kelompok. MdMRE proyek satu situs 0,500 dan proyek lintas situs
0,462, dan selisih itu tidak signifikan. Artinya, besar kesalahan kedua kelompok serupa.

**T: Mengapa MMRE justru menilai proyek lintas situs lebih baik?**

J: MMRE menguntungkan estimasi yang terlalu rendah. Bila realisasi jauh di atas estimasi, MRE tidak dapat
melebihi satu. Bila realisasi di bawah estimasi, MRE tidak berbatas. Oleh karena itu, MMRE proyek lintas
situs lebih rendah, yaitu 0,692 dibandingkan dengan 1,035.

**T: Jadi, estimasi proyek lintas situs kurang akurat?**

J: Tidak. Besar kesalahan kedua kelompok serupa; yang berbeda adalah arahnya. Estimasi proyek lintas situs
lebih sering terlalu rendah, jadi temuan saya adalah temuan tentang bias. Realisasi berada 25% atau lebih di
atas estimasi pada 49,9% proyek lintas situs dan 40,0% proyek satu situs.

**T: Apa dasar kata "lebih jauh" pada P2?**

J: Dasarnya adalah median rasio seluruh kelompok. Median rasio proyek lintas situs 1,237, sedangkan proyek
satu situs 1,023. Jadi, "lebih jauh" berarti seluruh kelompok bergeser ke atas estimasi.

**T: Apakah proyek lintas situs yang sudah di atas estimasi melampauinya lebih jauh?**

J: Tidak. Di antara proyek yang realisasinya sudah di atas estimasi, median rasionya hampir sama, yaitu 1,762
pada proyek lintas situs dan 1,777 pada proyek satu situs. Selisih ini tidak saya uji.

**T: Mengapa korelasi dan konsistensi dipakai sebagai dua ukuran terpisah?**

J: Keduanya mengukur aspek akurasi yang berbeda, dan hasilnya dapat tidak sejalan (Kitchenham dkk., 2001).
Korelasi menunjukkan apakah proyek yang diestimasi lebih besar memang terealisasi lebih besar. Konsistensi
menunjukkan seberapa dekat realisasi dengan estimasinya dan ke arah mana realisasi menyimpang.

**T: Mengapa konsistensi diukur dengan rasio, tidak dengan MMRE?**

J: Saya mengikuti Jørgensen (2023), yaitu rasio realisasi terhadap estimasi dengan estimasi sebagai pembagi.
MMRE tidak saya pakai karena ukuran itu hanya tepat untuk jenis estimasi tertentu (Jørgensen, 2022).

## Lampiran: ukuran lain

| Ukuran | Satu situs | Lintas situs | Selisih (lintas − satu) | Nilai p |
|---|---|---|---|---|
| Median kesalahan mutlak dibagi estimasi | 0,500 | 0,500 | 0,000 | 1,0000 |
| PRED(25) dengan pembagi estimasi | 26,9% | 24,7% | −2,1 poin | 0,2742 |
| MdBRE (pembagi nilai yang lebih kecil) | 0,750 | 0,667 | −0,083 | 0,9451 |
| PRED(25) menurut BRE | 24,7% | 21,1% | −3,5 poin | 0,0504 |

Tidak ada ukuran pada tabel ini yang membedakan kedua kelompok pada taraf 5%.

## Cara mengulang

```sh
.venv/bin/python notebooks/04-ukuran-mre.py
```

Skrip membangun ulang sampel dari sel kode awal `notebooks/02-hasil-bab4.ipynb`, sehingga memerlukan data di
`data/raw`.
