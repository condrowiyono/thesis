#!/bin/sh
# Kompilasi thesis.tex memakai TeX Live di Docker (tidak perlu instalasi TeX lokal).
# Pemakaian:  ./build.sh          -> thesis.pdf
#             ./build.sh revisi   -> thesis-revisi.pdf (teks revisi disorot)
#             ./build.sh turnitin -> thesis-turnitin.pdf (Bab 1-5, tanpa footer dan daftar referensi)
#             ./build.sh clean    -> hapus berkas bantu (aux, bbl, log, ...)
set -e
cd "$(dirname "$0")"
IMAGE=texlive/texlive:latest

if [ "$1" = "clean" ]; then
  docker run --rm -v "$PWD":/work -w /work "$IMAGE" latexmk -C thesis.tex
  exit 0
fi

if [ "$1" = "revisi" ]; then
  # Naskah revisi: teks dalam \rev{...}{...} disorot kuning -> thesis-revisi.pdf
  docker run --rm -v "$PWD":/work -w /work "$IMAGE" \
    latexmk -pdf -interaction=nonstopmode -jobname=thesis-revisi \
    -usepretex='\def\ModeRevisi{}' thesis.tex
  exit 0
fi

if [ "$1" = "turnitin" ]; then
  # Naskah cek kemiripan: Bab 1 sampai Bab 5 dalam satu berkas, tanpa footer "Universitas Indonesia",
  # halaman depan, daftar referensi, dan lampiran -> thesis-turnitin.pdf
  docker run --rm -v "$PWD":/work -w /work "$IMAGE" \
    latexmk -pdf -interaction=nonstopmode -jobname=thesis-turnitin-penuh \
    -usepretex='\def\ModeTurnitin{}' thesis.tex
  ../.venv/bin/python - <<'EOF'
import re
import pymupdf

toc = open("thesis-turnitin-penuh.toc", encoding="utf-8").read()
# Halaman terakhir Bab 5 = halaman sebelum Acknowledgement (nomor halaman isi, angka Arab).
akhir = int(re.search(r"Acknowledgement\}\}\{(\d+)\}", toc).group(1)) - 1
doc = pymupdf.open("thesis-turnitin-penuh.pdf")
awal = next(i for i, p in enumerate(doc) if p.get_label() == "1" and p.get_text().lstrip().startswith("BAB 1"))
out = pymupdf.open()
out.insert_pdf(doc, from_page=awal, to_page=awal + akhir - 1)
out.save("thesis-turnitin.pdf", garbage=4, deflate=True)
print(f"thesis-turnitin.pdf: {len(out)} halaman (Bab 1 sampai Bab 5)")
EOF
  exit 0
fi

docker run --rm -v "$PWD":/work -w /work "$IMAGE" \
  latexmk -pdf -interaction=nonstopmode thesis.tex
