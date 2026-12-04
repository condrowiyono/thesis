"""Sorot setiap sitasi di thesis.pdf dan beri catatan: rujukan langsung atau tidak langsung.

Usage (dari root repo, setelah ./build.sh):
    .venv/bin/python karya-akhir/gates/sorot_rujukan.py            # -> karya-akhir/thesis-rujukan.pdf

Cara kerja
- biblatex + hyperref membuat satu tautan per kunci sitasi, dengan tujuan bernama ``cite.0@<kunci>``.
  Tautan itu hanya menutupi tahun ("(2022)" atau "2022)"), jadi skrip memperluas sorotan ke nama penulis
  di depannya: untuk sitasi naratif sebanyak kata pada label penulis, untuk sitasi dalam kurung sampai
  kata yang diawali "(" atau sampai sitasi sebelumnya dalam kurung yang sama.
- Jenis rujukan:
  * langsung (kuning tua -> hijau): ada penunjuk halaman pada sitasi (hlm., h., p., pp.) atau kalimat
    tepat di depan sitasi memuat tanda petik pembuka dan penutup;
  * tidak langsung (kuning): parafrase, tanpa tanda petik dan tanpa nomor halaman.
- Setiap sorotan diberi catatan (popup) berisi jenis rujukan, bentuk sitasi (naratif/dalam kurung), letaknya
  di proposal (Bab, Subbab bernomor, dari bookmark PDF), identitas sumber dari config/references.bib, dan
  (jika ada) bagian sumber yang dirujuk dari references/annotated/quotes-*.json beserta halamannya. Halaman judul mendapat catatan ringkasan.

thesis.pdf tidak diubah; hasilnya salinan terpisah.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
PDF_IN = ROOT / "thesis.pdf"
PDF_OUT = ROOT / "thesis-rujukan.pdf"
BIB = ROOT / "config" / "references.bib"

KUNING = (1.0, 0.93, 0.25)
HIJAU = (0.45, 0.9, 0.45)
LOKATOR = re.compile(r"\b(hlm|h|p|pp|hal)\.\s*\d", re.I)
PETIK = re.compile(r"[“\"].{3,}?[”\"]")


# ---------------------------------------------------------------- bibliografi
def _field(body: str, name: str) -> str:
    m = re.search(rf"\b{name}\s*=\s*", body, re.I)
    if not m:
        return ""
    i = m.end()
    if body[i] == "{":
        depth, j = 0, i
        while j < len(body):
            depth += {"{": 1, "}": -1}.get(body[j], 0)
            if depth == 0:
                break
            j += 1
        val = body[i + 1 : j]
    else:
        val = re.match(r'"([^"]*)"|([^,\n]*)', body[i:]).group(0).strip('"')
    val = re.sub(r"\\[a-zA-Z]+\s*", "", val)
    return re.sub(r"\s+", " ", val.replace("{", "").replace("}", "")).strip()


def baca_bib() -> dict[str, dict]:
    teks = BIB.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,", teks):
        start = m.end()
        nxt = re.search(r"\n@\w+\s*\{", teks[start:])
        body = teks[start : start + nxt.start()] if nxt else teks[start:]
        penulis = [a.strip() for a in re.split(r"\s+and\s+", _field(body, "author")) if a.strip()]
        famili = [a.split(",")[0].strip() if "," in a else a.split()[-1] for a in penulis]
        tahun = _field(body, "year") or _field(body, "date")[:4]
        out[m.group(1)] = {
            "famili": famili,
            "tahun": tahun,
            "judul": _field(body, "title"),
            "wadah": _field(body, "journaltitle") or _field(body, "journal") or _field(body, "booktitle"),
        }
    return out


def label_penulis(famili: list[str]) -> str:
    if len(famili) == 1:
        return famili[0]
    if len(famili) == 2:
        return f"{famili[0]} dan {famili[1]}"
    return f"{famili[0]} dkk."


# ---------------------------------------------------------------- tata letak
def _tumpang(a: pymupdf.Rect, b: pymupdf.Rect) -> bool:
    i = a & b
    return not i.is_empty and i.get_area() > 0.3 * min(a.get_area(), b.get_area())


def kata_isi(page: pymupdf.Page) -> list:
    """Kata dalam urutan baca, tanpa kepala/kaki halaman (nomor halaman, "Universitas Indonesia")."""
    kata = page.get_text("words", sort=False)  # x0,y0,x1,y1,word,block,line,wno
    blok: dict[int, list[str]] = {}
    for w in kata:
        blok.setdefault(w[5], []).append(w[4])
    buang = {
        b for b, ws in blok.items()
        if " ".join(ws) == "Universitas Indonesia" or re.fullmatch(r"[0-9ivxlc]+", " ".join(ws))
    }
    return [w for w in kata if w[5] not in buang]


def judul_bagian(doc: pymupdf.Document):
    """Fungsi (indeks halaman, y) -> 'Bab 2 Studi Literatur, Subbab 2.1.5 Koordinasi Lintas Situs' dari bookmark PDF."""
    kepala = []
    for lvl, judul, hal, dest in doc.get_toc(simple=False):
        if hal < 1:
            continue
        pg = doc[hal - 1]
        to = dest.get("to")
        y = pg.rect.height - to.y if to is not None and not pg.rotation else 0
        kepala.append((hal - 1, y, lvl, re.sub(r"\s+", " ", judul).strip()))

    def cari(pi: int, y: float) -> str:
        bab = dalam = None
        for hp, hy, lvl, judul in kepala:
            if hp > pi or (hp == pi and hy > y + 2):
                break
            if lvl == 1:
                bab, dalam = judul, None
            else:
                dalam = judul
        if not bab:
            return ""
        m = re.match(r"(\d+) (.*)", bab)
        bab = f"Bab {m.group(1)} {m.group(2).title()}" if m else bab
        return f"{bab}, Subbab {dalam}" if dalam else bab

    return cari


def bukti_sumber() -> dict:
    """(kunci, indeks halaman tesis) -> daftar (sitasi, kutipan) dari references/annotated, urut kemunculan."""
    folder = ROOT.parent / "references" / "annotated"
    try:
        cites = json.loads((folder / "citations.json").read_text(encoding="utf-8"))
        sources = json.loads((folder / "sources.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    quotes = {}
    for f in sorted(folder.glob("quotes-*.json")):
        for q in json.loads(f.read_text(encoding="utf-8")):
            if q.get("id"):
                quotes[q["id"]] = q
    out: dict = {}
    for c in cites:
        src = sources.get(c["key"])
        c["pdf_anotasi"] = Path(src).stem if src else ""
        out.setdefault((c["key"], c["pdf_page_index"]), []).append((c, quotes.get(c["id"])))
    return out


def sorot_dokumen(doc: pymupdf.Document, bib: dict, stat: Counter, daftar: list) -> None:
    semua = [kata_isi(p) for p in doc]
    bagian = judul_bagian(doc)
    bukti = bukti_sumber()
    tunda: list = []
    for page in doc:
        kata = semua[page.number]
        rect_kata = [pymupdf.Rect(w[:4]) for w in kata]
        tautan = [
            # Koordinat tautan tidak ikut rotasi halaman lanskap; kata sudah dalam koordinat tampilan.
            (pymupdf.Rect(l["from"]) * page.derotation_matrix if page.rotation else pymupdf.Rect(l["from"]),
             l["nameddest"].split("@", 1)[1])
            for l in page.get_links()
            if (l.get("nameddest") or "").startswith("cite.")
        ]
        milik = {}  # indeks kata -> indeks tautan
        for ti, (r, _) in enumerate(tautan):
            for wi, wr in enumerate(rect_kata):
                if _tumpang(wr, r):
                    milik.setdefault(wi, ti)

        for ti, (r, kunci) in enumerate(tautan):
            idx = sorted(wi for wi, t in milik.items() if t == ti)
            info = bib.get(kunci, {"famili": [kunci], "tahun": "", "judul": "", "wadah": ""})
            n_label = len(label_penulis(info["famili"]).split())
            quads_lalu: list = []  # bagian sitasi yang tertinggal di halaman sebelumnya
            teks_lalu = ""
            if idx:
                pertama = idx[0]
                naratif = kata[pertama][4].startswith("(")
                j = pertama
                sisa = 0
                if naratif:
                    sisa = n_label
                    while sisa and j > 0 and (j - 1) not in milik:
                        j -= 1
                        sisa -= 1
                    while j > 0 and (j - 1) not in milik and re.fullmatch(r"[A-Z]\.(-[A-Z]\.)?", kata[j - 1][4]):
                        j -= 1  # inisial pembeda (uniquename)
                    selesai = sisa == 0
                else:
                    langkah = 0
                    selesai = kata[j][4].startswith("(")
                    while j > 0 and langkah < 8 and not kata[j][4].startswith("("):
                        prev = kata[j - 1][4]
                        if (j - 1) in milik or prev.endswith(";"):
                            selesai = True
                            break
                        j -= 1
                        langkah += 1
                        selesai = kata[j][4].startswith("(")
                # Kata penulis yang dipenggal di akhir baris sebelumnya ("Lamer-" + "sdorf").
                if j > 0 and kata[j - 1][4].endswith("-") and kata[j - 1][6:8] != kata[j][6:8]:
                    j -= 1
                # Sitasi yang terpotong pergantian halaman: lanjutkan ke akhir halaman sebelumnya.
                if j == 0 and not selesai and page.number > 0:
                    lalu = semua[page.number - 1]
                    k = len(lalu)
                    if naratif:
                        k = max(0, k - sisa)
                    else:
                        while k > 0 and len(lalu) - k < 8:
                            k -= 1
                            if lalu[k][4].startswith("("):
                                break
                    potong = lalu[k:]
                    if potong:
                        quads_lalu = [pymupdf.Rect(w[:4]) for w in potong]
                        teks_lalu = " ".join(w[4] for w in potong) + " "
                rentang = list(range(j, idx[-1] + 1))
                quads = [rect_kata[k] for k in rentang]
                teks_sitasi = teks_lalu + " ".join(kata[k][4] for k in rentang)
                konteks = " ".join(w[4] for w in kata[max(0, j - 40) : j])
            else:  # teks tak terbaca: sorot area tautan saja
                naratif = False
                quads = [r]
                teks_sitasi = page.get_textbox(r).strip() or f"[{kunci}]"
                konteks = ""

            # Lokator halaman bisa berada setelah tahun: "(Tawosi dkk., 2022, hlm. 5)"
            sesudah = " ".join(w[4] for w in kata[idx[-1] + 1 : idx[-1] + 4]) if idx else ""
            kalimat = re.split(r"(?<=[.!?])\s+(?=[A-Z])", konteks)[-1] if konteks else ""
            langsung = bool(LOKATOR.search(teks_sitasi + " " + sesudah)) or bool(PETIK.search(kalimat))

            jenis = "Rujukan langsung (kutipan langsung)" if langsung else "Rujukan tidak langsung (parafrase)"
            alasan = (
                "Ada tanda petik dan/atau nomor halaman pada sitasi."
                if langsung
                else "Isi sumber ditulis ulang dengan kata-kata penulis; tidak ada tanda petik dan tidak ada nomor halaman."
            )
            bentuk = "naratif: Penulis (tahun)" if naratif else "dalam kurung: (Penulis, tahun)"
            sumber = f"{label_penulis(info['famili'])} ({info['tahun']}). {info['judul']}."
            if info["wadah"]:
                sumber += f" {info['wadah']}."
            letak = bagian(page.number, quads[0].y0) if quads else ""
            isi = f"{jenis}\n{alasan}\nBentuk sitasi: {bentuk}.\n"
            if letak:
                isi += f"Letak di proposal: {letak}.\n"
            isi += f"Sumber: {sumber}\nKunci bib: {kunci}"
            catat = []
            for pg, qs in ((doc[page.number - 1], quads_lalu), (page, quads)):
                if not qs:
                    continue
                annot = pg.add_highlight_annot(qs)
                annot.set_colors(stroke=HIJAU if langsung else KUNING)
                annot.set_info(title="Langsung" if langsung else "Tidak langsung", subject=jenis, content=isi)
                annot.update()
                catat.append((pg.number, annot.xref))
            tunda.append(dict(kunci=kunci, hal=page.number, isi=isi, annot=catat))

            stat["langsung" if langsung else "tidak langsung"] += 1
            daftar.append((page.number + 1, kunci, teks_sitasi, "langsung" if langsung else "tidak langsung"))

    # Pasangkan setiap sorotan dengan data sitasi naskah (bagian sumber yang dirujuk): halaman sama dulu,
    # lalu halaman terdekat (sitasi yang terpotong halaman, simpul diagram).
    sisa = {}
    for (k, hal), lst in bukti.items():
        sisa.setdefault(k, []).extend((hal, c, q) for c, q in lst)
    pasangan = {}
    for jarak in range(0, 4):
        for i, t in enumerate(tunda):
            if i in pasangan:
                continue
            cocok = [e for e in sisa.get(t["kunci"], []) if e[0] is not None and abs(e[0] - t["hal"]) == jarak]
            if cocok:
                pasangan[i] = cocok[0]
                sisa[t["kunci"]].remove(cocok[0])
    for i, t in enumerate(tunda):
        isi = t["isi"]
        if i in pasangan:
            _, c, q = pasangan[i]
            # Letak menurut sumber LaTeX lebih tepat daripada bookmark untuk tabel/gambar yang mengambang.
            m = re.search(r"Letak di proposal: (.*?)\.\n", isi)
            if m:
                bab = m.group(1).split(", Subbab ")[0]
                sub = (c.get("subsection") or "").split(" › ")[-1] or c.get("section") or ""
                if c["chapter"] == "lampiran":
                    baru = " › ".join(x for x in (c.get("section"), c.get("subsection")) if x) or bab
                elif (c.get("section") or "").startswith("Gambar"):
                    baru = f"{bab}, {c['section']}"
                else:
                    baru = f"{bab}, Subbab {sub}" if sub else bab
                isi = isi.replace(m.group(0), f"Letak di proposal: {baru}.\n")
            if c.get("table"):
                isi += f"\nTabel: {c['table']}"
            if q and q.get("quote"):
                isi += (f"\n\nBagian sumber yang dirujuk (hlm. {q['page']} PDF sumber): \u201c{q['quote']}\u201d"
                        f"\n[{q['verdict']}] {q.get('note', '')}"
                        f"\nPDF beranotasi: references/annotated/{c['pdf_anotasi']}.pdf")
            elif not c.get("pdf_anotasi"):
                isi += "\n\nPDF sumber belum tersedia, jadi bagian yang dirujuk belum ditandai."
        for pno, xref in t["annot"]:
            hal = doc[pno]  # simpan objek halaman; anotasi lepas jika halamannya dibuang
            a = hal.load_annot(xref)
            a.set_info(content=isi)
            a.update()


def main() -> int:
    if not PDF_IN.exists():
        print(f"{PDF_IN} tidak ada; jalankan ./build.sh dulu", file=sys.stderr)
        return 1
    bib = baca_bib()
    doc = pymupdf.open(PDF_IN)
    stat: Counter = Counter()
    daftar: list = []
    sorot_dokumen(doc, bib, stat, daftar)

    kunci_unik = len({k for _, k, _, _ in daftar})
    ringkas = (
        f"Sorotan rujukan: {sum(stat.values())} sitasi dari {kunci_unik} sumber.\n"
        f"- Kuning = rujukan tidak langsung (parafrase): {stat['tidak langsung']}\n"
        f"- Hijau = rujukan langsung (kutipan langsung): {stat['langsung']}\n"
        "Klik sorotan untuk membaca catatannya (jenis, bentuk sitasi, sumber)."
    )
    note = doc[0].add_text_annot(pymupdf.Point(40, 40), ringkas, icon="Note")
    note.set_info(title="Ringkasan rujukan")
    note.update()

    doc.save(PDF_OUT, garbage=3, deflate=True)
    print(ringkas)
    for hal, kunci, teks, jenis in daftar:
        print(f"hlm {hal:>3}  {jenis:<15} {kunci:<28} {teks}")
    print(f"-> {PDF_OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
