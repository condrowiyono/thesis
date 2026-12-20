#!/usr/bin/env python3
"""Gate 3 keselarasan (alignment): do Bab 1, Bab 2 and Bab 3 form one chain?

    M (masalah, Bab 1) -> PP / Tujuan (Bab 1)
    M -resolved_by-> T (teori/konsep) / C (mekanisme kandidat)   [Bab 2]
    T/C -uses-> P1, P2 (kerangka, Bab 2) -tests-> E (elemen metode, Bab 3)
    T/C -uses-> E / K (elemen metode, probe wawancara K1-K10, Bab 3) -pp-> PP ; E/K -addresses-> M

The map of items and links is karya-akhir/gates/alignment.yaml (schema in its header). Every item names the LaTeX
label where it lives (`where`, optionally narrowed by `para`) and a regex that must match there (`anchor`), so an
item the text no longer contains is reported. Every declared link is checked for visible evidence in the text:
a link E -uses-> T counts only when E's text cites one of T's keys, uses one of T's terms or \\ref's T's label.
A Bab 2 theory that no Bab 3 text uses is an orphan (error), whatever the YAML says.

Word-level checks (canonical terms, codes cited exist, Bab 2 literature-only, figure citations) belong to Gate 2
(check_consistency.py) and are not repeated here.

Usage (repo root):
  .venv/bin/python karya-akhir/gates/check_alignment.py [--map PATH] [--out PATH] [--scenario kuantitatif] [--no-fail]
Writes notes/gates/keselarasan-<date>.md. Exits 1 while an error remains (unless --no-fail).
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KA = ROOT / "karya-akhir"
CHAPTER_OF = {"masalah": "bab1", "pp": "bab1", "teori": "bab2", "mekanisme": "bab2", "proposisi": "bab2",
              "metode": "bab3", "probe": "bab3"}
SECTIONING = re.compile(r"^\s*\\(chapter|section|subsection|subsubsection)\*?\{")
LEVEL = {"chapter": 0, "section": 1, "subsection": 2, "subsubsection": 3}
FIND: list[tuple[str, str, str, str]] = []  # severity, rule, item, message


def add(sev, rule, item, msg):
    FIND.append((sev, rule, item, msg))


def aslist(v):
    return [] if v is None else [v] if isinstance(v, str) else list(v)


# --- text helpers ----------------------------------------------------------------------------------------
def load_chapters(files: dict) -> dict[str, list[str]]:
    out = {}
    for key, rel in files.items():
        p = ROOT / rel
        out[key] = [re.sub(r"(?<!\\)%.*$", "", l) for l in p.read_text().splitlines()] if p.exists() else []
    return out


def plain(s: str) -> str:
    for _ in range(3):
        s = re.sub(r"\\(?:f|bo|textit|textbf|emph)\{([^{}]*)\}", r"\1", s)
    s = s.replace("~", " ").replace("--", "–")
    return re.sub(r"\s+", " ", s).strip()


def cites(text: str) -> set[str]:
    return {k.strip() for g in re.findall(r"\\(?:text|paren)cites?\{([^}]*)\}", text) for k in g.split(",") if k.strip()}


def refs(text: str) -> set[str]:
    return {k.strip() for g in re.findall(r"\\ref\{([^}]*)\}", text) for k in g.split(",")}


def label_line(lines, label):
    pat = re.compile(r"\\(?:UIlongtable)?label\{" + re.escape(label) + r"\}")
    return next((i for i, l in enumerate(lines) if pat.search(l)), None)


def scope_range(lines: list[str], label: str) -> tuple[int, int] | None:
    """Line range governed by \\label{label}: a sectioning unit up to the next unit of the same or higher level,
    or the float / longtable that holds the label."""
    idx = label_line(lines, label)
    if idx is None:
        return None
    if label.startswith(("sec:", "bab:", "appendix:")):
        start = next((i for i in range(idx, -1, -1) if SECTIONING.match(lines[i])), idx)
        lvl = LEVEL[SECTIONING.match(lines[start]).group(1)]
        end = next((j for j in range(start + 1, len(lines))
                    if SECTIONING.match(lines[j]) and LEVEL[SECTIONING.match(lines[j]).group(1)] <= lvl), len(lines))
        return start, end
    start = next((i for i in range(idx, -1, -1)
                  if re.search(r"\\begin\{(table|figure|equation)|\\UIlongtablecaption", lines[i])), idx)
    end = next((j for j in range(idx, len(lines)) if re.search(r"\\end\{(table|figure|equation|UIlongtable)\}", lines[j])), idx)
    return start, end + 1


def units(lines: list[str]) -> list[str]:
    """Paragraphs (blank-line blocks); inside a block with table rows, every row line is its own unit."""
    out, block = [], []
    for l in lines + [""]:
        if l.strip():
            block.append(l)
            continue
        if block:
            if any("&" in x for x in block):
                out += [x for x in block]
            else:
                out.append("\n".join(block))
            block = []
    return out


def sec_labels(lines):
    """[(label, start, end)] for every sectioning label of a chapter."""
    out = []
    for i, l in enumerate(lines):
        if SECTIONING.match(l):
            for x in lines[i:i + 3]:
                m = re.search(r"\\label\{((?:sec|bab):[^}]+)\}", x)
                if m:
                    out.append((m.group(1), *scope_range(lines, m.group(1))))
                    break
    return out


# --- main ------------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", default=str(HERE / "alignment.yaml"))
    ap.add_argument("--out", default=None, help="report path (default notes/gates/keselarasan-<date>.md)")
    ap.add_argument("--scenario", choices=["campuran", "kuantitatif"], default="campuran",
                    help="kuantitatif: drop method elements marked mixed_only (and all probes) and report what becomes orphaned")
    ap.add_argument("--no-fail", action="store_true")
    args = ap.parse_args()

    mp = yaml.safe_load(Path(args.map).read_text())
    files = mp.get("files", {f"bab{i}": f"karya-akhir/src/01-body/bab{i}.tex" for i in range(1, 6)})
    doc = load_chapters(files)
    bib = set(re.findall(r"^@\w+\{([^,]+),", (KA / "config/references.bib").read_text(), re.M))
    items: dict[str, dict] = {}
    for kind in CHAPTER_OF:
        for iid, it in (mp.get(kind) or {}).items():
            it = dict(it or {})
            it["kind"] = kind
            items[iid] = it
    if args.scenario == "kuantitatif":
        dropped = [i for i, it in items.items() if it.get("mixed_only") or it["kind"] == "probe"]
        for i in dropped:
            items.pop(i)
        add("info", "skenario", "-", f"skenario kuantitatif: {', '.join(dropped) or 'tidak ada'} dikeluarkan")

    of = lambda *kinds: [i for i, it in items.items() if it["kind"] in kinds]
    links = lambda iid, field: aslist(items[iid].get(field))
    bab_text = {k: "\n".join(v) for k, v in doc.items()}
    bab_cites = {k: cites(v) for k, v in bab_text.items()}

    # 1. every item exists where the map says, in the right chapter, and its anchor matches there ------------
    raw_of: dict[str, str] = {}
    for iid, it in items.items():
        chap = CHAPTER_OF[it["kind"]]
        parts = []
        for w in aslist(it.get("where")):
            found = [(k, r) for k in doc if (r := scope_range(doc[k], w)) is not None]
            if not found:
                add("error", "lokasi", iid, f"label \"{w}\" tidak ditemukan di naskah")
                continue
            k, (a, b) = found[0]
            if k != chap:
                add("error", "lingkup-bab", iid, f"{it['kind']} {iid} harus ada di {chap}, ditemukan di {k} ({w})")
            seg = doc[k][a:b]
            pats = aslist(it.get("para"))
            if pats:
                seg = [u for u in units(seg) if any(re.search(p, plain(u)) for p in pats)]
            else:
                seg = ["\n".join(seg)]
            parts += seg
        if it.get("where") and not parts:
            add("error", "lokasi", iid, f"para {aslist(it.get('para'))} tidak cocok dengan paragraf mana pun di "
                f"{', '.join(aslist(it.get('where')))}")
        raw_of[iid] = "\n".join(parts)
        if parts and it.get("anchor") and not re.search(it["anchor"], plain(raw_of[iid])):
            add("error", "jangkar", iid, f"jangkar /{it['anchor']}/ tidak ditemukan di {', '.join(aslist(it.get('where')))}")
        if it.get("fig"):
            f = KA / "diagrams" / f"{it['fig']['file']}.yaml"
            if not f.exists() or not re.search(it["fig"]["anchor"], plain(f.read_text())):
                add("error", "gambar", iid, f"/{it['fig']['anchor']}/ tidak ada di diagrams/{it['fig']['file']}.yaml")
        if it["kind"] in ("teori", "mekanisme"):
            for key in it.get("keys", []):
                if key not in bib:
                    add("warn", "kunci-bib", iid, f"\"{key}\" belum ada di references.bib")
                elif parts and key not in cites(raw_of[iid]):
                    add("warn", "kunci-bib", iid, f"\"{key}\" dicantumkan pada peta tetapi tidak dikutip di "
                        f"{', '.join(aslist(it.get('where')))}")
    plain_of = {i: plain(t) for i, t in raw_of.items()}

    def where_labels(iid):
        return {w for w in aslist(items[iid].get("where")) if w.startswith("sec:")}

    key_owners: dict[str, set[str]] = {}
    for i in of("teori", "mekanisme"):
        for k in items[i].get("keys", []):
            key_owners.setdefault(k, set()).add(i)
    group_terms = mp.get("group_terms", {})
    label_owners: dict[str, set[str]] = {}
    for i in of("teori", "mekanisme", "proposisi"):
        for l in where_labels(i):
            label_owners.setdefault(l, set()).add(i)

    def evidence(raw: str, dst: str, distinctive_keys_only: bool = False) -> str | None:
        """How is dst visibly present in raw text: 'kunci', 'rujukan', 'istilah', 'kolektif' or None.
        distinctive_keys_only: count a key only if no other T/C claims it (for whole-chapter searches, where a
        widely cited key such as tawosi2022 would otherwise make every theory built on it look used)."""
        d = items.get(dst, {})
        keys = {k for k in d.get("keys", []) if not distinctive_keys_only or key_owners.get(k) == {dst}}
        if keys & cites(raw):
            return "kunci"
        labels = {l for l in where_labels(dst) if not distinctive_keys_only or label_owners.get(l) == {dst}}
        if labels & refs(raw):
            return "rujukan"
        p = plain(raw)
        if any(re.search(x, p, re.I) for x in d.get("terms", [])):
            return "istilah"
        if any(re.search(x, p, re.I) for x in group_terms.get(d.get("kind"), [])):
            return "kolektif"
        return None

    def ref_ok(iid, field, kinds):
        for dst in links(iid, field):
            if dst not in items:
                add("error", "rujukan-peta", iid, f"{field}: {dst} tidak ada di peta" +
                    (" (dikeluarkan pada skenario ini)" if args.scenario == "kuantitatif" else ""))
            elif items[dst]["kind"] not in kinds:
                add("error", "rujukan-peta", iid, f"{field}: {dst} bukan {'/'.join(kinds)}")

    for i in list(items):
        ref_ok(i, "pp", ["pp"]); ref_ok(i, "resolved_by", ["teori", "mekanisme"])
        ref_ok(i, "uses", ["teori", "mekanisme"]); ref_ok(i, "tests", ["proposisi"])
        ref_ok(i, "addresses", ["masalah"]); ref_ok(i, "probes", ["metode"])
    for i in items:
        for f in ("pp", "resolved_by", "uses", "tests", "addresses", "probes"):
            items[i][f] = [d for d in links(i, f) if d in items]

    users = lambda dst, field, kinds: [e for e in of(*kinds) if dst in links(e, field)]
    METHOD = ("metode", "probe")

    def pp_of(e):  # a probe answers the PPs of the elements it probes when it names none itself
        own = links(e, "pp")
        if own or items[e]["kind"] != "probe":
            return own
        return sorted({p for x in links(e, "probes") for p in links(x, "pp")})

    # 2. masalah: >=1 PP, resolved by >=1 T/C, addressed by >=1 E/K ----------------------------------------
    bab2_keys = bab_cites.get("bab2", set())
    for m in of("masalah"):
        if not links(m, "pp"):
            add("error", "M-PP", m, "masalah tidak dipetakan ke PP mana pun")
        ts = links(m, "resolved_by")
        if not ts:
            add("error", "M-T", m, "masalah tidak diselesaikan teori Bab 2 mana pun")
        has_terms = lambda i: any(re.search(x, plain_of.get(i, ""), re.I) for x in items[m].get("terms", []))
        if items[m].get("terms") and ts:
            miss = [t for t in ts if not has_terms(t)]
            if len(miss) == len(ts):
                add("warn", "M-T-bukti", m, f"tidak satu pun teori penyelesainya ({', '.join(ts)}) memuat istilah masalah {m}")
            elif miss:
                add("info", "M-T-bukti", m, f"teks {', '.join(miss)} tidak memuat istilah masalah {m}")
        es = users(m, "addresses", METHOD)
        if not es:
            add("error", "M-E", m, "masalah tidak ditangani elemen metode atau probe Bab 3 mana pun")
        if items[m].get("terms") and es:
            miss = [e for e in es if not has_terms(e)]
            if len(miss) == len(es):
                add("warn", "M-E-bukti", m, f"tidak satu pun elemen penanganinya ({', '.join(es)}) memuat istilah masalah {m}")
            elif miss:
                add("info", "M-E-bukti", m, f"teks {', '.join(miss)} tidak memuat istilah masalah {m}")
        for k in sorted(cites(raw_of.get(m, "")) - bab2_keys):
            add("warn", "M-kunci-luar-Bab2", m, f"Bab 1 bersandar pada \"{k}\", yang tidak dipaparkan di Bab 2")
    for k in sorted(bab_cites.get("bab1", set()) - bab2_keys):
        add("warn", "Bab1-kunci-luar-Bab2", k, "dikutip di Bab 1 tetapi tidak dipaparkan di Bab 2")

    # 3. theory / mechanism used in Bab 3 (text evidence) -------------------------------------------------
    usage: dict[str, dict[str, str | None]] = {}
    bab3_raw = bab_text.get("bab3", "")
    for t in of("teori", "mekanisme"):
        usage[t] = {e: evidence(raw_of.get(e, ""), t) for e in users(t, "uses", METHOD)}
        good = [e for e, ev in usage[t].items() if ev]
        for e, ev in usage[t].items():
            if not ev:
                add("warn", "E-T-bukti", e, f"menyatakan memakai {t}, tetapi teks {e} tidak mengutip kuncinya, "
                    f"tidak memakai istilahnya, dan tidak merujuk subbabnya")
            elif ev == "kolektif":
                add("info", "E-T-kolektif", e, f"memakai {t} hanya sebagai bagian dari keluarga \"mekanisme kandidat\", "
                    f"tanpa menyebutnya")
        if not good:
            whole = evidence(bab3_raw, t, distinctive_keys_only=True)
            if whole:
                add("warn", "T-E-peta", t, f"Bab 3 memakai {t} ({whole}), tetapi tidak ada elemen metode yang "
                    f"dipetakan dengan bukti; perbaiki peta")
            else:
                add("error", "T-E", t, f"{items[t]['kind']} Bab 2 tidak dipakai di Bab 3 (tidak ada kunci, istilah, "
                    f"atau rujukan subbabnya di Bab 3): teori yatim")
        for k in items[t].get("keys", []):
            if k not in bab_cites.get("bab3", set()):
                add("warn", "T-kunci-Bab3", t, f"\"{k}\" dipaparkan di Bab 2 tetapi tidak dikutip di Bab 3")
        # grounded when it resolves a problem, underlies P1/P2 directly or through a candidate mechanism, or (for a
        # source marked method_basis) underlies a Bab 3 measure with text evidence
        if not (users(t, "resolved_by", ["masalah"]) or users(t, "uses", ["proposisi", "mekanisme"])
                or (items[t].get("method_basis") and good)):
            add("warn", "T-M", t, "tidak menyelesaikan masalah Bab 1 dan tidak mendasari P1/P2 (hanya latar?)")

    # 4. method elements and probes: PP, theory, keys introduced in Bab 2 ----------------------------------
    method_keys = set(mp.get("method_keys", []))
    for e in of(*METHOD):
        it = items[e]
        if not pp_of(e):
            add("error", "E-PP", e, "elemen metode tidak menjawab PP1 atau PP2")
        if not links(e, "uses") and not it.get("no_theory_ok"):
            add("warn" if it["kind"] == "metode" else "error", "E-T", e,
                "tanpa dasar teori Bab 2" + (" (probe tidak tertelusur ke Bab 2)" if it["kind"] == "probe"
                                             else " (beri no_theory_ok bila memang prosedural)"))
        for k in sorted(cites(raw_of.get(e, "")) - bab2_keys - method_keys):
            add("warn", "E-kunci-luar-Bab2", e, f"Bab 3 bersandar pada \"{k}\", yang tidak dipaparkan di Bab 2")
    for k in of("probe"):
        if not links(k, "probes"):
            add("error", "K-E", k, "probe wawancara tidak memeriksa elemen metode mana pun")
        if not any(r in {l for t in of("teori", "mekanisme") for l in where_labels(t)} or
                   r in [x[0] for x in sec_labels(doc["bab2"])] for r in refs(raw_of.get(k, ""))) \
                and not (cites(raw_of.get(k, "")) & bab2_keys):
            add("error", "K-Bab2", k, "baris panduan tidak merujuk subbab atau rujukan Bab 2 mana pun")

    # 5. PP <-> Tujuan concepts; every PP has a masalah and a method element ------------------------------
    def items_after(lines, label):
        i = label_line(lines, label)
        out = []
        for l in lines[(i or 0) + 1:] if i is not None else []:
            if SECTIONING.match(l):
                break
            if (m := re.match(r"\s*\\item\s+(.*)", l)):
                out.append(plain(m.group(1)).lower())
        return out
    pps = items_after(doc["bab1"], mp.get("pp_label", "sec:pertanyaanPenelitian"))
    tuj = items_after(doc["bab1"], mp.get("tujuan_label", "sec:tujuanPenelitian"))
    pp_text = {}
    if len(pps) != len(tuj) or len(pps) != len(of("pp")):
        add("error", "PP-Tujuan", "PP", f"{len(pps)} PP di naskah, {len(tuj)} tujuan, {len(of('pp'))} PP di peta")
    for n, p in enumerate(sorted(of("pp"))):
        q, t = (pps[n] if n < len(pps) else ""), (tuj[n] if n < len(tuj) else "")
        pp_text[p] = (q, t)
        for c in items[p].get("concepts", []):
            if not re.search(c, q, re.I):
                add("error", "PP-konsep", p, f"PP{n + 1} tidak memuat konsep /{c}/")
            if not re.search(c, t, re.I):
                add("error", "PP-konsep", p, f"Tujuan {n + 1} tidak memuat konsep /{c}/")
        if not users(p, "pp", ["masalah"]):
            add("error", "PP-M", p, "PP tidak berakar pada masalah Bab 1")
        if not [e for e in of(*METHOD) if p in pp_of(e)]:
            add("error", "PP-E", p, "PP tidak dijawab elemen metode Bab 3")

    # 6. propositions: defined in the kerangka, derived from T with cited evidence, answer a PP, tested in Bab 3
    for p in of("proposisi"):
        for t in links(p, "uses"):
            if not evidence(raw_of.get(p, ""), t):
                add("warn", "P-T-bukti", p, f"diturunkan dari {t} menurut peta, tetapi paragraf {p} tidak mengutip/menyebutnya")
        if not links(p, "uses"):
            add("error", "P-T", p, "proposisi tanpa dasar teori Bab 2")
        if not links(p, "pp"):
            add("error", "P-PP", p, "proposisi tidak menjawab PP")
        es = users(p, "tests", ["metode"])
        if not es:
            add("error", "P-E", p, "proposisi tidak diuji elemen metode Bab 3 mana pun")
        for e in es:
            if raw_of.get(e) and not re.search(rf"\b{p}\b", plain_of[e]):
                add("warn", "P-E-bukti", e, f"menguji {p} menurut peta, tetapi teksnya tidak menyebut {p}")

    # 7. coverage: every Bab 2 / Bab 3 unit belongs to an item; every Bab 2 key belongs to a theory ----------
    def coverage(chap, kinds, structural, rule, what):
        claimed = {w for i in of(*kinds) for w in where_labels(i)}
        secs = sec_labels(doc[chap])
        rng = {l: (a, b) for l, a, b in secs}
        for l, a, b in secs:
            if l.startswith("bab:") or l in claimed or l in structural:
                continue
            if any(rng[c][0] <= a and b <= rng[c][1] for c in claimed if c in rng):
                continue
            add("warn", rule, l, f"subbab {chap} tidak dipetakan ke {what} mana pun")
    coverage("bab2", ("teori", "mekanisme", "proposisi"), set(mp.get("bab2_structural_labels", [])),
             "bab2-tanpa-T", "T/C/P (teori yatim yang tersembunyi?)")
    coverage("bab3", METHOD, set(mp.get("bab3_structural_labels", [])), "bab3-tanpa-E", "elemen metode")
    claimed_keys = {k for i in of("teori", "mekanisme") for k in items[i].get("keys", [])}
    for k in sorted(bab2_keys - claimed_keys - set(mp.get("bab2_background_keys", []))):
        add("warn", "bab2-kunci-tanpa-T", k, "dikutip di Bab 2 tetapi tidak termasuk T/C mana pun")
    for k in mp.get("slr_included", []):
        if k not in claimed_keys:
            add("error", "slr", k, "studi terpilih SLR tidak termasuk T/C mana pun")
        if k not in bab2_keys:
            add("error", "slr", k, "studi terpilih SLR tidak dikutip di Bab 2")

    # 8. probes: every K row of the interview guide is mapped ----------------------------------------------
    k_def = set(re.findall(r"^\s*(K\d+)\s*&", bab_text.get("bab3", ""), re.M))
    k_map = set(of("probe"))
    if args.scenario != "kuantitatif":
        for k in sorted(k_def - k_map, key=lambda x: int(x[1:])):
            add("error", "K-peta", k, "pertanyaan wawancara tidak ada di peta (probe yatim)")
        for k in sorted(k_map - k_def, key=lambda x: int(x[1:])):
            add("error", "K-peta", k, "probe di peta tidak ada di Tabel panduan wawancara")

    report(mp, items, users, links, pp_of, usage, pp_text, args)


# --- report ----------------------------------------------------------------------------------------------
def report(mp, items, users, links, pp_of, usage, pp_text, args):
    sev = {"error": 0, "warn": 1, "info": 2}
    FIND.sort(key=lambda f: (sev[f[0]], f[1], f[2]))
    counts = {s: sum(f[0] == s for f in FIND) for s in sev}
    today = dt.date.today().isoformat()
    out = Path(args.out) if args.out else ROOT / "notes/gates" / f"keselarasan-{today}.md"
    of = lambda *kinds: [i for i, it in items.items() if it["kind"] in kinds]
    METHOD = ("metode", "probe")
    esc = lambda s: str(s).replace("|", "/")
    js = lambda xs: ", ".join(xs) or "**–**"
    n = {k: len(of(k)) for k in CHAPTER_OF}
    md = [f"# Gate 3: keselarasan ({today}, skenario {args.scenario})", "",
          f"Peta: `{Path(args.map).resolve().relative_to(ROOT) if Path(args.map).resolve().is_relative_to(ROOT) else args.map}`. "
          f"Butir: {n['masalah']} M, {n['pp']} PP, {n['teori']} T, {n['mekanisme']} C, {n['proposisi']} P, "
          f"{n['metode']} E, {n['probe']} K. Hasil: **{counts['error']} error**, {counts['warn']} warn, {counts['info']} info.", "",
          "Bukti dibaca dari teks naskah, bukan dari peta: ● = tautan dinyatakan dan teks elemen Bab 3 mengutip kunci, "
          "memakai istilah, atau merujuk subbab teori itu; ◐ = teks hanya menyebut keluarga \"mekanisme kandidat\"; "
          "○ = tautan dinyatakan tetapi teksnya tidak menunjukkannya.", "",
          "## 1. Masalah → PP → teori Bab 2 → metode Bab 3", "",
          "| M | Masalah | PP | Diselesaikan oleh (Bab 2) | Ditangani oleh (Bab 3) |", "|---|---|---|---|---|"]
    for m in of("masalah"):
        md.append(f"| {m} | {esc(items[m].get('title', ''))} | {js(links(m, 'pp'))} | {js(links(m, 'resolved_by'))} | "
                  f"{js(users(m, 'addresses', METHOD))} |")
    md += ["", "## 2. PP ⇄ Tujuan", "", "| PP | Konsep wajib | Masalah | Elemen metode / probe |", "|---|---|---|---|"]
    for p in of("pp"):
        q, t = pp_text.get(p, ("", ""))
        cs = [f"{c} ({'PP' if re.search(c, q, re.I) else '**–PP**'}, {'T' if re.search(c, t, re.I) else '**–T**'})"
              for c in items[p].get("concepts", [])]
        md.append(f"| {p} | {'; '.join(cs)} | {js(users(p, 'pp', ['masalah']))} | "
                  f"{js([e for e in of(*METHOD) if p in pp_of(e)])} |")
    md += ["", "## 3. Teori dan mekanisme Bab 2: dipakai di Bab 3?", "",
           "| T/C | Konsep | Dipakai oleh (bukti) | Dinyatakan tanpa bukti | Menyelesaikan M | Mendasari P | Status |",
           "|---|---|---|---|---|---|---|"]
    errs = {(r, i) for s, r, i, _ in FIND if s == "error"}
    warns = {(r, i) for s, r, i, _ in FIND if s == "warn"}
    for t in of("teori", "mekanisme"):
        good = [f"{e} ({ev})" for e, ev in usage[t].items() if ev]
        bad = [e for e, ev in usage[t].items() if not ev]
        status = "**yatim**" if ("T-E", t) in errs else "peta kurang" if ("T-E-peta", t) in warns else "dipakai"
        md.append(f"| {t} | {esc(items[t].get('title', ''))} | {', '.join(good) or '**–**'} | {', '.join(bad) or '–'} | "
                  f"{', '.join(users(t, 'resolved_by', ['masalah'])) or '–'} | {', '.join(users(t, 'uses', ['proposisi'])) or '–'} | {status} |")
    cols = of(*METHOD)
    md += ["", "## 4. Matriks teori × elemen metode dan probe", "",
           "| T/C | " + " | ".join(cols) + " | Σ● |", "|---|" + "---|" * (len(cols) + 1)]
    for t in of("teori", "mekanisme"):
        row = ["◐" if usage[t].get(e) == "kolektif" else "●" if usage[t].get(e) else "○" if e in usage[t] else ""
               for e in cols]
        k = row.count("●")
        md.append(f"| {t} | " + " | ".join(row) + f" | {k if k else '**0**'} |")
    md += ["", "## 5. Proposisi", "", "| P | PP | Diturunkan dari | Diuji oleh |", "|---|---|---|---|"]
    for p in of("proposisi"):
        md.append(f"| {p} | {js(links(p, 'pp'))} | {js(links(p, 'uses'))} | {js(users(p, 'tests', ['metode']))} |")
    md += ["", "## 6. Elemen metode Bab 3", "",
           "| E | Elemen | Label | PP | Teori | Menguji | Menangani M | Diperiksa probe | Catatan |", "|---|---|---|---|---|---|---|---|---|"]
    for e in of("metode"):
        it = items[e]
        flags = [x for x in ("mixed_only", "context_ok", "no_theory_ok") if it.get(x)]
        md.append(f"| {e} | {esc(it.get('title', ''))} | `{', '.join(aslist(it.get('where')))}` | {js(pp_of(e))} | "
                  f"{', '.join(links(e, 'uses')) or '–'} | {', '.join(links(e, 'tests')) or '–'} | "
                  f"{', '.join(links(e, 'addresses')) or '–'} | {', '.join(users(e, 'probes', ['probe'])) or '–'} | {', '.join(flags)} |")
    if of("probe"):
        md += ["", "## 7. Probe wawancara K1–K10", "",
               "| K | Fokus | Memeriksa elemen | Telusur Bab 2 | PP | Menangani M |", "|---|---|---|---|---|---|"]
        for k in of("probe"):
            md.append(f"| {k} | {esc(items[k].get('title', ''))} | {js(links(k, 'probes'))} | {js(links(k, 'uses'))} | "
                      f"{js(pp_of(k))} | {', '.join(links(k, 'addresses')) or '–'} |")
    md += ["", "## 8. Temuan", "", "| Tingkat | Aturan | Butir | Temuan |", "|---|---|---|---|"]
    md += [f"| {s} | {r} | {i} | {esc(m)} |" for s, r, i, m in FIND]
    md += ["", "## Lampiran: dasar tautan (dari peta)", ""]
    md += [f"- **{i}**: {items[i]['why']}" for i in items if items[i].get("why")]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md) + "\n")
    print(f"Gate 3 keselarasan ({args.scenario}): {counts['error']} error, {counts['warn']} warn, {counts['info']} info -> "
          f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    for s, r, i, m in FIND:
        if s != "info":
            print(f"  [{s}] {r:20} {i:22} {m}")
    sys.exit(1 if counts["error"] and not args.no_fail else 0)


if __name__ == "__main__":
    main()
