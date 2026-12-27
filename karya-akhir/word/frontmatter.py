"""Front pages, page numbers and landscape pages for the Word export (called by ``build_docx.py``).

Pandoc only converts the body. This module opens Pandoc's ``body.docx`` and rebuilds what ``\\makefrontmatter``
of the ``uithesis`` class prints in the PDF: cover, halaman judul, orisinalitas, pengesahan, pernyataan AI,
surat pernyataan, persetujuan publikasi, the abstract headers and the daftar isi/gambar/tabel/lampiran (as Word
fields). Wording follows the PDF; names, title and dates come from ``config/settings.tex``. Positions (``x``)
are points from the left margin, measured on the PDF pages.

Sections: cover (no number) | front matter (roman, from i; halaman judul unnumbered) | body (arabic from 1,
number top right, "Universitas Indonesia" bottom right), with a landscape section around each table or
figure that sits in ``UIlandscape`` in the LaTeX source.
"""

from __future__ import annotations

import copy
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

KA = Path(__file__).resolve().parents[1]
C, L, R, J = (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.RIGHT,
              WD_ALIGN_PARAGRAPH.JUSTIFY)
SHADE = "ZZSHADEZZ"  # wraps "cell"/"row" + hex colour, written by build_docx for \cellcolor and \rowcolor


# --------------------------------------------------------------------------- settings.tex
def _group(s: str, i: int) -> tuple[str, int]:
    while s[i].isspace():
        i += 1
    depth, j = 0, i
    while True:
        if s[j] == "\\":
            j += 2
            continue
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return s[i + 1:j], j + 1
        j += 1


class Settings:
    def __init__(self) -> None:
        text = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in (KA / "config/settings.tex").read_text().splitlines())
        self._s = text
        self.judul = self.arg("judul")
        self.judul_en = self.arg("judulInggris")
        self.penulis = self.arg("penulis")
        self.npm = self.arg("npm")
        self.prodi, self.prodi_en = self.args("programStudi", 2)
        self.fakultas, _ = self.args("fakultas", 2)
        self.gelar = self.arg("gelar")
        self.pembimbing = self.arg("pembimbing")
        self.penguji = [self.arg_at(m.end()) for m in re.finditer(r"\\penguji(?![A-Za-z])", text)]
        self.bulan_tahun = self.arg("bulanTahun")
        self.tanggal_siap_sidang = self.arg("tanggalSiapSidang")
        self.tanggal_lulus = self.arg("tanggalLulus")
        self.tahun_akademik = self.arg("tahunAkademik")
        self.kota = self.arg("kota")
        self.tipe, _ = self.args("namaTipeTesis", 2)
        self.ai_platform = self.arg("aiplatform")
        self.tujuan_ai = re.sub(r"\\LaTeX\{\}", "LaTeX", self.arg("tujuanai"))

    def arg_at(self, i: int) -> str:
        return _group(self._s, i)[0]

    def arg(self, name: str) -> str:
        return self.args(name, 1)[0]

    def args(self, name: str, n: int) -> list[str]:
        m = re.search(r"\\%s(?![A-Za-z])" % name, self._s)
        out, i = [], m.end()
        for _ in range(n):
            a, i = _group(self._s, i)
            out.append(a)
        return out


def runs_of(tex: str, upper: bool = False, fmt: str = "") -> list[tuple[str, str]]:
    """``\\textit{..}``/``\\f{..}`` -> italic runs; everything else plain. ``fmt`` adds b/i to every run."""
    out, pos = [], 0
    for m in re.finditer(r"\\(?:textit|f)\{([^}]*)\}", tex):
        out += [(tex[pos:m.start()], fmt), (m.group(1), fmt + "i")]
        pos = m.end()
    out.append((tex[pos:], fmt))
    return [(t.upper() if upper else t, f) for t, f in out if t]


# --------------------------------------------------------------------------- low-level XML
def _el(tag: str, **attrs) -> OxmlElement:
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(k), v)
    return e


def add_field(par, instr: str, placeholder: str = "") -> None:
    def run_with(child):
        r = par.add_run()
        r._r.append(child)
        return r

    run_with(_el("w:fldChar", **{"w:fldCharType": "begin", "w:dirty": "true"}))
    it = _el("w:instrText")
    it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    it.text = f" {instr} "
    run_with(it)
    run_with(_el("w:fldChar", **{"w:fldCharType": "separate"}))
    par.add_run(placeholder)
    run_with(_el("w:fldChar", **{"w:fldCharType": "end"}))


# --------------------------------------------------------------------------- paragraph builder
class Builder:
    """Creates paragraphs and moves each one just before ``anchor``."""

    def __init__(self, doc: Document, anchor) -> None:
        self.doc, self.anchor = doc, anchor

    def p(self, runs=(), align=L, size=12, before=0, after=0, spacing=1.5, page=False, style=None,
          indent=None, first=None, tabs=()):
        par = self.doc.add_paragraph(style=style)
        self.anchor.addprevious(par._p)
        pf = par.paragraph_format
        pf.alignment, pf.space_before, pf.space_after, pf.line_spacing = align, Pt(before), Pt(after), spacing
        pf.page_break_before = page
        if indent is not None:
            pf.left_indent = Pt(indent)
        if first is not None:
            pf.first_line_indent = Pt(first)
        for pos, kind, *leader in tabs:
            pf.tab_stops.add_tab_stop(Pt(pos), kind, *leader)
        if isinstance(runs, str):
            runs = [(runs, "")]
        for text, fmt in runs:
            r = par.add_run(text)
            r.bold, r.italic = "b" in fmt or None, "i" in fmt or None
            r.font.size = Pt(size)
        return par

    def heading(self, text: str, before=0):
        par = self.p([(text, "b")], align=C, before=before, after=24, spacing=1.0, style="Heading 1", page=True)
        return par

    def kv(self, label, value, x, bold="", spacing=1.5, before=0, after=0):
        """``label : value`` with the colon at ``x[1]`` and the value (wrapping) at ``x[2]``."""
        lab_fmt = "b" if "l" in bold else ""
        val = runs_of(value, fmt="b" if "v" in bold else "") if isinstance(value, str) else value
        return self.p([(label, lab_fmt), ("\t:\t", "")] + val, indent=x[2], first=x[0] - x[2],
                      tabs=[(x[1], WD_TAB_ALIGNMENT.LEFT), (x[2], WD_TAB_ALIGNMENT.LEFT)],
                      spacing=spacing, before=before, after=after, align=L)

    def section_break(self, sect_template):
        """Ends the current section here (next page); returns the new ``w:sectPr``."""
        par = self.p(spacing=1.0, size=2)
        sect = copy.deepcopy(sect_template)
        for child in list(sect):
            if child.tag in (qn("w:headerReference"), qn("w:footerReference"), qn("w:titlePg"), qn("w:pgNumType")):
                sect.remove(child)
        par._p.get_or_add_pPr().append(sect)
        return sect


# --------------------------------------------------------------------------- front pages
def cover(b: Builder, st: Settings, judul_page: bool) -> None:
    logo = b.p(align=C, spacing=1.0)
    logo.add_run().add_picture(str(KA / "uithesis-makara.png"), width=Cm(2.5))
    big = dict(align=C, size=14, spacing=1.0)
    b.p([("UNIVERSITAS INDONESIA", "b")], before=24, **big)
    title = runs_of(st.judul, upper=True, fmt="b")
    b.p(title, before=110 if not judul_page else 100, **big).paragraph_format.line_spacing = Pt(18)
    b.p([(st.tipe.upper(), "b")], before=22, **big)
    if judul_page:
        b.p("Diajukan sebagai salah satu syarat untuk memperoleh gelar", align=C, before=10, spacing=1.0)
        b.p(st.gelar, align=C, spacing=1.0)
    b.p([(st.penulis.upper(), "b")], before=90 if judul_page else 110, **big)
    b.p([(st.npm, "b")], **big)
    b.p([(st.fakultas.upper(), "b")], before=95 if judul_page else 95, **big)
    b.p([("PROGRAM STUDI " + st.prodi.upper(), "b")], before=10, **big)
    b.p([(st.kota.upper(), "b")], before=10, **big)
    b.p([(st.bulan_tahun.upper(), "b")], before=6, **big)


def signature_block(b: Builder, st: Settings, before: float) -> None:
    x = (122, 207, 222)
    b.kv("Nama", st.penulis, x, bold="lv", before=before)
    b.kv("NPM", st.npm, x, bold="lv")
    b.kv("Tanda Tangan", "", x, bold="l")
    b.kv("Tanggal", st.tanggal_siap_sidang, x, bold="lv", before=36)


def orisinalitas(b: Builder, st: Settings) -> None:
    b.heading("HALAMAN PERNYATAAN ORISINALITAS")
    for i, line in enumerate(("Karya Akhir ini adalah hasil karya saya sendiri,",
                              "dan semua sumber baik yang dikutip maupun dirujuk",
                              "telah saya nyatakan dengan benar.")):
        b.p([(line, "b")], align=C, before=70 if i == 0 else 0, spacing=2.0)
    signature_block(b, st, before=70)


def pengesahan(b: Builder, st: Settings) -> None:
    b.heading("HALAMAN PENGESAHAN")
    x = (6, 146, 161)
    b.kv(f"{st.tipe} diajukan oleh", [], x)
    b.kv("Nama", st.penulis, x)
    b.kv("NPM", st.npm, x)
    b.kv("Program Studi", st.prodi, x)
    b.kv("Judul", runs_of(st.judul), x)
    b.p([(f"Telah berhasil dipertahankan di hadapan Dewan Penguji dan diterima sebagai bagian persyaratan yang "
          f"diperlukan untuk memperoleh gelar Magister pada Program Studi {st.prodi}, {st.fakultas}, "
          f"Universitas Indonesia.", "b")], align=J, before=30)
    b.p([("DEWAN PENGUJI", "b")], align=C, before=24, after=18)
    tabs = [(88, WD_TAB_ALIGNMENT.LEFT), (103, WD_TAB_ALIGNMENT.LEFT), (326, WD_TAB_ALIGNMENT.LEFT),
            (415, WD_TAB_ALIGNMENT.RIGHT)]
    people = [("Pembimbing 1", st.pembimbing)] + [(f"Penguji {i}", n) for i, n in enumerate(st.penguji, 1)]
    for role, name in people:
        b.p(f"{role}\t:\t{name}\t(\t)", indent=6, tabs=tabs, after=16)
    x = (6, 83, 98)
    b.kv("Ditetapkan di", st.kota, x, before=100)
    b.kv("Tanggal", st.tanggal_lulus, x)


def pernyataan_ai(b: Builder, st: Settings) -> None:
    b.heading("HALAMAN PERNYATAAN PENGGUNAAN KECERDASAN ARTIFISIAL")
    b.p([(f"Saya menyatakan bahwa dalam penyusunan {st.tipe} ini, saya menggunakan teknologi Kecerdasan Buatan "
          f"dengan platform {st.ai_platform} untuk tujuan {st.tujuan_ai} dan saya bertanggung jawab penuh atas "
          f"keakuratan, orisinalitas, dan integritas seluruh isi {st.tipe} ini.", "b")], align=C, before=70)
    signature_block(b, st, before=90)


def surat_pernyataan(b: Builder, st: Settings) -> None:
    b.heading("SURAT PERNYATAAN")
    b.p("Yang bertanda tangan di bawah ini, saya:", after=8)
    x = (6, 137, 152)
    b.kv("Nama", st.penulis, x)
    b.kv("NPM", st.npm, x)
    b.kv("Program Studi", st.prodi, x)
    b.kv("Tahun Akademik", st.tahun_akademik, x)
    b.p(f"menyatakan bahwa saya tidak melakukan kegiatan plagiat dalam penulisan {st.tipe.lower()} saya yang "
        "berjudul:", align=J, before=12)
    title = runs_of(st.judul, upper=True, fmt="b")
    title[0] = ("\u201c" + title[0][0], title[0][1])
    title[-1] = (title[-1][0] + "\u201d", title[-1][1])
    b.p(title, align=C, before=10, indent=6, first=0)
    b.p("Apabila suatu saat nanti terbukti saya melakukan plagiat, maka saya akan menerima sanksi yang telah "
        "ditetapkan.", align=J, before=14)
    b.p("Demikian pernyataan ini saya buat dengan sebenarnya.", before=14)
    b.p(f"{st.kota}, {st.tanggal_siap_sidang}", before=30)
    b.p(f"({st.penulis})", before=50)


def penutup_kata_pengantar(b: Builder, st: Settings) -> None:
    b.p(f"{st.kota}, {st.tanggal_siap_sidang}", align=R, before=18)
    b.p(st.penulis, align=R, before=48)


def persetujuan_publikasi(b: Builder, st: Settings) -> None:
    b.heading("HALAMAN PERNYATAAN PERSETUJUAN PUBLIKASI\nTUGAS AKHIR UNTUK KEPENTINGAN AKADEMIS")
    b.p("Sebagai sivitas akademik Universitas Indonesia, saya yang bertanda tangan di bawah ini:", align=J, after=12)
    x = (6, 137, 152)
    b.kv("Nama", st.penulis, x)
    b.kv("NPM", st.npm, x)
    b.kv("Program Studi", st.prodi, x)
    b.kv("Jenis Karya", st.tipe, x)
    b.p([("demi pengembangan ilmu pengetahuan, menyetujui untuk memberikan kepada Universitas Indonesia ", ""),
         ("Hak Bebas Royalti Noneksklusif (", "b"), ("Non-exclusive Royalty Free Right", "bi"), (")", "b"),
         (" atas karya ilmiah saya yang berjudul:", "")], align=J, before=18)
    b.p(runs_of(st.judul), align=C, before=14)
    b.p([("beserta perangkat yang ada (jika diperlukan). Dengan Hak Bebas Royalti Noneksklusif ini Universitas "
          "Indonesia berhak menyimpan, mengalihmedia/formatkan, mengelola dalam bentuk pangkalan data (", ""),
         ("database", "i"),
         ("), merawat, dan memublikasikan tugas akhir saya selama tetap mencantumkan nama saya sebagai "
          "penulis/pencipta dan sebagai pemilik Hak Cipta.", "")], align=J, before=14)
    b.p("Demikian pernyataan ini saya buat dengan sebenarnya.", before=10)
    x = (131, 204, 219)
    b.kv("Dibuat di", st.kota, x, before=30)
    b.kv("Pada tanggal", st.tanggal_siap_sidang, x)
    b.p("Yang menyatakan", indent=170)
    b.p(f"({st.penulis})", indent=170, before=56)


def abstrak_header(b: Builder, st: Settings, english: bool) -> None:
    if english:
        x, rows = (6, 90, 105), [("Name", st.penulis), ("Study Program", st.prodi_en), ("Title", st.judul_en),
                                 ("Counselor", st.pembimbing)]
    else:
        x, rows = (6, 87, 103), [("Nama", st.penulis), ("Program Studi", st.prodi), ("Judul", st.judul),
                                 ("Pembimbing", st.pembimbing)]
    for label, value in rows:
        b.kv(label, value, x, spacing=1.0)
    b.p(spacing=1.0, after=12)


def daftar(b: Builder, title: str, instr: str) -> None:
    b.heading(title)
    par = b.p(spacing=1.5)
    add_field(par, instr, "Klik kanan lalu pilih Update Field untuk mengisi daftar ini.")


class Bookmarks:
    def __init__(self, doc: Document) -> None:
        ids = [int(e.get(qn("w:id"))) for e in doc.element.body.iter(qn("w:bookmarkStart"))]
        self.next_id, self.n = max(ids, default=0) + 1, 0

    def wrap(self, par) -> str:
        self.n += 1
        name = f"_Daftar{self.n}"
        start = _el("w:bookmarkStart", **{"w:id": str(self.next_id), "w:name": name})
        end = _el("w:bookmarkEnd", **{"w:id": str(self.next_id)})
        self.next_id += 1
        ppr = par._p.find(qn("w:pPr"))
        (ppr.addnext(start) if ppr is not None else par._p.insert(0, start))
        par._p.append(end)
        return name


def daftar_entries(b: Builder, title: str, entries, label_width: float) -> None:
    """A list of captions with dot leaders and PAGEREF page numbers (no TOC \\t switch: its separator
    follows the Windows/macOS region, a comma or a semicolon, so one spelling fails somewhere)."""
    b.heading(title)
    tabs = [(label_width, WD_TAB_ALIGNMENT.LEFT), (425, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)]
    for label, text, bookmark in entries:
        par = b.p(f"{label}\t{text}\t", indent=label_width, first=-label_width, tabs=tabs, spacing=1.0,
                  after=6)
        add_field(par, f"PAGEREF {bookmark} \\h", "0")


def collect(doc: Document, styles: tuple[str, ...], marks: Bookmarks):
    out = []
    for par in doc.paragraphs:
        if par.style.name in styles:
            words = par.text.split(maxsplit=2)
            label, text = " ".join(words[:2]).rstrip(":"), words[2] if len(words) > 2 else ""
            out.append((label, text, marks.wrap(par)))
    return out


# --------------------------------------------------------------------------- page numbers and sections
def _page_number_par(part, align):
    par = part.paragraphs[0]
    par.paragraph_format.alignment = align
    add_field(par, "PAGE", "1")
    return par


def _set_pgnum(section, fmt: str, start: int | None) -> None:
    sect = section._sectPr
    for old in sect.findall(qn("w:pgNumType")):
        sect.remove(old)
    attrs = {"w:fmt": fmt}
    if start is not None:
        attrs["w:start"] = str(start)
    pg = _el("w:pgNumType", **attrs)
    # pgNumType follows pgSz/pgMar/paperSrc/pgBorders/lnNumType in the schema.
    after = [qn(t) for t in ("w:pgSz", "w:pgMar", "w:paperSrc", "w:pgBorders", "w:lnNumType")]
    last = None
    for child in sect:
        if child.tag in after:
            last = child
    if last is not None:
        last.addnext(pg)
    else:
        sect.insert(0, pg)


def _landscape(section) -> None:
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = Cm(29.7), Cm(21)


def _clear(part) -> None:
    part.is_linked_to_previous = False
    for p in part.paragraphs:
        for r in list(p.runs):
            r._r.getparent().remove(r._r)


def setup_sections(doc: Document, landscape_ids: set[int]) -> None:
    secs = list(doc.sections)
    for s in secs:
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.orientation = WD_ORIENT.PORTRAIT
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(3)
        s.header_distance = s.footer_distance = Cm(1.5)
    cover, front, body = secs[0], secs[1], secs[2]
    for part in (cover.header, cover.footer):
        _clear(part)
    _set_pgnum(front, "lowerRoman", 1)
    front.different_first_page_header_footer = True
    for part in (front.header, front.first_page_header, front.first_page_footer, front.footer):
        _clear(part)
    _page_number_par(front.footer, C)
    _set_pgnum(body, "decimal", 1)
    for part in (body.header, body.footer):
        _clear(part)
    _page_number_par(body.header, R)
    par = body.footer.paragraphs[0]
    par.paragraph_format.alignment = R
    r = par.add_run("Universitas Indonesia")
    r.bold, r.font.size = True, Pt(9)
    for i, s in enumerate(secs):
        if i in landscape_ids:
            _landscape(s)


def landscape_blocks(doc: Document, labels: list[str], sect_template) -> set[int]:
    """Wrap each listed caption's table or figure in its own landscape section; returns section indices."""
    body, ends = doc.element.body, []
    for label in labels:
        cap = next((p for p in doc.paragraphs
                    if p.style.name in ("Table Caption", "Image Caption") and p.text.startswith(label + " ")), None)
        if cap is None:
            print(f"  warning: landscape caption {label} not found")
            continue
        start = end = cap._p
        if cap.style.name == "Table Caption":
            nxt = start.getnext()
            while nxt is not None and nxt.tag != qn("w:tbl"):
                nxt = nxt.getnext()
            end = nxt
        else:
            prev = start.getprevious()
            while prev is not None and not list(prev.iter(qn("w:drawing"))):
                prev = prev.getprevious()
            start = prev
            nxt = cap._p.getnext()
            while nxt is not None and nxt.tag != qn("w:p"):
                nxt = nxt.getnext()
            if nxt is not None and "".join(nxt.itertext()).startswith("Keterangan"):
                end = nxt
        Builder(doc, start).section_break(sect_template)
        ends.append(Builder(doc, end.getnext()).section_break(sect_template))
    sects = list(body.iter(qn("w:sectPr")))
    return {i for i, sect in enumerate(sects) if any(sect is e for e in ends)}


def fit_widths(doc: Document, landscape_ids: set[int]) -> None:
    """Pandoc sizes table columns and images for its own page; resize them to this page's text block.

    A table keeps the share of the text width that its LaTeX column spec gives (``tblW`` in fiftieths of a
    percent); a figure on a landscape page is enlarged to the landscape text block.
    """
    text_twips = {False: round(15 * 567), True: round(23.7 * 567)}
    sec = 0
    for el in doc.element.body.iterchildren():
        land = sec in landscape_ids
        if el.tag == qn("w:tbl"):
            tblw = el.find(f"{qn('w:tblPr')}/{qn('w:tblW')}")
            cols = el.findall(f"{qn('w:tblGrid')}/{qn('w:gridCol')}")
            if tblw is not None and tblw.get(qn("w:type")) == "pct" and cols:
                # The PDF adds the cell padding to the column widths, so a spec of 0.86-0.92\linewidth fills
                # the text block there; in Word the padding is inside the column, so such a table is stretched.
                share = int(tblw.get(qn("w:w"))) / 5000
                target = (1.0 if share >= 0.75 else share) * text_twips[land]
                factor = target / sum(int(c.get(qn("w:w"))) for c in cols)
                for c in cols:
                    c.set(qn("w:w"), str(round(int(c.get(qn("w:w"))) * factor)))
                tblw.set(qn("w:type"), "dxa")
                tblw.set(qn("w:w"), str(round(target)))
            if el.find(f"{qn('w:tblPr')}/{qn('w:jc')}") is None:  # tables are centred in the PDF
                tblw_any = el.find(f"{qn('w:tblPr')}/{qn('w:tblW')}")
                jc = _el("w:jc", **{"w:val": "center"})
                tblw_any.addnext(jc) if tblw_any is not None else el.find(qn("w:tblPr")).append(jc)
        elif land:
            for extent in el.iter(qn("wp:extent")):
                cx, cy = int(extent.get("cx")), int(extent.get("cy"))
                factor = min(23.7 * 360000 / cx, 12.5 * 360000 / cy)
                for ext in [extent, *el.iter(qn("a:ext"))]:
                    ext.set("cx", str(round(cx * factor)))
                    ext.set("cy", str(round(cy * factor)))
        if el.tag == qn("w:p") and el.find(f"{qn('w:pPr')}/{qn('w:sectPr')}") is not None:
            sec += 1


def align_right_columns(doc: Document, right_cols: list[list[int]]) -> None:
    """Right-align the cells of the PDF's E (number) columns; ``right_cols`` is per table, in order."""
    if len(doc.tables) != len(right_cols):
        print(f"  warning: {len(doc.tables)} tables in Word but {len(right_cols)} tabulars in LaTeX; "
              "number columns left as they are")
        return
    for table, cols in zip(doc.tables, right_cols):
        for row in table.rows:
            for k in cols:
                if k < len(row.cells):
                    for par in row.cells[k].paragraphs:
                        par.paragraph_format.alignment = R


def shade_cells(doc: Document) -> None:
    """Turn the colour tokens left in table cells back into cell shading (whole row for \\rowcolor)."""
    token = re.compile(rf"{SHADE}(cell|row)([0-9A-Fa-f]{{6}}){SHADE}\s*")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for t in cell._tc.iter(qn("w:t")):
                    for kind, hex_ in token.findall(t.text or ""):
                        for c in (row.cells if kind == "row" else [cell]):
                            tcpr = c._tc.get_or_add_tcPr()
                            if tcpr.find(qn("w:shd")) is None:
                                shd = _el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": hex_.upper()})
                                later = {qn(t) for t in ("w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText",
                                                         "w:vAlign", "w:hideMark")}  # schema order
                                anchor = next((e for e in tcpr if e.tag in later), None)
                                anchor.addprevious(shd) if anchor is not None else tcpr.append(shd)
                    t.text = token.sub("", t.text or "")


def fix_settings(doc: Document) -> None:
    s = doc.settings.element
    if s.find(qn("w:updateFields")) is None:
        later = ("w:hdrShapeDefaults", "w:footnotePr", "w:endnotePr", "w:compat", "w:docVars", "w:rsids",
                 "m:mathPr", "w:attachedSchema", "w:themeFontLang", "w:clrSchemeMapping")
        upd = _el("w:updateFields", **{"w:val": "true"})
        anchor = next((c for c in s if c.tag in {qn(t) for t in later}), None)
        anchor.addprevious(upd) if anchor is not None else s.append(upd)
    compat = s.find(qn("w:compat"))
    if compat is None:
        compat = _el("w:compat")
        s.append(compat)
    if compat.find(qn("w:doNotExpandShiftReturn")) is None:
        # Justified lines ending in a manual line break (Sistematika Penulisan) are not stretched.
        compat.insert(0, _el("w:doNotExpandShiftReturn"))


def list_paragraphs(doc: Document) -> None:
    """Numbered and bulleted items in the text (not in table cells) get the body-text spacing and justification."""
    for par in doc.paragraphs:
        ppr = par._p.find(qn("w:pPr"))
        if ppr is not None and ppr.find(qn("w:numPr")) is not None:
            par.paragraph_format.line_spacing = 1.5
            par.paragraph_format.alignment = J


def lampiran_styles(doc: Document) -> None:
    """Appendix headings get their own styles (outline level 9) so they feed Daftar Lampiran, not Daftar Isi."""
    styles = doc.styles
    made = {}
    for base, name in (("Heading 1", "Judul Lampiran"), ("Heading 2", "Subjudul Lampiran")):
        st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = styles[base]
        ppr = st.element.get_or_add_pPr()
        ppr.append(_el("w:outlineLvl", **{"w:val": "9"}))
        made[base] = st
    in_appendix = False
    for p in doc.paragraphs:
        if p.style.name == "Heading 1":
            in_appendix = p.text.startswith("Lampiran ")
        if in_appendix and p.style.name in made:
            p.style = made[p.style.name]


# --------------------------------------------------------------------------- entry point
def _find(doc: Document, style_prefix: str, text_start: str):
    for p in doc.paragraphs:
        if p.style.name.startswith(style_prefix) and p.text.startswith(text_start):
            return p
    raise LookupError(text_start)


def finish(src: Path, dst: Path, landscape: list[str], right_cols: list[list[int]]) -> None:
    doc = Document(src)
    st = Settings()
    body_sect = copy.deepcopy(doc.element.body.find(qn("w:sectPr")))
    # Pandoc 3 ends a section before every chapter; Heading 1 already breaks the page, and the sections
    # are rebuilt below, so those breaks go.
    for sect in list(doc.element.body.iter(qn("w:sectPr"))):
        ppr = sect.getparent()
        if ppr.tag == qn("w:pPr"):
            par = ppr.getparent()
            ppr.remove(sect)
            if not "".join(par.itertext()).strip():
                par.getparent().remove(par)

    lampiran_styles(doc)
    list_paragraphs(doc)
    align_right_columns(doc, right_cols)
    shade_cells(doc)
    for name in ("KATA PENGANTAR", "ABSTRAK", "ABSTRACT"):
        h = _find(doc, "Heading 1", name)
        for r in h.runs:
            r.font.size = Pt(12)

    kp = _find(doc, "Heading 1", "KATA PENGANTAR")._p
    b = Builder(doc, kp)
    cover(b, st, judul_page=False)
    b.section_break(body_sect)
    cover(b, st, judul_page=True)
    for page in (orisinalitas, pengesahan, pernyataan_ai, surat_pernyataan):
        page(b, st)

    abstrak = _find(doc, "Heading 1", "ABSTRAK")._p
    b = Builder(doc, abstrak)
    penutup_kata_pengantar(b, st)
    persetujuan_publikasi(b, st)
    abstrak_header(Builder(doc, abstrak.getnext()), st, english=False)
    abstract = _find(doc, "Heading 1", "ABSTRACT")._p
    abstrak_header(Builder(doc, abstract.getnext()), st, english=True)

    # The lists go before Daftar Istilah when the manuscript has one, so the order matches the PDF.
    try:
        first = _find(doc, "Heading 1", "DAFTAR ISTILAH")._p
    except LookupError:
        first = _find(doc, "Heading 1", "BAB 1")._p
    b = Builder(doc, first)
    daftar(b, "DAFTAR ISI", 'TOC \\o "1-3" \\h \\z \\u')
    marks = Bookmarks(doc)
    daftar_entries(b, "DAFTAR GAMBAR", collect(doc, ("Image Caption",), marks), 70)
    daftar_entries(b, "DAFTAR TABEL", collect(doc, ("Table Caption",), marks), 60)
    daftar_entries(b, "DAFTAR LAMPIRAN", collect(doc, ("Judul Lampiran",), marks), 75)
    Builder(doc, _find(doc, "Heading 1", "BAB 1")._p).section_break(body_sect)

    ids = landscape_blocks(doc, landscape, body_sect)
    setup_sections(doc, ids)
    fit_widths(doc, ids)
    fix_settings(doc)
    doc.save(dst)
