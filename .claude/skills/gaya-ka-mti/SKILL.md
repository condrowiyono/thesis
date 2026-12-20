---
name: gaya-ka-mti
description: Cara kepenulisan Karya Akhir MTI UI, diekstrak dari lima KA yang sudah lulus (Chandra, Farzana, Amanda, Wahyu, Corry) dan pedoman kampus. Memuat struktur bab, pola paragraf, cara menyitir dan memakai kode wawancara, narasi tabel/gambar, serta pola Bab 1–5, abstrak, dan judul, beserta bagian yang sengaja berbeda di naskah ini. Gunakan setiap kali menulis, menyunting, atau menilai prosa Indonesia di karya-akhir/ (latar belakang, rumusan masalah, PP, tujuan, Bab 2 teori/SLR/penelitian sebelumnya/kerangka, Bab 3 alur dan tahap, Bab 4 hasil/pembahasan/rekomendasi, Bab 5, abstrak, judul, keterangan tabel/gambar), dan setiap kali penulis bertanya apakah teks sudah runut, sudah sesuai gaya, atau sudah seperti contoh KA, meskipun skill ini tidak disebut. Dipakai bersama naskah-id (EYD V dan KBBI).
---

# Gaya Karya Akhir MTI UI

Skill ini menjawab dua pertanyaan: **seperti apa KA MTI yang lulus ditulis**, dan **bagaimana pola itu diterapkan di
naskah ini**. Sumbernya lima KA di `guide/md/other-works/` dan pedoman kampus di `guide/md/writing-guideline/`.
Chandra (2026) memakai pembimbing yang sama dan menjadi patokan utama, disusul Amanda (2022).

## Urutan yang berlaku bila aturan berbeda

1. **`DECISIONS.md`**: isi penelitian, aturan naskah (§8), dan istilah (§9).
2. **Bagian "Gaya" di `.claude/agents/penulis-naskah.md`**: preferensi penulis yang terus diperbarui, misalnya
   SPOK, kalimat yang runut, larangan membuka kalimat dengan "Namun", dan contoh teks tulisan penulis. Baca bagian
   ini setiap kali menulis; jangan mengandalkan ingatan.
3. **Skill ini**: pola contoh KA.
4. **`naskah-id`**: ejaan, tanda baca, dan pilihan kata baku.

Contoh KA bukan teladan dalam segala hal. Gayanya kadang bertele-tele, mengulang subjek lengkap, memakai "akan", dan
membiarkan kasus masuk ke Bab 2. Ambil polanya, bukan kelemahannya; daftar bagian yang sengaja berbeda ada di bawah.

## Pola umum di semua bab

**Kalimat dan paragraf**
- Kalimat 15–22 kata; paragraf 3–4 kalimat (Amanda rata-rata 17 kata dan 3,8 kalimat; Chandra 22 kata dan 3,1
  kalimat). Kalimat di atas 30 kata dipecah.
- Kalimat pertama paragraf menyatakan pokoknya, dan kalimat pertama semua paragraf, dibaca berurutan, membentuk alur.
- Pola paragraf: pokok → bukti (data, kode wawancara, atau sitasi) → akibat atau kaitannya dengan penelitian.
- Contoh KA sering memakai "Selain itu", "Oleh karena itu", "Selanjutnya", dan "Dengan demikian". Di naskah ini
  penghubung dipakai hanya bila hubungan logisnya nyata; `naskah-id` membuang penghubung yang sekadar ritual.
  Penghubung yang disukai penulis ada di bagian Gaya agen `penulis-naskah`. Kalimat tidak dibuka dengan "Namun";
  pakai "Akan tetapi," (DECISIONS §8).
- Sudut pandang: "peneliti" atau pasif impersonal ("dilakukan", "diperoleh"), tanpa "saya/kami". Contoh KA memakai
  "penulis" atau "peneliti".

**Istilah**
- Istilah asing dimiringkan dengan `\f{}`. Pada sebutan pertama, istilah ditulis dengan padanan Indonesia lewat
  "atau" atau kurung, misalnya "perusahaan rintisan atau \f{startup}" atau "tata kelola atau \f{governance}".
- Akronim ditulis tegak.
- Istilah internal perusahaan dijelaskan satu kali, pada kemunculan pertama.
- Satu konsep memakai satu istilah di semua bab, sesuai `karya-akhir/gates/consistency.yaml`.

**Sitasi dan bukti**
- Sitasi dalam kurung (`\parencite`) mendominasi; sitasi naratif (`\textcite`) dipakai bila nama peneliti menjadi
  subjek kalimat. Paling banyak satu kurung sitasi (`\parencite`) per kalimat; rujukan silang seperti
  `Subbab~\ref{…}` tidak dihitung.
- Kerapatan sitasi: Bab 1 satu atau dua per paragraf; paragraf teori Bab 2 hampir satu per kalimat.
- Kode wawancara ditulis dalam kurung seperti sitasi, tanpa kutipan verbatim di prosa. Sebutan pertama memakai
  "(Lampiran~\ref{appendix:wawancara}, N1-09)", berikutnya cukup "(N1-17)". Kutipan verbatim hanya ada di transkrip
  lampiran.
- Kunci bib hanya yang ada di `karya-akhir/config/references.bib`. Jangan menulis rujukan dari ingatan.

**Tabel dan gambar**
- Setiap tabel atau gambar diperkenalkan dengan kalimat yang menyebut nomornya sebelum muncul ("Tabel~\ref{…}
  membandingkan …"). Sesudahnya, angka atau isi yang penting ditafsirkan.
- Keterangan tabel di atas tabel, keterangan gambar di bawah gambar, tanpa titik di akhir.
- Bahan dari pihak lain diberi baris sumber: "(Sumber: …, telah diolah kembali)".

## Pola per bagian

| Bagian | Pola inti | Rincian |
|---|---|---|
| Bab 1 | 1.1 Latar Belakang dari umum ke kasus: teori → tantangan → kasus → harapan → kenyataan (data) → dampak → kebutuhan penelitian. 1.2 Tabel Harapan–Kenyataan–Masalah dengan kode bukti di setiap sel, lalu jembatan ke peta akar masalah (\f{mind map}), satu paragraf per cabang, dan paragraf konvergensi. 1.3 PP paling banyak dua, tanpa nama metode; PP2 "Rekomendasi apa yang dapat diberikan untuk …?". 1.4–1.7 butir singkat. | `guide/gaya-other-works.md` §1–§2, §6 |
| Bab 2 | Pembuka berupa peta isi bab. SLR: metode dan pedoman → PICOC → *search string* → kriteria → jumlah artikel → hasil. Teori: definisi → asal → komponen → relevansi. Kerangka: setiap kotak satu paragraf dengan kata kerja relasi. Proposisi ditulis sesudah paragraf buktinya. | `references/bab2.md` |
| Bab 3 | 3.1 Desain ditutup tabel ringkasan desain. 3.2 Alur: gambar dulu, lalu satu paragraf per tahap: "Masukan pada tahap ini adalah …", metode, "Luaran tahap ini adalah …", dan di naskah ini juga PP yang dijawab. Rumus tidak ditaruh di Bab 3; kriteria disajikan sebagai tabel. | `guide/gaya-other-works.md` §1–§2, §7 |
| Bab 4 | Disusun menurut tahap atau proposisi. Kalimat pengantar mendahului tabel. Hasil uji: kriteria → hasil → putusan. Pembahasan: hasil → tafsir → literatur Bab 2 ("sejalan dengan …") → kasus. Rekomendasi: temuan → sebab atau kesenjangan → tindakan, beserta cara validasinya. | `references/bab4.md` |
| Bab 5 | Kesimpulan menjawab PP berurutan ("Pertama, … Kedua, …") tanpa data baru. Keterbatasan berupa butir, masing-masing berpasangan dengan saran yang menyebut pelaksananya. | `references/bab5-abstrak-judul.md` |
| Abstrak, judul | Abstrak satu paragraf: konteks → masalah → tujuan → metode → hasil → kontribusi, lalu versi Inggrisnya. Lima atau enam kata kunci. Judul: objek dan kajian + ": Studi Kasus …". | `references/bab5-abstrak-judul.md` |

Baca berkas rincian bagian yang sedang ditulis sebelum mulai. Nomor baris di berkas itu merujuk Markdown contoh KA;
buka contoh aslinya bila butuh konteks lebih panjang.

## Bagian yang sengaja berbeda dari contoh KA

Contoh KA tidak melakukan hal-hal berikut, tetapi naskah ini melakukannya karena keputusan di `DECISIONS.md` atau
permintaan pembimbing. Jangan menghapusnya hanya karena contoh tidak memuatnya.

- **Bab 2 hanya berisi literatur.** Contoh KA menyebut kasus di kerangka teoretis; naskah ini tidak (Gate 2
  `bab2-literatur-kasus`).
- **Proposisi P1 dan P2** ada di Subbab 2.4, bukan hipotesis, dan diuji dengan aturan keputusan yang ditulis di Bab 3.
- **Setiap tahap Bab 3 menyebut PP yang dijawabnya**, sesuai rubrik metodologi (bobot 30%) dan permintaan pembimbing.
- **Etika penelitian** ada di Bab 3; contoh umumnya tidak memuatnya, tetapi pedoman memintanya. Jadwal penelitian tidak ada lagi di Bab 3 setelah proposal dinilai.
- **Bab 1 tidak merujuk Subbab 2.2** dan tidak mengklaim celah studi (DECISIONS §8).
- **Tidak ada "akan", "proposal ini", tanggal mendatang, atau klaim tahap yang sudah selesai** (DECISIONS §8). Chandra
  masih memakai "akan"; jangan ditiru.
- **Rumus, simbol statistik, dan nama uji tidak muncul di Bab 1.** Di Bab 3 nama uji disebut sekali beserta gunanya;
  rinciannya ada di lampiran.

## Periksa sebelum menyerahkan

- Pola bagian itu diikuti: urutan isi, pembuka dan penutup subbab, serta narasi tabel dan gambar.
- Kalimat dan paragraf menyambung. Penghubungnya wajar, dan tidak ada deretan kalimat lepas.
- Tidak ada kalimat di atas 30 kata.
- Tidak ada kalimat yang dibuka dengan "Namun", dan tidak ada paragraf yang dibuka dengan "Hal ini" atau
  "Kondisi tersebut".
- Istilah asing sudah dimiringkan dan istilah internal sudah dijelaskan.
- Setiap kalimat memuat paling banyak satu kurung rujukan, dan kode wawancara tidak dikutip verbatim di prosa.
- Setiap tabel dan gambar diperkenalkan sebelum muncul dan ditafsirkan sesudahnya.
- Bagian yang sengaja berbeda dari contoh tetap dipertahankan.
- Jalankan Gate 2 (`.venv/bin/python karya-akhir/gates/check_consistency.py`) setelah menyunting.
