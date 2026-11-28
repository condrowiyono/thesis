"""Gate 1 (telusur): build the traceability workbook for the interview guide (tab:panduanKonfirmasi, K1–K10).

Rows come straight from the Sumber column of tab:panduanKonfirmasi in bab3.tex: question -> reference -> the claim and its
line in the current chapters -> verbatim evidence with printed page from the full text (Markdown in
references/md/classified/ or references/md/candidates/slr-2026/, page checked against the PDF).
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
    s = re.sub(r"\s*\\\\\s*\\hline", "", s).replace(" & ", " | ")
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s).replace("{,}", ",").replace("$-$", "−").replace("$", "")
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


def claim(label, key, frasa=()):
    name, a, b = section_range(label)
    sents, rows = [], []
    for i in range(a, b):
        ln = TEX[name][i]
        if ln.lstrip().startswith("%") or re.match(r"\s*K\d+ & ", ln):  # skip the interview-guide rows themselves
            continue
        if key not in ln and not any(f in ln for f in frasa):
            continue
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", ln.strip())
        j = 0
        while j < len(parts):
            if re.search(r"\{[^}]*\b" + key + r"\b[^}]*\}", parts[j]) or any(f in parts[j] for f in frasa):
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


# --- questions and their references, straight from tab:panduanKonfirmasi -----------------------------------------
_, a, b = section_range("tab:panduanKonfirmasi")
Q = {}
for ln in TEX["bab3"][a:b + 1]:
    m = re.match(r"\s*(K\d+) & (.*?) & (.*?) & (.*?) \\\\(?: \\hline)?\s*$", ln)  # last row has no \hline
    if m:
        Q[m.group(1)] = dict(q=plain(m.group(2)), dim=plain(m.group(3)), ref=plain(m.group(4)),
                             keys=re.findall(r"\\textcite\{([^}]*)\}", m.group(4)))
assert len(Q) == 10, sorted(Q)  # K1–K10; update when the interview guide gains or loses a question

LANGSUNG, SEBAGIAN, TIDAK, BELUM, TANPA = ("Mendukung langsung", "Mendukung sebagian", "Tidak ditemukan",
                                           "Belum dapat diperiksa", "Tanpa rujukan literatur")
FULL = "Teks lengkap (PDF + Markdown di repo)"
TABNO = ref_label("tab:panduanKonfirmasi")

# (K, key) -> where the claim lives, why it matters for the question, evidence, verdict, notes
EV = {
    # Versi 4 (23 November 2026): panduan sepuluh pertanyaan K1–K10. Kutipan disalin verbatim dari
    # notes/rework/matriks-sumber-pertanyaan.md (diperiksa ulang terhadap PDF) atau dari Markdown teks lengkap
    # (references/md/classified/ atau references/md/candidates/slr-2026/); halaman adalah nomor tercetak yang
    # dicocokkan dengan PDF. Penilaian mengikuti matriks: SEBAGIAN bila matriks menilai dukungan rujukan itu untuk
    # topik pertanyaannya sedang atau lemah. 'frasa' (opsional) menambahkan kalimat tanpa sitasi ulang ke kolom klaim.
    ("K1", "tawosi2022"): dict(
        where="sec:psTawosi", kait="Kuat", bahan=FULL,
        frasa=["Hanya pada 7 dari 32 proyek", "pada 21 proyek median berada jauh di atas lintasan"],
        alasan="K1 meminta narasumber menilai ringkasan temuan tentang korelasi estimasi–realisasi dan arah selisihnya; Tawosi dkk. mengukur korelasi per proyek dan membaca konsistensi beserta arahnya, dengan estimasi terlalu rendah pada sebagian besar proyek.",
        lsum="§4.2 RQ2 (hlm. 189); §4.3 RQ3 (hlm. 190)",
        kutip="As we can observe, the correlation denoted by Spearman's ρ for In-Progress time is low in six out of 32 cases, medium in 21 cases and strong for only five cases. [hlm. 189]\n\nSpecifically, only for seven projects out of the 32 under study, the median development time per SP class (depicted by median line inside each boxplot) falls in the vicinity of the ideal projected value … [hlm. 190]\n\nFor four other projects, the projection line falls well above the actual median development time (e.g., the BE project in Figure 2), indicating an over-estimation. While for the remaining 21 projects, the projection line falls well below the actual median development time … This high number shows the tendency for human-experts to generally underestimate the time required to complete a certain task. [hlm. 190]",
        nilai=LANGSUNG,
        catatan="Kalimat tentang 7, 4, dan 21 proyek ada di paragraf kedua Subbab 2.3.2 tanpa sitasi ulang dan disertakan pada kolom klaim. Data Tawosi dkk. adalah story point proyek sumber terbuka; kutipan mendukung cara membaca pola, bukan kesamaan konteks dengan XYZ.",
        lanjut="—"),
    ("K1", "creswell2018"): dict(
        where="sec:desainPenelitian", kait="Kuat", bahan="Belum tersedia (buku)",
        alasan="K1 adalah langkah konfirmasi kualitatif atas temuan kuantitatif, yaitu fase kedua rancangan explanatory sequential.",
        lsum="—", kutip="", nilai=BELUM,
        catatan="Buku teks; isinya standar, tetapi teks lengkap dan nomor halaman belum ada di repo. Tidak dibahas di Bab 2; klaim diambil dari Subbab 3.1 (Tabel 3.1).",
        lanjut="Pinjam buku edisi ke-5 (2018); catat halaman bab rancangan explanatory sequential."),
    ("K1", "runeson2009"): dict(
        where="sec:instrumenPenelitian", kait="Sedang", bahan=FULL,
        alasan="K1 membuka wawancara dengan memaparkan ringkasan temuan dan meminta tanggapan narasumber; Runeson dan Höst menyatakan pemaparan hasil analisis kepada partisipan menambah validitas, dan panduan wawancaranya menjadi dasar bentuk wawancara konfirmasi.",
        lsum="§3.3 (hlm. 143); §4.2 (hlm. 145–146)",
        kutip="Secondly, analyses should be presented to them in order to maintain their trust in the research. Participants must not necessarily agree in the outcome of the analysis, but feeding back the analysis results increases the validity of the study. [hlm. 143]\n\nThat is, the interview questions are based on the formulated research questions (but they are of course not formulated in the same way). [hlm. 145]\n\nThe funnel model begins with open questions and moves towards more specific ones. [hlm. 146]\n\nIt is recommended that the major findings are summarized by the researcher towards the end of the interview, in order to get feedback and avoid misunderstandings. [hlm. 146]",
        nilai=LANGSUNG,
        catatan="Klaim naskah (bentuk wawancara: diturunkan dari pertanyaan penelitian tanpa dirumuskan sama, dari terbuka ke spesifik, temuan dirangkum menjelang akhir) didukung langsung oleh §4.2. Dasar khusus K1, pemaparan hasil analisis kepada partisipan (§3.3, hlm. 143), tidak dinyatakan di naskah: kalimat bahwa wawancara dibuka dengan ringkasan temuan (bab3.tex baris 110) tidak bersitasi. Rujukan metode; tidak dibahas di Bab 2, klaim diambil dari Subbab 3.3.",
        lanjut="Opsional (penulis): sitasi runeson2009 pada kalimat pembuka wawancara dengan ringkasan temuan (bab3.tex baris 110) bila §3.3 dipakai sebagai dasar K1."),
    ("K2", "jorgensen2023"): dict(
        where="sec:kesalahanBias", kait="Kuat", bahan=FULL,
        alasan="K2 menanyakan arti angka estimasi OKR; Jørgensen menyatakan estimasi seharusnya menyebut titik sebaran effort yang diestimasi (modus, median, atau rerata), dan bila jenisnya tidak dinyatakan, evaluator harus menebaknya dari tujuan atau instruksi estimasi.",
        lsum="§1 (hlm. 1); §4 (hlm. 3)",
        kutip="When estimating the effort of software development work, we should specify which point of the effort outcome distribution, e.g. the mean effort, we are trying to estimate. [hlm. 1]\n\nThe points of the effort probability distribution typically used as estimates are the mean, the median and the mode. Estimates from linear regression-based (Optimized Linear Square) estimation models or the PERT (Program Evaluation and Review Technique) method aim at giv­ ing the mean effort [4]. Project estimation quality assurance schemes may prescribe the use of the median (P50) effort [5] and software de­ velopers may frequently be instructed to give the most likely (mode) effort [3]. [hlm. 1]\n\nIn many estimation bias evaluation contexts, the type of estimates to be evaluated may not have been explicitly described but are, instead, simply presented as 'effort estimates'. In those contexts, to enable fair and meaningful bias evaluations, one may have to make qualified guesses about what the estimates are meant to represent. Such qualified guesses may be derived from the optimization function used to derive the estimation model in use, the purpose of the estimate, or the esti­ mation instructions. [hlm. 3]",
        nilai=LANGSUNG,
        catatan="Tanda '­ ' (tanda hubung lunak dari PDF) dipertahankan sebagaimana di Markdown. Pilihan 'target' dan 'anggaran yang sudah diberi cadangan' pada lanjutan K2 adalah tambahan peneliti; Jørgensen (2023) hanya membahas rerata, median, dan modus (padanan anggaran ada pada pembanding Jørgensen dkk., 2023). Klaim tentang tebakan dari tujuan estimasi dinyatakan di Subbab 2.3.5.",
        lanjut="—"),
    ("K2", "jorgensen2022mmre"): dict(
        where="sec:kesalahanBias", kait="Kuat", bahan=FULL,
        alasan="K2 menawarkan pilihan arti angka estimasi; Jørgensen dkk. mencatat bahwa pengembang lazim memberi modus, sedangkan median dipakai untuk rencana atau anggaran, dan ketiga jenis estimasi berbeda jauh sehingga jawabannya mengubah besar selisih.",
        lsum="Abstrak dan §1 (hlm. 1); §3 dan catatan kaki 2 (hlm. 3)",
        kutip="Results: We show that the MMRE is a proper error measure for estimates of the most likely (mode) effort, but not for estimates of the median or mean effort, provided that the effort usage is approximately log-normally distributed … [hlm. 1]\n\nFor example, effort estimates by software developers of smaller tasks may frequently give what they believe is the mode (most likely) effort [3], the median effort may be prescribed as estimates for the planned or budgeted efforts [4] … [hlm. 1]\n\nWhile the estimates of the mode, the median and mean effort in Table 1 tend to be quite different (the mode is for example on average only 66% of the mean effort) … [hlm. 3]\n\nAs an illustration of a situation where the MMRE may differ more, we applied the Cocomo81-dataset and built an OLS-based linear regression model (which aims at estimating the mean effort). [catatan kaki 2, §3]",
        nilai=LANGSUNG,
        catatan="Klaim bahwa rerata dihasilkan model regresi didukung catatan kaki 2 makalah ini dan Jørgensen (2023, hlm. 1). Halaman catatan kaki 2 tidak dapat dipastikan dari teks PDF; tercantum di §3.",
        lanjut="—"),
    ("K2", "jorgensen2023tem"): dict(
        where="sec:pengukuranBias", kait="Sedang", bahan=FULL,
        alasan="Pembanding untuk K2: Jørgensen dkk. menunjukkan estimasi dapat dinyatakan sebagai persentil, P50 untuk rencana proyek dan P85 untuk anggaran portofolio, sehingga pilihan 'anggaran yang sudah diberi cadangan' pada lanjutan K2 punya padanan di literatur.",
        lsum="§I (hlm. 3482); §II.A (hlm. 3482); §III.A (hlm. 3487); §III.B (hlm. 3488)",
        kutip="Specifically, we advocate for the adoption of probabilistic estimation, and we describe how the evaluation measures can be matched to a given type of cost estimate. [hlm. 3482]\n\nWe may, for example, attempt to estimate the P50 (the median of the cost outcome distribution), which can be used as input to a project plan, or we could estimate the P85 (85% chance of no overrun) for the purpose of obtaining a portfolio level budget. [hlm. 3482]\n\n… the actual cost of 69 of these projects, which consisted of 35 road construction projects, eight railway construction projects, fourteen building construction projects, seven information system development projects, and five procurement projects. [hlm. 3487]\n\nIn addition, as pointed out earlier, most earlier studies do not describe what is meant by cost estimates, for example whether the cost estimates represent the most likely cost, the P50 cost, the P85 cost, or a mix of different types of estimates. [hlm. 3488]",
        nilai=LANGSUNG,
        catatan="Pembanding luar, ditolak SLR dengan kode E3; alasan penolakan di naskah (7 dari 69 proyek adalah proyek sistem informasi) sesuai dengan hlm. 3487. Halaman ditentukan dari lapisan teks PDF (halaman pertama artikel = 3481).",
        lanjut="—"),
    ("K3", "britto2015"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K3 menanyakan apakah kerja sama dengan situs lain ikut diperhitungkan saat estimasi disusun; praktisi agile GSD menyatakan overhead komunikasi antarsitus jarang diperhitungkan sehingga estimasi terlalu rendah, dan menyebut model komunikasi serta selisih zona waktu sebagai pendorong biaya.",
        lsum="§IV (hlm. 42); §V.D (hlm. 44)",
        kutip="The participants of the survey also pointed out that the communication overhead, which is bigger in globally distributed projects, is not properly accounted most of the time by practitioners. It affects the accuracy of the effort estimates, leading to underestimated effort. [hlm. 44]\n\nResults show that \"team's skill level\" (71%) was the most selected cost driver, followed by \"communication model\" (65%), \"time zone difference\" (59%) … [hlm. 42]\n\nThe results show that \"underestimated by 25% or more\" was the most common answer (33.33%) … In 54.90% of the cases the effort estimates were underestimated (see Total in Table V). [hlm. 42]\n\nOnly 24 respondents (47%) answered this optional open-ended question. [hlm. 42]",
        nilai=LANGSUNG,
        catatan="Bukti berupa persepsi praktisi dari survei, bukan pengukuran selisih estimasi–realisasi; pertanyaan terbuka tentang sebab estimasi meleset hanya dijawab 24 responden.",
        lanjut="—"),
    ("K3", "usman2016"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K3 menanyakan apakah koordinasi antarsitus masuk ke estimasi; Usman dan Britto menyatakan hambatan budaya, geografis, dan temporal adalah pendorong effort yang harus dimasukkan agar estimasi tidak terlalu rendah, dan responden konteks terdistribusi menyebutnya sebagai alasan estimasi meleset.",
        lsum="Abstrak (hlm. 219); §III.E dan §III.F (hlm. 222); §IV (hlm. 223)",
        kutip="Global barriers due to cultural, geographical and temporal differences are important cost and effort drivers for distributed ASD. These additional cost drivers should be considered when estimating effort of a distributed agile project to avoid gross underestimation. [hlm. 219]\n\nThe results show a similar pattern for the respondents of both contexts, i.e. underestimating the development effort is the dominant trend. [hlm. 222]\n\nThese include differences related to time zone, geographical distance and culture. Understandably 13 respondents from the distributed agile context cited these differences as one of the main reasons for inaccurate estimates. [hlm. 222]\n\nThese global cost drivers should be considered explicitly by project managers while estimating effort in a globally distributed agile project to avoid grossly underestimating the development effort. [hlm. 223]",
        nilai=LANGSUNG,
        catatan="Data gabungan dua survei praktisi. Estimasi terlalu rendah dominan pada konteks terkolokasi maupun terdistribusi (hlm. 222), jadi kecenderungan itu tidak khas tim terdistribusi; yang khas adalah pendorong biaya global. Pernyataan 'overhead komunikasi tidak diperhitungkan' paling langsung didukung Britto dkk. (2015).",
        lanjut="—"),
    ("K7", "cataldo2008"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K7 menanyakan pekerjaan yang membuat realisasi proyek lintas situs melampaui estimasi, termasuk integrasi; kesesuaian sosioteknis menjelaskan bahwa ketergantungan kerja tanpa koordinasi yang sepadan memperpanjang penyelesaian.",
        lsum="§1 (hlm. 2); §6 (hlm. 9)",
        kutip="A growing body of research shows that work dependencies - i.e., engineering decisions constraining other engineering decisions - is a fundamental challenge in software development organizations, particularly in those that are geographically distributed (e.g., [11][16][25][28]). [hlm. 2]\n\nThe statistical analyses showed that when developers' coordination patterns are congruent with their coordination needs, the resolution time of modification requests was, on average, reduced by 32% when considering the collective effect of all four measures of congruence. [hlm. 9]",
        nilai=SEBAGIAN,
        catatan="Matriks sumber menilai dukungan sedang (T4): Cataldo dkk. mengukur waktu penyelesaian permintaan modifikasi, bukan effort, dan tidak membandingkan lintas situs dengan satu situs. Kalimat penutup paragraf naskah ('Ketergantungan teknis yang melintasi situs … memperpanjang pekerjaan') adalah inferensi peneliti.",
        lanjut="Jawaban K7 tentang tambahan effort dicatat sebagai temuan wawancara, bukan konfirmasi literatur (catatan peneliti K7)."),
    ("K7", "nguyenduc2015"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K7 lanjutan 2 menanyakan apakah perbedaan bahasa atau selisih zona waktu menunda atau mengulang pekerjaan; Nguyen-Duc dkk. menemukan dispersi temporal menimbulkan jeda komunikasi tugas dan menyulitkan penjadwalan rapat, dan mendefinisikan dispersi budaya mencakup perbedaan bahasa.",
        lsum="Abstrak (hlm. 277); §4.1 dan §4.2 (hlm. 284); §5 (hlm. 288)",
        kutip="Overall, geographical dispersion tends to have a negative impact on team performance and software quality. Temporal dispersion tends to have a negative impact on software quality, but its impact on team performance is inconsistent and can be explained by type of performance. [hlm. 277]\n\nTemporal dispersion leads to time lag in communicating tasks (S06, S07, S16, S21, S28), difficulty in scheduling meetings (S32, S33) and limited ability to communicate synchronously (S12, S19, S32). [hlm. 284]\n\nCultural dispersion is commonly referred as cultural, linguistic and background differences among team members. [hlm. 284]\n\nThe primary studies also revealed a trend that temporal dispersion has a positive impact on objective team performance while it has a negative impact on perceived team performance. [hlm. 288]",
        nilai=LANGSUNG,
        catatan="Klaim naskah didukung langsung; rumusan 'dipersepsikan lebih pesimistis daripada dampak aktualnya' adalah parafrasa kecenderungan pada studi primer (hlm. 288). Matriks menilai topik hambatan koordinasi sedang (T5): zona waktu didukung langsung, bahasa hanya lewat definisi dispersi budaya, dan tidak ada sumber tentang selisih zona waktu sebesar satu jam (asalnya N1-07).",
        lanjut="—"),
    ("K7", "zahedi2016"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K7 lanjutan 3 menanyakan pengetahuan yang hanya dikuasai satu tim atau satu orang (N1-11); Zahedi dkk. menunjukkan berbagi pengetahuan antarsitus berbiaya tinggi, termasuk effort tambahan untuk mendokumentasikan pengetahuan, dan pengetahuan tasit sulit diartikulasikan.",
        lsum="§1 (hlm. 996); Tabel (hlm. 1004); §6.1.1 (hlm. 1005); §10 (hlm. 1013)",
        kutip="Knowledge sharing in distributed settings is associated with high cost (P2, P8, P9, P12, P48, P42, P61) that might not be known beforehand (P8, P48). The knowledge sharing cost can fall under different categories such as the budget for travelling between sites (P2, P8, P9, P48), cost of virtual communication (P8, P61) and extra effort for codifying knowledge (P12, P2, P42). [hlm. 1005]\n\nCh9: Contextual Difference | • Difficulty to identify knowledge to transfer (P30, P8, P46, P5) • Difficulty to articulate tacit knowledge (P5, P6, P49) • Difficulty to mobilize and apply knowledge in other context (P32) [tabel, hlm. 1004]\n\nTime zone differences also decrease the mechanisms of ad-hoc knowledge sharing by answering on-the-spot questions. [hlm. 996]\n\nOur review also suggests that one of the major challenges of GSD teams is to deal with the context specific tacit knowledge. [hlm. 1013]",
        nilai=LANGSUNG,
        catatan="Kalimat tentang zona waktu berasal dari pendahuluan (hlm. 996), bukan dari sintesis tinjauan. Effort untuk mendokumentasikan pengetahuan adalah satu-satunya kaitan eksplisit dengan effort di antara sumber K7.",
        lanjut="—"),
    ("K7", "herbsleb2001"): dict(
        where="sec:koordinasiLintasSitus", kait="Lemah", bahan=FULL,
        alasan="K7 lanjutan 2 menanyakan perbedaan bahasa; Herbsleb dkk. menyebut hambatan bahasa hanya sebagai latar di pendahuluan, sedangkan klaim naskah di Subbab 2.1.5 menyangkut keterlambatan lintas situs dan jumlah orang.",
        lsum="§1 (hlm. 81); §3.2 (hlm. 85–86)",
        kutip="Increasingly, engineers and managers must add the challenges of coordinating work across sites, spanning national, language, and cultural barriers (see, e.g., [6]). [hlm. 81]\n\nThe average single-site MR took about 5 days to complete, from the time the work actually began until the last change was made (work interval). In contrast, MRS which involved more than one site took 12.7 days, more than 2.5 times as long, to complete. … The differences in interval are statistically significant (p < 0.001) using a t-test. [hlm. 85]\n\nSurprisingly, given all other factors, multi-site MRs do not have significantly longer intervals than single-site MRs. [hlm. 85]",
        nilai=SEBAGIAN,
        catatan="Klaim naskah (5 hari vs 12,7 hari; tidak signifikan setelah ukuran dan jumlah orang dikendalikan) didukung langsung oleh §3.2. Matriks menilai dukungan untuk bahasa lemah (T5): hambatan bahasa hanya pernyataan latar yang mengutip studi lain (hlm. 81) dan tidak dikutip di naskah. Luaran studi adalah lama penyelesaian, bukan effort.",
        lanjut="—"),
    ("K7", "kula2022"): dict(
        where="sec:koordinasiLintasSitus", kait="Sedang", bahan=FULL,
        alasan="Pembanding untuk K7: ketergantungan antartim, yang digali lewat integrasi antarsitus, menurut persepsi dan data repositori Kula dkk. termasuk faktor terpenting ketepatan waktu penyerahan.",
        lsum="§1 (hlm. 3574); §3.2 (hlm. 3578); §4.1 (hlm. 3581)",
        kutip="Our survey results show that requirements refinement, task dependencies, organizational alignment, organizational politics and the geographic distribution of teams are the factors that are perceived to have the greatest impact on timely delivery. … Our data analysis reveals that the project size, number of task dependencies, historical delivery performance, team familiarity and developer experience are the most important proxy measures that explain the schedule deviations in deliveries. [hlm. 3574]\n\nAfter linking and cleaning the data, the final dataset decreased to 2,208 epics from 185 teams for which all data are present. [hlm. 3578]\n\nBased on the weighted average of impact scores, requirements refinement (order #1), task dependencies (order #2), organizational alignment (order #3), organizational politics (order #4) and geographic distribution (order #5) are the top 5 rated factors. [hlm. 3581]",
        nilai=SEBAGIAN,
        catatan="Pembanding luar (dibahas di Subbab 2.1.5, tidak di Tabel 3C2S atau Subbab 2.4). Klaim naskah (urutan faktor, data 185 tim) terverifikasi, tetapi matriks menilai dukungan untuk K7 sedang (T4): luaran studi adalah deviasi jadwal epik dan persepsi, bukan effort.",
        lanjut="—"),
    ("K7", "herbslebmoitra2001"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="Pembanding untuk K7: Herbsleb dan Moitra menyatakan pengembang di situs berbeda hampir tidak bercakap informal, sehingga masalah dapat luput dan kejutan dari situs jauh dapat berujung pada pengerjaan ulang, yaitu salah satu sumber pekerjaan tambahan yang digali K7.",
        lsum="hlm. 17; Inadequate communication (hlm. 18)",
        kutip="developers not located together have very little informal, spontaneous conversation across sites. … One result is that the issues, big and small, that crop up on a nearly daily basis in any software project can go unrecognized or lie dormant and unresolved for extended periods. The absence of ongoing conversation can also lead to surprises from distant sites, potentially resulting in misalignment and rework. [hlm. 18]\n\nHowever, we have strong evidence, 2 based both on statistical modeling of development interval and on survey results, that multisite development tasks take much longer than comparable colocated tasks and that communication and coordination play major roles in this delay. [hlm. 17]",
        nilai=SEBAGIAN,
        catatan="Pembanding luar (dibahas di Subbab 2.1.4–2.1.5, tidak di Tabel 3C2S atau Subbab 2.4); tulisan pengantar edisi khusus IEEE Software, bukan studi empiris. Sumber menulis kejutan dari situs jauh 'potentially resulting in misalignment and rework' dan menyebut masalah 'big and small', sedangkan naskah menulis masalah kecil yang 'berujung pada pengerjaan ulang'; rumusan naskah lebih tegas daripada sumber. Bukti hlm. 17 menyangkut lama pengerjaan, bukan effort.",
        lanjut="Opsional (penulis): ubah 'berujung pada pengerjaan ulang' menjadi 'dapat berujung pada pengerjaan ulang' di Subbab 2.1.5 (bab2.tex baris 76)."),
    ("K8", "herbsleb2001"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K8 menanyakan apa yang dilakukan tim saat proyek tertinggal, termasuk menambah orang dari situs lain; Herbsleb dkk. menemukan keterlambatan lintas situs terutama berjalan melalui jumlah orang yang terlibat.",
        lsum="§3.2 (hlm. 85–86)",
        kutip="The coefficients indicate that number of people, size, and diffusion significantly increase interval. … Surprisingly, given all other factors, multi-site MRs do not have significantly longer intervals than single-site MRs. [hlm. 85]\n\nMultisite changes are strongly related to the number of people who work on an MR, a variable that, in turn, is strongly related to interval. It appears that splitting work across sites slows the work down primarily because it requires the involvement of more people than comparable work accomplished all at one site. [hlm. 86]",
        nilai=LANGSUNG,
        catatan="Bagian 'jumlah orang' didukung kuat (matriks T6). Bagian 'kapan orang dari situs lain bergabung' tidak didukung sumber mana pun; asalnya ringkasan temuan dan pernyataan Subbab 2.4 bahwa kerangka merumuskan keterkaitan, bukan sebab-akibat. Arah sebab (penambahan orang sebagai akibat keterlambatan) tidak diuji Herbsleb dkk.; luarannya lama penyelesaian, bukan effort.",
        lanjut="—"),
    ("K5", "pasuksmit2022"): dict(
        where="sec:psPasuksmit", kait="Kuat", bahan=FULL,
        alasan="K5 menanyakan apa yang terjadi pada estimasi setelah dikunci dan kapan estimasi diubah, termasuk karena PRD berubah; Pasuksmit dkk. mengukur perubahan story point setelah perencanaan dan kaitannya dengan perubahan lingkup.",
        lsum="§1 (hlm. 3 dan 4 dari 55); §4.1 (hlm. 26 dari 55); §4.3.2 (hlm. 31 dari 55)",
        kutip="Findings: On average, 10% of the work items in the studied projects have SP changes after they were assigned to a sprint. 88% of them have SP changed only once. An average of 57% of them have their SP increased by at least 58% relative to the SP values when they were assigned to the sprint. [hlm. 26]\n\nKey findings: The unchanged SP share a stronger relationship with the development time than the changed SP (either the original SP values or their last values). This result indicates that the stable (unchanged) SP can better reflect the effort of a work item than the unstable (changed) SP. [hlm. 3]\n\nThe odds that a work item with changed SP will have information changes is 2.25-4.35 times higher than that of a work item with unchanged SP. [hlm. 4]\n\nFigure 10 shows that 14%(TI)- 64%(DM) of the work items with changed SP have information changes for Changing scope, while only 3%(TI)-21%(MU) of the work items with unchanged SP have information changes for Changing scope. [hlm. 31]",
        nilai=LANGSUNG,
        catatan="Artikel bernomor 156 (Empir Software Eng 27); halaman 'x dari 55'. Satuan kasus adalah story point per sprint, bukan estimasi triwulanan. Perubahan PRD yang tidak sampai ke semua situs (lanjutan 2) tidak dibahas sumber; asalnya N1-10.",
        lanjut="—"),
    ("K5", "ahmed2026"): dict(
        where="sec:psAhmed", kait="Sedang", bahan=FULL,
        frasa=["Korelasi lebih tinggi untuk isu yang diestimasi ulang"],
        alasan="K5 menanyakan revisi estimasi setelah dikunci; Ahmed menemukan isu yang story point-nya diestimasi ulang di tengah sprint lebih berkorelasi dengan effort, sehingga praktik revisi memengaruhi cara membaca korelasi.",
        lsum="§5 RQ1 (hlm. 17–18)",
        kutip="Out of 14 projects, 11 (78.6% ) showed higher Spearman's ρ values for the user stories whose SPs changed during the sprint than for those whose story points did not change. [hlm. 17]\n\nResults showed that the improvements were statistically significant across both Spearman's ρ (Z = -2.542, p = 0.011) and Kendall's τ (Z = -2.166, p = 0.030). This suggests that mid-sprint SP updates by the agile team tend to better reflect actual development effort. [hlm. 18]",
        nilai=LANGSUNG,
        catatan="Revisi pada studi ini terjadi di tengah sprint (story point), bukan setelah rencana OKR dikunci; kaitan dengan K5 karena itu sedang.",
        lanjut="—"),
    ("K6", "jorgensen2025"): dict(
        where="sec:pengukuranBias", kait="Kuat", bahan=FULL,
        alasan="K6 menanyakan apakah estimasi dipakai sebagai jatah effort dan pekerjaan disesuaikan dengannya; Jørgensen memasukkan pekerjaan yang diatur agar realisasi mendekati estimasi ke dalam dinamika estimasi dan mengingatkan bahwa akurasi tinggi dapat berasal dari pengendalian biaya.",
        lsum="§II.C (hlm. 1); §III.B (hlm. 3); §IV (hlm. 5)",
        kutip="This element covers a set of events and behaviors that make the estimated and actual costs hard to compare, such as that the actual cost represents more or fewer deliverables than those estimated and that the software development work is conducted so that the actual cost gets close to the estimated cost. [hlm. 1]\n\nThe awareness of this element may nevertheless be essential as it reminds us that high (low) cost estimation accuracy may often be a consequence of good (bad) cost control rather than good (bad) estimation skills. [hlm. 3]\n\nThere is, to my knowledge, only anecdotal documentation of this, see for example [15]. [hlm. 3]\n\nA low observed estimation error may, for example, hide low estimation ability and a strategy of excessive cost overestimation combined with \"gold plating\" lowering productivity, or other means to make the actual cost fit the estimated cost. [hlm. 5]",
        nilai=SEBAGIAN,
        catatan="Matriks sumber menilai dukungan sedang (T8): penulisnya sendiri menyatakan perilaku ini baru terdokumentasi secara anekdotal (hlm. 3), dan rujukan [15] adalah Jørgensen dan Grov (2021). Klaim naskah tentang tujuh unsur dan dinamika estimasi terverifikasi. Markdown hasil OCR penuh; halaman ditentukan dari citra PDF.",
        lanjut="—"),
    ("K6", "jorgensen2021"): dict(
        where="sec:pengukuranBias", kait="Kuat", bahan=FULL,
        alasan="K6 menanyakan apakah estimasi dianggap jatah effort yang boleh dipakai; Jørgensen dan Grov mencatat pengembang berbayar per jam menafsirkan estimasinya sebagai jam kerja yang boleh dipakai, bukan tebakan terbaik.",
        lsum="§3.3 dan catatan kaki 4 (hlm. 3)",
        kutip="This may have been a consequence of that many of the developers who were hourly paid seemed to have interpreted their effort estimates (which formed part of their project proposal) as the work-hours they were allowed to use, not just as a best guess on how much effort they would need. [hlm. 3]\n\nEstimation bias is measured as (actual effort - estimated effort)/actual effort, while estimation accuracy is the absolute value of the bias. [catatan kaki 4, hlm. 3]",
        nilai=SEBAGIAN,
        catatan="Klaim yang mengutip studi ini di Subbab 2.3.5 menyangkut ukuran biasnya (pembagi realisasi), bukan perilaku anggaran; penilaian 'disarankan untuk dihindari' berasal dari Jørgensen (2023, hlm. 3). Tafsiran estimasi sebagai jam yang boleh dipakai, yang menjadi dasar K6, hanya tercantum sebagai peran 'mekanisme estimasi sebagai anggaran' di Tabel 2.7 (Subbab 2.3.1). Matriks menilai dukungan sedang (T8): buktinya dari pengembang lepas berkontrak per jam, bukan tim internal.",
        lanjut="Penulis: tambahkan Subbab 2.3.1 (Tabel 2.7) pada kolom Sumber K6 untuk jorgensen2021, atau tambahkan satu kalimat tentang tafsiran estimasi sebagai jam yang boleh dipakai di Subbab 2.3.5."),
    ("K4", "tawosi2022"): dict(
        where="sec:psTawosi", kait="Kuat", bahan=FULL,
        frasa=["Pekerjaan besar juga diestimasi pada skala yang berbeda"],
        alasan="K4 menanyakan apakah proyek besar diestimasi dengan cara berbeda; Tawosi dkk. menemukan pekerjaan berpoin besar diestimasi pada skala yang tidak konsisten dengan pekerjaan kecil dan menyarankan pekerjaan besar dipecah sebelum diestimasi.",
        lsum="§4.3 RQ3 (hlm. 190)",
        kutip="We can observe that the angle between the two lines is wider than 12.5 ◦ for more than half the projects (53% of the cases). … Thus, the scale in which the issues in the higher SP classes are estimated is not consistent with the issues estimated to be in the smaller SP classes. Therefore, based on these observations, we recommend that development teams consider breaking down bigger issues into smaller ones before they attempt to estimate the story point. [hlm. 190]",
        nilai=LANGSUNG,
        catatan="Kalimat naskah tentang skala pekerjaan besar ada di paragraf kedua Subbab 2.3.2 tanpa sitasi ulang dan disertakan pada kolom klaim; ambang 'di atas lima poin' sesuai dengan sumber. Data story point sumber terbuka.",
        lanjut="—"),
    ("K4", "usman2018"): dict(
        where="sec:koordinasiLintasSitus", kait="Kuat", bahan=FULL,
        alasan="K4 lanjutan 3 menanyakan apakah proyek lintas situs umumnya lebih besar; Usman dkk. menemukan kasus lintas situs hampir semuanya besar sehingga pengaruh ukuran dan lintas situs tidak dapat dipisahkan.",
        lsum="Abstrak (hlm. 21); §4.3 (hlm. 28); §4.4.4 (hlm. 32)",
        kutip="… 2) underestimation is the dominant trend; 3) less mature teams incur larger effort overruns; 4) requirements with larger size/scope incur larger effort overruns; 5) requirements developed in multi-site settings incur larger effort overruns as compared to requirements developed in a co-located setting … [hlm. 21]\n\nHowever, we decided not to include this factor in our regression analysis for two reasons: 1) Very few PCs were in this category, and 2) the multi-site PCs were particularly large. It would therefore not be possible to differentiate the impact of PC size and multi-site setting. [hlm. 28]\n\nThe six multi-site development PCs have mainly large sizes (very large: three, large: two, medium: one) … To make a fair comparison, we excluded all small PCs, leaving behind 44 PCs of medium, large and very large size for the co-located case. Table 12 summarizes effort estimation accuracies for co-located and multi-site PCs and shows that both mean and median BREbias are higher for multi-site PCs. [hlm. 32]\n\nHowever, a Mann-Whitney test did not find the differences in the distribution of the BREbias for both QEs and AEs (44 co-located PCs and six multi-site PCs) to be statistically significant across two types of PCs, i.e., co-located and multi-site. This may be due to the very small number of the PCs in the multi-site category. [hlm. 32]",
        nilai=LANGSUNG,
        catatan="Kalimat hlm. 28 terpotong pergantian halaman di Markdown ('in this' / 'category'); digabung di sini.",
        lanjut="—"),
    ("K4", "ahmed2026"): dict(
        where="sec:psAhmed", kait="Sedang", bahan=FULL,
        frasa=["Korelasi lebih tinggi untuk isu yang diestimasi ulang"],
        alasan="K4 lanjutan 2 menanyakan apakah estimasi perbaikan bug lebih sering meleset; Ahmed menemukan korelasi estimasi–realisasi lebih tinggi pada isu bukan bug dan menjelaskan bahwa bug lebih sulit diestimasi.",
        lsum="§5 RQ2 (hlm. 19–20)",
        kutip="Specifically, 18 out of 20 projects (90%) exhibited higher Spearman's ρ values for non-bug issues compared to bugs, and 19 out of 20 projects (95%) showed the same pattern for Kendall's τ. [hlm. 19]\n\nFeatures usually follow predictable workflows, whereas bugs generally involve higher uncertainty, exploratory debugging, and hidden dependencies. As a result, effort estimation for bugs is more difficult. Agile teams should apply different estimation strategies for bugs compared to other types of work. [hlm. 20]",
        nilai=LANGSUNG,
        catatan="Dukungan kuat untuk bug dibandingkan bukan bug (matriks T10). Ahmed memasukkan semua isu selain bug ke kelompok bukan bug; pemeliharaan tidak dipisahkan dari fitur baru, dan datanya story point sumber terbuka.",
        lanjut="—"),
    ("K9", "tawosi2022"): dict(
        where="sec:pencatatanRealisasi", kait="Kuat", bahan=FULL,
        alasan="K9 menanyakan seberapa dekat effort terjadwal di PMP dengan effort yang benar-benar terpakai; Tawosi dkk. menunjukkan waktu tercatat jarang diisi di Jira sehingga realisasi harus didekati dengan proksi dari riwayat status.",
        lsum="§2.2 (hlm. 184); §3.3 (hlm. 187); §4.1 (hlm. 188)",
        kutip="Although Jira Software has provided teams with specific fields to record the actual effort (i.e., time) spent on an issue, usually the developers do not use this feature to log their work. Thus, identifying the actual time spent to develop an issue might be challenging. [hlm. 184]\n\nThis resulted in a sample of 9,806 issues from 15 projects. [hlm. 187]\n\nThe proxies obtained from the TAWOS dataset are the aggregation of the duration between points in the timeline for an issue's status change, so they take into account the idle time that a developer might pause working but not change the status. … However, this difference in magnitude does not affect the correlation results. [hlm. 188]\n\nAs revealed by the results, the difference in the distributions of Timespent and In-Progress is significant in eight out of 15 projects … However, the difference between Timespent and the Effort time proxy is significant in 14 out of 15 cases … Moreover, the difference is significant for all the cases when comparing Timespent with the Resolution time. [hlm. 188]",
        nilai=LANGSUNG,
        catatan="Kalimat 'In-Progress Time has the smallest error for all projects' terpotong oleh pergantian halaman di Markdown; isinya terverifikasi. Realisasi XYZ adalah effort terjadwal, bukan proksi riwayat status; kaitannya pada masalah yang sama, yaitu realisasi yang tidak tercatat langsung.",
        lanjut="—"),
    ("K9", "jorgensen2025"): dict(
        where="sec:pencatatanRealisasi", kait="Kuat", bahan=FULL,
        alasan="K9 menanyakan pekerjaan yang tidak tercermin pada effort terjadwal dan proyek yang tidak selesai; Jørgensen menempatkan galat pengukuran realisasi dan bias seleksi sebagai unsur kesalahan teramati.",
        lsum="§II.E dan §II.F (hlm. 2); §III.D dan §III.E (hlm. 4)",
        kutip="Sometimes, the actual work effort of a software development project is not known accurately, and it is unclear to what extent the work effort belongs to the current project or other projects, and/or the project \"adapts\" the registration of project cost to gain a better fit between the estimated and actual cost. To our knowledge, this element has not reached any attention in the cost estimation literature, and the actual cost is always treated as an accurate, single-point value. [hlm. 2]\n\nThere are potentially many reasons for not being able or willing to measure the actual cost accurately. This includes shortcomings with the time logging process, challenges regarding where to allocate cost shared between projects, and deliberate incorrect logging of cost to avoid budget overruns … [hlm. 4]\n\nIn particular, I believe there has sometimes been a problem that not all the relevant costs have been registered and that the true cost overrun is substantially higher than the registered one. [hlm. 4]\n\nA third example is the cost estimates of stopped projects. Common for all three examples is that the actual costs of the non-started projects are not known, and the estimated cost of them will consequently not be evaluated. This may result in a biased picture of the estimation ability of those giving the cost estimates unless adjusting for the effect of selection bias. [hlm. 4]",
        nilai=LANGSUNG,
        catatan="Klaim naskah tentang galat pengukuran realisasi (Subbab 2.1.2) didukung langsung. Bagian bias seleksi (lanjutan 3) didukung sedang (matriks T12): sumber hanya menyebut proyek yang dihentikan, dan bias seleksi di naskah hanya disebut sebagai salah satu unsur di Subbab 2.3.5. Proyek yang terbawa ke triwulan berikutnya tidak dibahas sumber mana pun; asalnya kriteria I4 dan N1-18. Halaman ditentukan dari citra PDF.",
        lanjut="—"),
    ("K10", "jorgensen2004"): dict(
        where="sec:effortEstimation", kait="Kuat", bahan=FULL,
        alasan="K10 menanyakan apakah penyusun estimasi pernah menerima perbandingan estimasi dengan realisasi dan dalam bentuk apa; Jørgensen menyatakan keterampilan estimasi sulit membaik tanpa umpan balik dan menganjurkan umpan balik berorientasi relasi tugas lewat laporan pengalaman atau tinjauan pascaproyek.",
        lsum="Abstrak (hlm. 37); §6 (hlm. 53); §6.1 (hlm. 54)",
        kutip="The review results suggest that expert estimation is the most frequently applied estimation strategy for software projects, that there is no substantial evidence in favour of use of estimation models, and that there are situations where we can expect expert estimates to be more accurate than formal estimation models. [hlm. 37]\n\nIt is hard to improve estimation skills without feedback and training. Lack of estimation feedback and training may, however, be a common situation in software organizations (Hughes, 1996; Jørgensen and Sjøberg, 2002b). The observed lack of feedback of software organizations means that it is no large surprise that increased experience did not lead to improved estimation accuracy in the studies … [hlm. 53]\n\nThis is no large surprise, since there is little estimation accuracy improvement possible from the feedback that, for example, the effort estimate was 30% too low. … In spite of the poor improvement in estimation accuracy, outcome feedback is useful, since it improves the assessment of the uncertainty of an estimate (Stone and Opel, 2000; Jørgensen and Teigen, 2002). Feedback on estimation accuracy should, for that reason, be included in the estimation feedback. [hlm. 54]\n\nTo improve the estimation accuracy, several studies from various domains suggest that ''task relation oriented feedback'', i.e., feedback on how different events and variables were related to the actual use of effort, are required … A possible method to provide this type of feedback is the use ''experience reports'' or ''post mortem'' review processes. [hlm. 54]",
        nilai=LANGSUNG,
        catatan="Seluruh rincian klaim Subbab 2.1.1 (umpan balik hasil 30%, umpan balik berorientasi relasi tugas) terverifikasi. Perencanaan kapasitas triwulanan tidak dibahas sumber inti mana pun (matriks T14); asalnya N1-15, N1-19, dan N1-20–N1-22.",
        lanjut="—"),
    ("K10", "jorgensen2023"): dict(
        where="sec:pengukuranBias", kait="Sedang", bahan=FULL,
        alasan="K10 lanjutan 2 menanyakan bentuk penyajian perbandingan estimasi dengan realisasi; ukuran bias yang dicocokkan dengan jenis estimasi menentukan angka yang dapat disajikan sebagai umpan balik.",
        lsum="§1 (hlm. 1); §4 (hlm. 3)",
        kutip="As a consequence, it is difficult to know what, for example, a 30% effort overrun really means. [hlm. 1]\n\nWhen evaluating bias of effort estimates, one should first identify the type of estimates to be evaluated. Then, a measure of bias among the bias measures that give zero bias for perfect estimates of the selected type of estimate should be selected. [hlm. 3]\n\nIn order to evaluate the bias of estimates of the mean effort, use the measures Mean RelEstBiasest or Mean EstBias.\nIn order to evaluate the bias of estimates of the median effort, use the measures Median RelEstBiasact, Median RelEstBiasest, or Median EstBias. [hlm. 3]",
        nilai=LANGSUNG,
        catatan="Makalah ini membahas ukuran bias, bukan praktik umpan balik atau perencanaan kapasitas; kaitannya dengan K10 melalui pemilihan ukuran yang disajikan.",
        lanjut="—"),
    ("K10", "runeson2009"): dict(
        where="sec:instrumenPenelitian", kait="Sedang", bahan=FULL,
        alasan="Penutup K10 (lanjutan 3) merangkum jawaban narasumber lalu meminta koreksi; Runeson dan Höst menganjurkan temuan utama dirangkum menjelang akhir wawancara untuk mendapat umpan balik.",
        lsum="§4.2 (hlm. 145–146)",
        kutip="That is, the interview questions are based on the formulated research questions (but they are of course not formulated in the same way). [hlm. 145]\n\nThe funnel model begins with open questions and moves towards more specific ones. [hlm. 146]\n\nIt is recommended that the major findings are summarized by the researcher towards the end of the interview, in order to get feedback and avoid misunderstandings. [hlm. 146]",
        nilai=LANGSUNG,
        catatan="Mendukung bentuk penutup K10, bukan isi perencanaan kapasitas. Rujukan metode; tidak dibahas di Bab 2, klaim diambil dari Subbab 3.3.",
        lanjut="—"),
    ("K10", "jorgensen2023tem"): dict(
        where="sec:pengukuranBias", kait="Lemah", bahan=FULL,
        alasan="Pembanding untuk K10: tidak ada sumber inti tentang perencanaan kapasitas; yang paling dekat adalah anjuran Jørgensen dkk. agar estimasi dinyatakan sebagai persentil, P50 untuk rencana proyek dan P85 untuk anggaran portofolio.",
        lsum="§I (hlm. 3482); §II.A (hlm. 3482); §III.A (hlm. 3487)",
        kutip="Specifically, we advocate for the adoption of probabilistic estimation, and we describe how the evaluation measures can be matched to a given type of cost estimate. [hlm. 3482]\n\nWe may, for example, attempt to estimate the P50 (the median of the cost outcome distribution), which can be used as input to a project plan, or we could estimate the P85 (85% chance of no overrun) for the purpose of obtaining a portfolio level budget. [hlm. 3482]\n\nThe P50 estimates of cost are used as input to the plans and budgets at the project level, while the P85 estimates produced are used as input to budgets at the portfolio level. [hlm. 3487]",
        nilai=SEBAGIAN,
        catatan="Klaim naskah di Subbab 2.3.5 (P50 untuk rencana, P85 untuk anggaran) didukung langsung, tetapi matriks menilai dukungan untuk perencanaan kapasitas sedang (T14): makalah ini pembanding luar yang ditolak SLR (E3), datanya proyek pemerintah Norwegia, dan tidak membahas perencanaan kapasitas tim.",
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
    (f"Uji Telusur Literatur: Pertanyaan Wawancara Konfirmasi (Tabel {TABNO}, K1–K10)", Font(bold=True, size=14)),
    ("Versi 4, 23 November 2026, panduan sepuluh pertanyaan. Setiap rujukan diperiksa pada teks lengkap (Markdown di references/md/classified/ atau references/md/candidates/slr-2026/; halaman dicocokkan dengan PDF), kecuali Creswell dan Creswell (2018).", None),
    ("", None),
    ("Tujuan", B),
    (f"Menguji apakah setiap rujukan pada kolom Sumber Tabel {TABNO} benar-benar mendukung klaim yang dikutip di naskah dan relevan dengan pertanyaan wawancara yang dilandasinya. Arah penelusuran: pertanyaan wawancara → rujukan → klaim di naskah → bukti di sumber (kutipan verbatim dan halaman).", None),
    ("", None),
    ("Cara memakai", B),
    (f"1. Sheet 'Matriks Telusur': satu baris = satu pasangan pertanyaan–rujukan, diturunkan langsung dari kolom Sumber Tabel {TABNO}. Kolom klaim dan nomor baris diambil dari naskah terkini.", None),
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
headers = ["No", "Kode", "Pertanyaan Wawancara", "Fokus", "Kunci Bib", "Rujukan", "DOI",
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
            kl, lok = claim(e["where"], key, e.get("frasa", ()))
        rows.append([len(rows) + 1, k, Q[k]["q"], Q[k]["dim"], key, SHORT.get(key) or bib_short(key), doi(key), kl or "(klaim tidak ditemukan di bagian ini)",
                     lok, e["alasan"], e["kait"], e["bahan"], e["lsum"], e["kutip"], e["nilai"], e["catatan"], e["lanjut"],
                     "", "Belum diuji", "", ""])
    if not Q[k]["keys"]:
        rows.append([len(rows) + 1, k, Q[k]["q"], Q[k]["dim"], "—", "Tidak ada rujukan literatur", "—", "—",
                     Q[k]["ref"], "", "—", "—", "—", "", TANPA, "", "", "", "Belum diuji", "", ""])
assert not missing, missing
stale = sorted(set(EV) - {(k, key) for k in Q for key in Q[k]["keys"]})
if stale:  # evidence kept for history; not written to the workbook
    print(f"warning: EV rows for pairs no longer in the interview guide (skipped): {stale}", file=sys.stderr)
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
hdr = ["Kode", "Pertanyaan Wawancara", "Fokus", f"Isi Kolom Sumber (Tabel {TABNO})", "Jumlah Rujukan Literatur",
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
keys = sorted(used, key=lambda x: (min(used[x], key=lambda c: int(c[1:])), x))
rrows = []
for key in keys:
    r = ABS[key]
    if r.get("md"):
        mds = [ROOT / "references/md" / r["md"]]
    else:
        mds = list((ROOT / "references/md/classified").glob(FILE_PREFIX[key] + "*.md")) if key in FILE_PREFIX else []
    pdfs = [ROOT / "references" / m.relative_to(ROOT / "references/md").with_suffix(".pdf") for m in mds]
    teks = (f"Ada: {mds[0].relative_to(ROOT)}" if mds and mds[0].exists() else
            ("PDF ada, belum dikonversi" if any(x.exists() for x in pdfs) else "Belum ada"))
    pakai = ", ".join(sorted(used.get(key, []), key=lambda c: int(c[1:])))
    rrows.append([key, SHORT.get(key) or bib_short(key), authors_apa(r["author"]), r["year"], delatex(r["title"]), venue(r), doi(key),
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
assert set(USE) <= set(N1), sorted(set(USE) - set(N1))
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
