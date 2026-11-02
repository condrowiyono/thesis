"""Gate 1 (telusur): build the traceability workbook for the interview guide (Tabel 3.15).

Rows come straight from the Referensi column of Tabel 3.15 in bab3.tex: question -> reference -> the claim and its
line in the current chapters -> verbatim evidence with printed page from the full text (references/classified/).
Evidence and verdicts live in the EV table below (verified by hand against the PDFs); findings in temuan.json;
abstracts in abstracts.json; N1 quotes in n1_quotes.json.

Usage (repo root):  .venv/bin/python karya-akhir/gates/traceability/build_workbook.py
Output: notes/traceability/telusur-literatur-pertanyaan-wawancara.xlsx (close it in Excel first).
"""
import json
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path("/Users/condro/Personal/School/thesis")
KA = ROOT / "karya-akhir"
SP = Path(__file__).resolve().parent
import os
OUT = Path(os.environ.get("TELUSUR_OUT", ROOT / "notes/traceability/telusur-literatur-pertanyaan-wawancara.xlsx"))
ABS = json.load(open(SP / "abstracts.json"))
N1 = json.load(open(SP / "n1_quotes.json"))
TEX = {n: (KA / f"src/01-body/{n}.tex").read_text().splitlines() for n in ("bab1", "bab2", "bab3")}

# --- labels -> numbers (from the last build) ----------------------------------------------------------
LABELS = {}
for aux in [KA / "thesis.aux", *(KA / "src/01-body").glob("*.aux")]:
    if aux.exists():
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", aux.read_text(errors="ignore")):
            LABELS.setdefault(m.group(1), (m.group(2), m.group(3)))

SHORT = {
    "creswell2018": "Creswell dan Creswell (2018)", "usman2018": "Usman dkk. (2018)",
    "cataldo2008": "Cataldo dkk. (2008)", "ebert2001": "Ebert dan De Neve (2001)",
    "kula2022": "Kula dkk. (2022)", "herbsleb2001": "Herbsleb dkk. (2001)",
    "jorgensen2004": "Jørgensen (2004)", "ijaz2022": "Ijaz dkk. (2022)",
    "britto2015": "Britto dkk. (2015)", "nguyenduc2015": "Nguyen-Duc dkk. (2015)",
    "alqahtani2024": "Alqahtani dkk. (2024)", "khan2021": "J. A. Khan dkk. (2021)",
    "khan2021agile": "A. A. Khan dkk. (2021)", "souidi2024": "Souidi dkk. (2024)",
    "lamersdorf2010": "Lamersdorf dan Münch (2010)", "zahedi2016": "Zahedi dkk. (2016)",
    "herbslebmoitra2001": "Herbsleb dan Moitra (2001)",
}
FILE_PREFIX = {
    "usman2018": "Usman et al. - 2018", "cataldo2008": "Cataldo et al. - 2008", "ebert2001": "Ebert and De Neve - 2001",
    "kula2022": "Kula et al. - 2022", "herbsleb2001": "Herbsleb et al. - 2001", "jorgensen2004": "Jorgensen - 2004",
    "ijaz2022": "Ijaz et al. - 2022", "britto2015": "Britto et al. - 2015", "nguyenduc2015": "Nguyen-Duc et al. - 2015",
    "alqahtani2024": "Alqahtani et al. - 2024", "khan2021": "Khan et al. - 2021 - Empirical",
    "lamersdorf2010": "Lamersdorf and Münch - 2010", "zahedi2016": "Zahedi et al. - 2016",
    "souidi2024": "Souidi et al. - 2024", "creswell2018": "Creswell and Creswell - 2018",
}


BIBTXT = (KA / "config/references.bib").read_text()
_ACC = {r'{\"o}': "ö", r'{\"u}': "ü", r'{\"a}': "ä", r"{\o}": "ø", r"{\'e}": "é"}


def bib_short(key):
    m = re.search(r"@\w+\{" + re.escape(key) + r",(.*?)\n\}", BIBTXT, re.S)
    if not m:
        return f"[{key}]"
    body = m.group(1)
    au = re.search(r"author\s*=\s*\{(.*)\},?\s*\n", body).group(1)
    yr = re.search(r"year\s*=\s*\{(\d{4})", body).group(1)
    for a_, b_ in _ACC.items():
        au = au.replace(a_, b_)
    fam = [x.split(",")[0].strip().strip("{}") for x in au.split(" and ")]
    who = fam[0] if len(fam) == 1 else (f"{fam[0]} dan {fam[1]}" if len(fam) == 2 else f"{fam[0]} dkk.")
    return f"{who} ({yr})"


def ref_label(lbl):
    return LABELS.get(lbl, ("?", "?"))[0]


def cite_text(keys, paren):
    out = []
    for k in [x.strip() for x in keys.split(",")]:
        s = SHORT.get(k) or bib_short(k)
        out.append(re.sub(r" \((.*)\)$", r", \1", s) if paren else s)
    return "(" + "; ".join(out) + ")" if paren else "; ".join(out)


def plain(s):
    s = re.sub(r"\\textcite\{([^}]*)\}", lambda m: cite_text(m.group(1), False), s)
    s = re.sub(r"\\parencite\{([^}]*)\}", lambda m: cite_text(m.group(1), True), s)
    s = re.sub(r"(Subbab|Tabel|Gambar|Bab|Lampiran|Persamaan)~\\ref\{([^}]*)\}",
               lambda m: f"{m.group(1)} {ref_label(m.group(2))}", s)
    s = re.sub(r"\\ref\{([^}]*)\}", lambda m: ref_label(m.group(1)), s)
    for _ in range(2):
        s = re.sub(r"\\(?:f|bo|textit|emph|textbf)\{([^{}]*)\}", r"\1", s)
    s = s.replace("\\%", "%").replace("~", " ").replace("---", "—").replace("--", "–").replace("``", "“").replace("''", "”")
    return re.sub(r"\s+", " ", s).strip()


def section_range(label):
    """(file, first line, last line) of the (sub)section or table carrying \\label{label}."""
    for name, lines in TEX.items():
        for i, ln in enumerate(lines):
            if f"\\label{{{label}}}" in ln or f"\\UIlongtablelabel{{{label}}}" in ln:
                if label.startswith("tab:"):
                    start = max(0, i - 4)
                    end = next(j for j in range(i, len(lines)) if re.search(r"\\end\{(table|UIlongtable)\}", lines[j]))
                    return name, start, end
                end = next((j for j in range(i + 1, len(lines)) if re.match(r"\\(sub)?section\{|\\chapter\{", lines[j])),
                           len(lines))
                return name, i, end
    raise KeyError(label)


def claim(label, key):
    name, a, b = section_range(label)
    sents, rows = [], []
    for i in range(a, b):
        ln = TEX[name][i]
        if ln.lstrip().startswith("%") or key not in ln:
            continue
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", ln.strip())
        j = 0
        while j < len(parts):
            if re.search(r"\{[^}]*\b" + key + r"\b[^}]*\}", parts[j]):
                sents.append(plain(parts[j])); rows.append(i + 1)
                extra = 0
                while j + 1 < len(parts) and extra < 3 and not re.search(r"\\(text|paren)cite", parts[j + 1]):
                    j += 1; extra += 1
                    sents.append(plain(parts[j]))
            j += 1
    num = ref_label(label)
    kind = "Tabel" if label.startswith("tab:") else ("Subbab" if num.count(".") else "Bab")
    loc = f"{kind} {num} ({name}.tex baris {', '.join(map(str, sorted(set(rows))))})" if rows else f"{kind} {num}"
    return " ".join(sents), loc


# --- questions and their references, straight from Tabel 3.15 -------------------------------------------
_, a, b = section_range("tab:panduanKonfirmasi")
Q = {}
for ln in TEX["bab3"][a:b + 1]:
    m = re.match(r"\s*(K\d+) & (.*?) & (.*?) & (.*?) \\\\ \\hline", ln)
    if m:
        Q[m.group(1)] = dict(q=plain(m.group(2)), dim=plain(m.group(3)), ref=plain(m.group(4)),
                             keys=re.findall(r"\\textcite\{([^}]*)\}", m.group(4)))
assert len(Q) == 10, sorted(Q)  # K1–K10; update when Tabel 3.15 gains or loses a question

LANGSUNG, SEBAGIAN, TIDAK, BELUM, TANPA = ("Mendukung langsung", "Mendukung sebagian", "Tidak ditemukan",
                                           "Belum dapat diperiksa", "Tanpa rujukan literatur")
FULL = "Teks lengkap (PDF + Markdown di repo)"

# (K, key) -> where the claim lives, why it matters for the question, evidence, verdict, notes
EV = {
    ("K1", "creswell2018"): dict(
        where="sec:desainPenelitian", kait="Kuat", bahan="Belum tersedia (buku)",
        alasan="K1 adalah langkah konfirmasi kualitatif atas temuan kuantitatif, yaitu fase kedua rancangan explanatory sequential.",
        lsum="—", kutip="", nilai=BELUM,
        catatan="Buku teks; isinya standar, tetapi nomor halaman perlu dicatat untuk sitasi.",
        lanjut="Pinjam buku edisi ke-5 (2018); catat halaman bab rancangan explanatory sequential."),
    ("K1", "usman2018"): dict(
        where="sec:desainPenelitian", kait="Kuat", bahan=FULL,
        alasan="Preseden metodologis: data arsip estimasi dipadukan dengan wawancara, dan wawancara dipakai untuk membahas hasil analisis bersama partisipan, persis fungsi K1.",
        lsum="Abstrak (hlm. 21); §4.5 (hlm. 32); §5.3.4 (hlm. 34)",
        kutip="Method: We performed an exploratory longitudinal case study. The data collection was operationalized through archival research and semi-structured interviews. [hlm. 21]\n\nBesides understanding the effort estimation processes used in the case, the interviews were also used to discuss the results with the participants. [hlm. 32]\n\n… in our limited sample the multi-site PCs have a stronger underestimation bias than co-located PCs, i.e., they incur larger effort overruns (as compared to the estimates). The interviewees attribute this to the inherent difficulties related to communication and coordination present in multi-site arrangements. [hlm. 34]",
        nilai=LANGSUNG,
        catatan="Klaim lama ('akurasi pemahaman terbaik dicapai melalui gabungan bukti historis dan penilaian kontekstual') tidak ada di sumber dan telah dirumuskan ulang sebagai preseden metodologis (T12).",
        lanjut="—"),
    ("K2", "cataldo2008"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K2 menanyakan asal effort tambahan (integrasi, code review); integrasi antarkomponen yang dikerjakan situs berbeda adalah titik kebutuhan koordinasi menurut teori kongruensi.",
        lsum="§7 Kesimpulan (hlm. 9)",
        kutip="The statistical analyses showed that when developers' coordination patterns are congruent with their coordination needs, the resolution time of modification requests was, on average, reduced by 32% when considering the collective effect of all four measures of congruence. [hlm. 9]",
        nilai=LANGSUNG,
        catatan="Angka 32% adalah rata-rata (efek gabungan empat ukuran), bukan 'hingga'; rumusan naskah telah disesuaikan (T11). Luaran studi adalah waktu penyelesaian, bukan effort.",
        lanjut="—"),
    ("K2", "ebert2001"): dict(
        where="sec:faktorKeberhasilanGsd", kait="Kuat", bahan=FULL,
        alasan="Build berkelanjutan dan aturan integrasi/manajemen konfigurasi lintas situs berkaitan dengan pilihan 'integrasi' pada K2 dan uji spesifisitas Integration Effort.",
        lsum="hlm. 63, 67, 69",
        kutip="Collocated teams achieved an efficiency improvement during initial validation activities of over 50 percent, meaning that with the same amount of defects in design and code, those teams sitting in one location needed less than half the time for defect detection. [hlm. 63]\n\nIncrements toward a stable build proved one of the key success factors in global development. We realized that a project's cycle time is heavily impacted by whether continuous build is globally applied. [hlm. 67]\n\nRigorously enforce CM and build management rules (such as branching, merging, and synchronization frequency) and provide the necessary tool support. [hlm. 69]",
        nilai=LANGSUNG,
        catatan="Klaim lama salah: studi kasusnya Alcatel (bukan Philips); tidak ada '200 proyek selama satu dekade' maupun 'empat area kritis'. Naskah telah diperbaiki (T8).",
        lanjut="—"),
    ("K2", "kula2022"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="Ketergantungan antartugas adalah mekanisme koordinasi yang digali K2.",
        lsum="Abstrak (hlm. 3573)",
        kutip="We find that factors such as requirements refinement, task dependencies, organizational alignment and organizational politics are perceived to have the greatest impact on on-time delivery, whereas proxy measures such as project size, number of dependencies, historical delivery performance and team familiarity can help explain a large degree of schedule deviations. [hlm. 3573]",
        nilai=LANGSUNG,
        catatan="Studi kasus metode campuran di ING (185 tim). Luaran studi adalah deviasi jadwal, bukan effort.",
        lanjut="—"),
    ("K3", "herbsleb2001"): dict(
        where="sec:gsdTantangan", kait="Sedang", bahan=FULL,
        alasan="K3 menanyakan hambatan komunikasi lintas situs; studi ini mengukur pola komunikasi lintas situs dan kesulitan menghubungi rekan jarak jauh.",
        lsum="hlm. 85, 86, 87",
        kutip="In contrast, MRs which involved more than one site took 12.7 days, more than 2.5 times as long, to complete. [hlm. 85]\n\nGiven these findings, it seems highly likely that characteristics of social \"networks,\" and cross-site communication and coordination issues are critical to achieving speed in multi-site development. [hlm. 86]\n\n(S1, S2) People I need to communicate with are difficult to find. [butir survei dengan perbedaan signifikan lokal vs jarak jauh, hlm. 87]",
        nilai=LANGSUNG,
        catatan="Setelah revisi naskah. Klaim lama memuat dua hal yang tidak ada di sumber: 'kakas kolaborasi terbaik' dan klasifikasi komunikasi–koordinasi–kontrol (T7). Hambatan bahasa hanya disebut di pendahuluan (hlm. 81) dengan mengutip studi lain, sehingga kaitan ke bagian 'hambatan bahasa' pada K3 bersifat sedang.",
        lanjut="—"),
    ("K3", "kula2022"): dict(
        where="sec:koordinasiLintasSitus", kait="Sedang", bahan=FULL,
        alasan="Perubahan PRD yang tidak terkomunikasikan (K3) adalah salah satu bentuk masalah penghalusan kebutuhan.",
        lsum="Abstrak (hlm. 3573)",
        kutip="We find that factors such as requirements refinement, task dependencies, organizational alignment and organizational politics are perceived to have the greatest impact on on-time delivery … [hlm. 3573]",
        nilai=LANGSUNG,
        catatan="Kaitan ke K3 tidak langsung: penghalusan kebutuhan secara umum, bukan komunikasi perubahan PRD lintas situs. Britto dkk. (2015, hlm. 43) lebih langsung: 39,2% responden menyebut kebutuhan yang tidak jelas, tidak stabil, atau salah dokumentasi memengaruhi akurasi estimasi (opsional ditambahkan ke K3).",
        lanjut="Opsional: tambahkan Britto dkk. (2015) ke K3."),
    ("K4", "jorgensen2004"): dict(
        where="sec:effortEstimation", kait="Kuat", bahan=FULL,
        alasan="Estimasi OKR di XYZ adalah penilaian pakar oleh lead; Jørgensen membahas langsung untung-rugi pakar mengestimasi pekerjaannya sendiri dibandingkan pekerjaan orang lain, yaitu inti K4.",
        lsum="Abstrak (hlm. 37); §4 (hlm. 46); Kesimpulan (hlm. 55)",
        kutip="The review results suggest that expert estimation is the most frequently applied estimation strategy for software projects, that there is no substantial evidence in favour of use of estimation models … [hlm. 37]\n\nThe decision whether to estimating own work or not may therefore be a trade-off between the potential advantages, e.g., higher motivation for low use of effort, and the disadvantages, e.g., the strong tendency of over-optimism. [hlm. 46]",
        nilai=LANGSUNG,
        catatan="Klaim 'overrun 30–40% umum di industri' yang sebelumnya juga dirujuk ke makalah ini tidak ada di sumber; kalimat itu telah diganti dengan angka Britto dkk. (2015) dan Usman dkk. (2018) (T9).",
        lanjut="—"),
    ("K4", "ijaz2022"): dict(
        where="sec:latarBelakang", kait="Sedang", bahan=FULL,
        alasan="K4 menanyakan siapa penyusun estimasi dan bagaimana bila pelaksana berada di situs lain; Ijaz dkk. menempatkan peran dan kapabilitas anggota sebagai bagian konteks alokasi tugas.",
        lsum="§1 (hlm. 2); §3 (hlm. 6)",
        kutip="Task allocation is performed based on the ability and availability; that decision is taken by the project manager or Scrum master [7]. [hlm. 2]\n\nThese aspects are objectives of software development project, tasks related to the software project development, roles of members in a team, capabilities of members in a team, factors related to the different objects of software development environment, dependencies among the different objects of software development environment, and risks/ challenges of software project development. [hlm. 6]",
        nilai=LANGSUNG,
        catatan="Setelah revisi: klaim dibatasi pada alokasi tugas; kalimat angka 40% (kutipan sekunder dari [4]) dihapus dari Bab 1 (T4).",
        lanjut="—"),
    ("K5", "britto2015"): dict(
        where="sec:gsdTantangan", kait="Kuat", bahan=FULL,
        alasan="K5 menanyakan apakah selisih zona waktu menambah effort; praktisi agile GSD menyebut perbedaan zona waktu sebagai pendorong biaya.",
        lsum="Abstrak (hlm. 38); §IV (hlm. 42)",
        kutip="With regard to effort predictors, global challenges such as cultural and time zone differences were reported … [hlm. 38]\n\nResults show that \"team's skill level\" (71%) was the most selected cost driver, followed by \"communication model\" (65%), \"time zone difference\" (59%), \"team's prior experience\" (55%), \"cultural difference\" (45%) … [hlm. 42]",
        nilai=LANGSUNG,
        catatan="Istilah underestimation didukung di hlm. 44 (overhead komunikasi yang tidak diperhitungkan menyebabkan effort diestimasi terlalu rendah).",
        lanjut="—"),
    ("K5", "nguyenduc2015"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K5 meminta narasumber menilai bobot zona waktu dibandingkan faktor lain; dampak dispersi temporal pada kinerja tim tidak konsisten, dan dispersi temporal menyulitkan penjadwalan rapat (sejalan dengan N1-07).",
        lsum="Abstrak (hlm. 277); §4.2 (hlm. 284)",
        kutip="Temporal dispersion tends to have a negative impact on software quality, but its impact on team performance is inconsistent and can be explained by type of performance. [hlm. 277]\n\nTemporal dispersion leads to time lag in communicating tasks …, difficulty in scheduling meetings … and limited ability to communicate synchronously … [hlm. 284]",
        nilai=LANGSUNG,
        catatan="Angka 46 publikasi terverifikasi (hlm. 277).",
        lanjut="—"),
    ("K6", "alqahtani2024"): dict(
        where="tab:limaDimensiCsf", kait="Sedang", bahan=FULL,
        alasan="K6 menanyakan tribal knowledge; pada kerangka Alqahtani dkk., pengelolaan berbagi pengetahuan adalah CSF dalam dimensi manajemen proyek.",
        lsum="Tabel 1 (hlm. 22350); Tabel 12 (hlm. 22355)",
        kutip="Project Management (PM): Knowledge sharing management; Cultural difference management; Management of time-zone differences; Essential project management processes; Progress Tracking. [Tabel 1, hlm. 22350]\n\nKnowledge sharing management (KSM): local 0.1135, global 0.0348, FAHP ranking 8. [Tabel 12, hlm. 22355]",
        nilai=SEBAGIAN,
        catatan="Mendukung adanya faktor pengelolaan berbagi pengetahuan, tetapi tidak membahas ketergantungan pada individu kunci atau single point of failure (isi baris 'Pengetahuan dan Kepercayaan' Tabel 2.2 berasal dari adaptasi peneliti). Makalah ini juga tidak membahas estimasi sama sekali; klaim terkait di Subbab 2.1.3 dan Tabel 2.3 telah diperbaiki (T10).",
        lanjut="—"),
    ("K6", "zahedi2016"): dict(
        where="sec:gsdTantangan", kait="Kuat", bahan=FULL,
        alasan="K6 menanyakan ketergantungan pada pengetahuan yang hanya dimiliki satu tim/orang; Zahedi dkk. menunjukkan biaya berbagi pengetahuan di GSD sering tidak terduga dan mengganggu rencana proyek.",
        lsum="§6.1.1–6.1.2 (hlm. 1005–1006); §10 Diskusi (hlm. 1013)",
        kutip="Knowledge sharing in distributed settings is associated with high cost (P2, P8, P9, P12, P48, P42, P61) that might not be known beforehand (P8, P48). [hlm. 1005]\n\nOur review underscored that sharing knowledge in GSD can be associated with costs (e.g., for travelling between sites, maintaining detailed documentation) that may not be expected beforehand, which impact project plans. Our review also suggests that one of the major challenges of GSD teams is to deal with the context specific tacit knowledge. [hlm. 1013]",
        nilai=LANGSUNG,
        catatan="Menggantikan J. A. Khan dkk. (2021) pada K6; klaim communities of practice yang dulu dirujuk ke khan2021 ternyata berasal dari A. A. Khan dkk. (2021) (T2).",
        lanjut="—"),
    ("K7", "souidi2024"): dict(
        where="sec:faktorKeberhasilanGsd", kait="Kuat", bahan="Belum tersedia (PDF belum dapat diunduh)",
        alasan="K7 menanyakan penyesuaian perencanaan kapasitas triwulanan (pertanyaan penelitian kedua).",
        lsum="—", kutip="", nilai=BELUM,
        catatan="Bab dalam prosiding Springer (LNNS 1123); abstrak juga tidak tersedia di OpenAlex/Semantic Scholar.",
        lanjut="Unduh PDF bila sudah bisa; simpan sebagai 'Souidi et al. - 2024 - Systematic Mapping Study of Planning and Managing Deadlines in Case of Global Software Development.pdf'."),
    ("K7", "britto2015"): dict(
        where="sec:ps5", kait="Sedang", bahan=FULL,
        alasan="K7 menanyakan bentuk penyesuaian yang realistis; Britto dkk. menyerukan cara menghitung dampak overhead komunikasi pada effort.",
        lsum="§V Diskusi (hlm. 44)",
        kutip="The participants of the survey also pointed out that the communication overhead, which is bigger in globally distributed projects, is not properly accounted most of the time by practitioners. It affects the accuracy of the effort estimates, leading to underestimated effort. … We believe that further research should be conducted to identify or develop approaches to calculate the impact of the communication overhead on the overall effort of AGSE projects. [hlm. 44]",
        nilai=LANGSUNG,
        catatan="Setelah revisi naskah: klaim lama ('mekanisme penyesuaian yang mengeksplisitkan variabel GSD') lebih luas dari sumber dan telah dipersempit ke overhead komunikasi (T13).",
        lanjut="—"),
    ("K8", "herbsleb2001"): dict(
        where="sec:ancamanValiditas", kait="Kuat", bahan=FULL,
        alasan="K8 menggali arah hubungan antara penambahan pelaksana dan effort tambahan; Herbsleb dkk. menemukan bahwa keterlambatan pekerjaan lintas situs terutama berjalan melalui jumlah orang yang terlibat.",
        lsum="§3.2 (hlm. 85–86)",
        kutip="Surprisingly, given all other factors, multi-site MRs do not have significantly longer intervals than single-site … [hlm. 85]\n\nIt appears that splitting work across sites slows the work down primarily because it requires the involvement of more people than comparable work accomplished all at one site. [hlm. 86]",
        nilai=LANGSUNG,
        catatan="Rujukan literatur baru untuk K8 (sebelumnya tanpa rujukan, T5); juga dipakai pada butir validitas internal Subbab 3.7.",
        lanjut="—"),
    ("K9", "lamersdorf2010"): dict(
        where="sec:koordinasiLintasSitus", kait="Sedang", bahan=FULL,
        alasan="K9 meminta penjelasan perbedaan antarkombinasi situs (jenis pekerjaan, pola koordinasi, cara estimasi); menurut model ini, faktor seperti budaya atau zona waktu bekerja melalui faktor perantara.",
        lsum="§5 (hlm. 105)",
        kutip="As a result, six goals of GSD projects were identified. These were influenced by 15 influencing factors. However, most of the influences were not direct but via some intermediate factors (e.g., cultural differences causing communication overhead, which impacts productivity and thus development time). [hlm. 105]",
        nilai=LANGSUNG,
        catatan="Setelah revisi naskah. Klaim lama ('survei' yang menemukan jumlah situs sebagai pendorong overhead yang lemah) tidak ada di makalah ini maupun di Lamersdorf dkk. (2009) (T1).",
        lanjut="—"),
    ("K9", "nguyenduc2015"): dict(
        where="sec:koordinasiLintasSitus", kait="Sedang", bahan=FULL,
        alasan="Perbedaan antarkombinasi situs dapat mencerminkan dimensi dispersi yang berbeda; indikator lintas situs dikotomis adalah proksi bagi semua dimensi tersebut.",
        lsum="Abstrak (hlm. 277); §4.1 (hlm. 284)",
        kutip="Different dispersion dimensions are associated with a distinct set of coordination challenges. [hlm. 277]\n\nInterestingly, many studies use a dichotomous variable to distinguish collocated tasks and distributed ones. This measure is a proxy for all other dispersion dimensions … [hlm. 284]",
        nilai=LANGSUNG, catatan="—", lanjut="—"),
    ("K10", "jorgensen2004"): dict(
        where="sec:rumusanMasalah", kait="Kuat", bahan=FULL,
        alasan="K10 menguji akar masalah yang ditetapkan penulis (2026-10-28), yaitu tidak adanya umpan balik estimasi–realisasi per proyek; Jørgensen menyatakan keterampilan estimasi sulit membaik tanpa umpan balik dan menganjurkan umpan balik tentang keterkaitan variabel dengan effort aktual.",
        lsum="§6 (hlm. 53); §6.1 (hlm. 54)",
        kutip="It is hard to improve estimation skills without feedback and training. Lack of estimation feedback and training may, however, be a common situation in software organizations … [hlm. 53]\n\nTo improve the estimation accuracy, several studies from various domains suggest that ''task relation oriented feedback'', i.e., feedback on how different events and variables were related to the actual use of effort, are required … [hlm. 54]",
        nilai=LANGSUNG,
        catatan="Akar masalah baru (umpan balik estimasi–realisasi) menggantikan 'faktor GSD tidak dikonversi menjadi angka estimasi', yang kini menjadi akibatnya.",
        lanjut="—"),
}

# --- styles -------------------------------------------------------------------------------------------
HEAD_FILL, HEAD_FONT = PatternFill("solid", fgColor="1F3864"), Font(bold=True, color="FFFFFF")
INPUT_FILL = PatternFill("solid", fgColor="FFF8E1")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
LINK = Font(color="0563C1", underline="single")
VERDICT_COLORS = {LANGSUNG: "C6EFCE", SEBAGIAN: "FFEB9C", TIDAK: "FFC7CE", BELUM: "E7E6E6", TANPA: "DDEBF7"}
STATUS_COLORS = {"Lolos": "C6EFCE", "Lolos dengan catatan": "FFEB9C", "Perlu revisi": "FFC7CE"}


def table(ws, headers, rows, widths, input_cols=(), freeze_col=3):
    for j, h in enumerate(headers, 1):
        c = ws.cell(1, j, h)
        c.fill, c.font, c.alignment, c.border = HEAD_FILL, HEAD_FONT, WRAP, BORDER
    for i, row in enumerate(rows, 2):
        for j, v in enumerate(row, 1):
            c = ws.cell(i, j, v)
            c.alignment, c.border = WRAP, BORDER
            if j in input_cols:
                c.fill = INPUT_FILL
            if isinstance(v, str) and v.startswith("https://"):
                c.hyperlink, c.font = v, LINK
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(2, freeze_col)
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows) + 1}"
    ws.row_dimensions[1].height = 34


def color_rules(ws, col, last, colors):
    for val, rgb in colors.items():
        ws.conditional_formatting.add(f"{col}2:{col}{last}", FormulaRule(
            formula=[f'${col}2="{val}"'], fill=PatternFill("solid", fgColor=rgb)))


def dropdown(ws, col, last, values):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    dv.error, dv.errorTitle = "Pilih nilai dari daftar.", "Nilai tidak valid"
    ws.add_data_validation(dv)
    dv.add(f"{col}2:{col}{last}")


def doi(key):
    d = ABS.get(key, {}).get("doi")
    return f"https://doi.org/{d}" if d else "—"


wb = Workbook()

# --- Petunjuk ---------------------------------------------------------------------------------------------
ws = wb.active
ws.title = "Petunjuk"
B = Font(bold=True)
lines = [
    ("Uji Telusur Literatur: Pertanyaan Wawancara Konfirmasi (Tabel 3.15)", Font(bold=True, size=14)),
    ("Versi 2, 27 Oktober 2026. Setiap rujukan diperiksa pada teks lengkap (PDF di references/classified/, Markdown di references/md/classified/), kecuali Souidi dkk. (2024) dan Creswell dan Creswell (2018).", None),
    ("", None),
    ("Tujuan", B),
    ("Menguji apakah setiap rujukan pada kolom Referensi Tabel 3.15 benar-benar mendukung klaim yang dikutip di naskah dan relevan dengan pertanyaan wawancara yang dilandasinya. Arah penelusuran: pertanyaan wawancara → rujukan → klaim di naskah → bukti di sumber (kutipan verbatim dan halaman).", None),
    ("", None),
    ("Cara memakai", B),
    ("1. Sheet 'Matriks Telusur': satu baris = satu pasangan pertanyaan–rujukan, diturunkan langsung dari kolom Referensi Tabel 3.15. Kolom klaim dan nomor baris diambil dari naskah terkini.", None),
    ("2. 'Penilaian Claude' adalah hasil pemeriksaan teks lengkap. Konfirmasi dengan membuka sumber pada halaman di kolom 'Lokasi dalam Sumber', lalu isi kolom berlatar kuning: 'Catatan Peneliti', 'Status Uji', 'Diperiksa oleh', 'Tanggal Periksa'.", None),
    ("3. Sheet 'Pertanyaan' merangkum hasil per pertanyaan secara otomatis. Sheet 'Temuan' mencatat masalah yang ditemukan dan perbaikannya di naskah; kolom 'Keputusan Peneliti' untuk Anda.", None),
    ("4. Nomor halaman adalah nomor tercetak pada terbitan (bukan nomor halaman PDF).", None),
    ("", None),
    ("Keterangan Penilaian Claude", B),
    (f"{LANGSUNG}: sumber memuat pernyataan yang sama dengan klaim di naskah.", None),
    (f"{SEBAGIAN}: inti klaim didukung, tetapi sebagian rincian tidak ada di sumber atau rumusannya lebih luas.", None),
    (f"{TIDAK}: sumber sudah diperiksa, tetapi klaim tidak ditemukan atau berasal dari sumber lain.", None),
    (f"{BELUM}: teks lengkap belum tersedia.", None),
    ("", None),
    ("Keterangan Keterkaitan dengan Pertanyaan", B),
    ("Kuat: rujukan membahas langsung hal yang ditanyakan. Sedang: rujukan membahas konsep yang berdekatan. Lemah: kaitannya tidak langsung.", None),
    ("", None),
    ("Keterangan Status Uji (diisi peneliti)", B),
    ("Lolos: klaim terverifikasi pada teks lengkap. Lolos dengan catatan: terverifikasi, tetapi rumusan klaim perlu disesuaikan. Perlu revisi: klaim atau rujukan harus diganti. Belum diuji: belum diperiksa peneliti.", None),
]
for i, (text, font) in enumerate(lines, 1):
    c = ws.cell(i, 1, text)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    if font:
        c.font = font
ws.column_dimensions["A"].width = 130

# --- Matriks Telusur ----------------------------------------------------------------------------------------
ws = wb.create_sheet("Matriks Telusur")
headers = ["No", "Kode", "Pertanyaan Wawancara", "Dimensi / Tujuan", "Kunci Bib", "Rujukan", "DOI",
           "Klaim yang Dirujuk dalam Naskah", "Lokasi Klaim dalam Naskah", "Alasan Keterkaitan dengan Pertanyaan",
           "Keterkaitan dengan Pertanyaan", "Bahan yang Diperiksa", "Lokasi dalam Sumber", "Kutipan Pendukung (verbatim)",
           "Penilaian Claude", "Catatan Pemeriksaan", "Tindak Lanjut",
           "Catatan Peneliti", "Status Uji", "Diperiksa oleh", "Tanggal Periksa"]
rows, missing = [], []
for k in sorted(Q, key=lambda k: int(k[1:])):
    for key in Q[k]["keys"]:
        e = EV.get((k, key))
        if e is None:
            missing.append((k, key)); continue
        if e["where"] == "tab:limaDimensiCsf":
            name, a0, b0 = section_range("tab:limaDimensiCsf")
            ln = [i + 1 for i in range(a0, b0) if "Manajemen Proyek" in TEX[name][i] or "alqahtani2024" in TEX[name][i]]
            kl = "Tabel 2.3 (Lima Dimensi Faktor Keberhasilan PM-GSD, diringkas dari Alqahtani dkk.): " + \
                 " | ".join(re.sub(r"\s*\\\\\s*$", "", plain(TEX[name][i - 1])).replace(" & ", " | ") for i in ln if "&" in TEX[name][i - 1])
            lok = f"Tabel {ref_label('tab:limaDimensiCsf')} ({name}.tex baris {', '.join(map(str, ln))})"
        else:
            kl, lok = claim(e["where"], key)
        rows.append([len(rows) + 1, k, Q[k]["q"], Q[k]["dim"], key, SHORT.get(key, key), doi(key), kl or "(klaim tidak ditemukan di bagian ini)",
                     lok, e["alasan"], e["kait"], e["bahan"], e["lsum"], e["kutip"], e["nilai"], e["catatan"], e["lanjut"],
                     "", "Belum diuji", "", ""])
    if not Q[k]["keys"]:
        rows.append([len(rows) + 1, k, Q[k]["q"], Q[k]["dim"], "—", "Tidak ada rujukan literatur", "—", "—",
                     Q[k]["ref"], "", "—", "—", "—", "", TANPA, "", "", "", "Belum diuji", "", ""])
assert not missing, missing
table(ws, headers, rows, [5, 7, 40, 18, 15, 20, 34, 55, 26, 40, 13, 20, 24, 70, 17, 50, 34, 30, 16, 15, 14],
      input_cols=(18, 19, 20, 21))
last = len(rows) + 1
color_rules(ws, "O", last, VERDICT_COLORS)
color_rules(ws, "S", last, STATUS_COLORS)
dropdown(ws, "O", last, list(VERDICT_COLORS))
dropdown(ws, "S", last, ["Lolos", "Lolos dengan catatan", "Perlu revisi", "Belum diuji"])
dropdown(ws, "K", last, ["Kuat", "Sedang", "Lemah", "—"])
for i in range(2, last + 1):
    ws.cell(i, 21).number_format = "DD/MM/YYYY"

# --- Pertanyaan ---------------------------------------------------------------------------------------------
ws = wb.create_sheet("Pertanyaan")
M = "'Matriks Telusur'"
hdr = ["Kode", "Pertanyaan Wawancara", "Dimensi / Tujuan", "Isi Kolom Referensi (Tabel 3.15)", "Jumlah Rujukan Literatur",
       "Mendukung Langsung", "Mendukung Sebagian", "Tidak Ditemukan", "Belum Dapat Diperiksa", "Lolos Uji", "Perlu Revisi"]
prow = []
for i, k in enumerate(sorted(Q, key=lambda k: int(k[1:])), 2):
    cnt = lambda col, val: f'=COUNTIFS({M}!$B:$B,$A{i},{M}!${col}:${col},"{val}")'
    prow.append([k, Q[k]["q"], Q[k]["dim"], Q[k]["ref"], f'=COUNTIFS({M}!$B:$B,$A{i},{M}!$E:$E,"<>—")',
                 cnt("O", LANGSUNG), cnt("O", SEBAGIAN), cnt("O", TIDAK), cnt("O", BELUM),
                 f'=COUNTIFS({M}!$B:$B,$A{i},{M}!$S:$S,"Lolos")+COUNTIFS({M}!$B:$B,$A{i},{M}!$S:$S,"Lolos dengan catatan")',
                 cnt("S", "Perlu revisi")])
table(ws, hdr, prow, [7, 55, 22, 50, 11, 11, 11, 11, 11, 10, 10])
n = len(prow) + 2
ws.cell(n, 1, "Total").font = B
for j in range(5, 12):
    col = get_column_letter(j)
    c = ws.cell(n, j, f"=SUM({col}2:{col}{n - 1})")
    c.font, c.border = B, BORDER

# --- Daftar Rujukan -----------------------------------------------------------------------------------------
ws = wb.create_sheet("Daftar Rujukan")
ACC = {r'{\"o}': "ö", r'{\"u}': "ü", r"{\o}": "ø"}


def delatex(s):
    for a_, b_ in ACC.items():
        s = s.replace(a_, b_)
    return s.replace("{", "").replace("}", "").replace("---", "—").replace("--", "–")


def authors_apa(a_):
    names = [x.strip() for x in delatex(a_).split(" and ")]
    names = [x if x.endswith(".") else x + "." for x in names]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + ", & " + names[-1]


def venue(r):
    v = delatex(r.get("journaltitle") or r.get("booktitle") or r.get("publisher") or "")
    if r.get("edition"):
        v += f" (edisi ke-{r['edition']})"
    if r.get("volume"):
        v += f", {delatex(r['volume'])}" + (f"({delatex(r['number'])})" if r.get("number") else "")
    if r.get("pages"):
        v += f", {delatex(r['pages'])}"
    return v


JENIS = {"article": "Artikel jurnal", "inproceedings": "Makalah prosiding", "incollection": "Bab dalam prosiding", "book": "Buku"}
used = {}
for r in rows:
    if r[4] != "—":
        used.setdefault(r[4], set()).add(r[1])
keys = sorted(used, key=lambda x: (min(used[x]), x)) + ["khan2021"]
rrows = []
for key in keys:
    r = ABS[key]
    pdfs = list((ROOT / "references/classified").glob(FILE_PREFIX[key] + "*.pdf"))
    mds = list((ROOT / "references/md/classified").glob(FILE_PREFIX[key] + "*.md"))
    teks = f"Ada: references/md/classified/{mds[0].name}" if mds else ("PDF ada, belum dikonversi" if pdfs else "Belum ada")
    pakai = ", ".join(sorted(used.get(key, []))) or "— (diganti Zahedi dkk. (2016) pada K6; masih dikutip di Bab 1–2)"
    rrows.append([key, SHORT[key], authors_apa(r["author"]), r["year"], delatex(r["title"]), venue(r), doi(key),
                  JENIS.get(r["type"], r["type"]), pakai, teks,
                  re.sub(r"\s+", " ", r.get("abstract", "")).replace("particularlychallenging", "particularly challenging") or "—"])
table(ws, ["Kunci Bib", "Rujukan", "Penulis", "Tahun", "Judul", "Terbitan", "DOI", "Jenis", "Dipakai pada Pertanyaan",
           "Teks Lengkap", "Abstrak"], rrows, [15, 24, 40, 7, 45, 38, 34, 16, 18, 60, 80], freeze_col=2)
for i in range(2, len(rrows) + 2):
    if ws.cell(i, 10).value == "Belum ada":
        ws.cell(i, 10).fill = PatternFill("solid", fgColor="FFC7CE")

# --- Kode Wawancara N1 --------------------------------------------------------------------------------------
ws = wb.create_sheet("Kode Wawancara N1")
USE = {}
for k in sorted(Q, key=lambda k: int(k[1:])):
    ref = Q[k]["ref"]
    for a_, b_ in re.findall(r"N1-(\d\d)(?:–N1-(\d\d))?", ref):
        for x in range(int(a_), int(b_ or a_) + 1):
            USE.setdefault(f"N1-{x:02d}", []).append(k)
krows = [[c, N1.get(c, "—"), ", ".join(USE[c]), "Lampiran 1, transkrip wawancara identifikasi masalah dengan N1 (5 September 2025)"]
         for c in sorted(USE)]
table(ws, ["Kode", "Pernyataan Narasumber (verbatim)", "Dipakai pada Pertanyaan", "Sumber"], krows, [9, 90, 12, 45], freeze_col=2)

# --- Temuan -------------------------------------------------------------------------------------------------
ws = wb.create_sheet("Temuan")
T = json.load(open(SP / "temuan.json"))
table(ws, ["Kode", "Prioritas", "Terkait", "Temuan", "Bukti di Sumber", "Perubahan di Naskah", "Status", "Keputusan Peneliti"],
      [[t[c] for c in ("kode", "prioritas", "terkait", "temuan", "bukti", "perubahan", "status")] + [""] for t in T],
      [6, 10, 14, 45, 60, 60, 14, 30], input_cols=(8,), freeze_col=2)
color_rules(ws, "B", len(T) + 1, {"Tinggi": "FFC7CE", "Sedang": "FFEB9C", "Rendah": "DDEBF7"})
color_rules(ws, "G", len(T) + 1, {"Diperbaiki": "C6EFCE", "Terbuka": "FFEB9C", "Ditandai TODO": "FCE4D6", "Tidak perlu diubah": "E7E6E6"})

for s in wb.worksheets:
    s.page_setup.orientation = "landscape"
    s.page_setup.fitToWidth, s.page_setup.fitToHeight = 1, 0
    s.sheet_properties.pageSetUpPr.fitToPage = True

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("saved", OUT, "| matrix rows:", len(rows), "| refs:", len(rrows), "| N1 codes:", len(krows), "| temuan:", len(T))
for r in rows:
    print(f"  {r[1]} {r[4]:15} {r[14]:22} {r[8]}")
