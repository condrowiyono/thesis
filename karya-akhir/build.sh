#!/bin/sh
# Kompilasi thesis.tex memakai TeX Live di Docker (tidak perlu instalasi TeX lokal).
# Pemakaian:  ./build.sh          -> thesis.pdf
#             ./build.sh clean    -> hapus berkas bantu (aux, bbl, log, ...)
set -e
cd "$(dirname "$0")"
IMAGE=texlive/texlive:latest

if [ "$1" = "clean" ]; then
  docker run --rm -v "$PWD":/work -w /work "$IMAGE" latexmk -C thesis.tex
  exit 0
fi

docker run --rm -v "$PWD":/work -w /work "$IMAGE" \
  latexmk -pdf -interaction=nonstopmode thesis.tex
