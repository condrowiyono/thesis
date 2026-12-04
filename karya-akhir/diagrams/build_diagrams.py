#!/usr/bin/env python3
"""Build manuscript diagrams from YAML specs into TikZ.

Each ``diagrams/<name>.yaml`` becomes ``assets/diagrams/<name>.tex``: a bare ``tikzpicture`` that the chapter
pulls in with ``\\input{assets/diagrams/<name>.tex}`` inside a ``figure``. Text is LaTeX, so ``\\f{...}`` and
``\\textcite{...}`` work and the figure uses the thesis font and bibliography. Edit the YAML, never the
generated ``.tex``.

Usage (from the repo root):
    .venv/bin/python karya-akhir/diagrams/build_diagrams.py              # all specs
    .venv/bin/python karya-akhir/diagrams/build_diagrams.py kerangka-teoretis --preview

``--preview`` also compiles a standalone copy with the Docker TeX image used by ``build.sh`` (citations are
replaced by plain author–year labels taken from ``config/references.bib``) and writes
``diagrams/preview/<name>.pdf`` and ``.png`` (about 10 s instead of a full thesis build).

Spec format (all lengths in cm; y grows upwards; see kerangka-teoretis.yaml for a full example):

    width: 15                      # informational: the text block is 15 cm wide
    font: \\footnotesize           # default node font
    styles:                        # node styles: TikZ options added to the base box style
      construct: {fill: blue!6, draw: blue!60!black, line width: 0.8pt}
    edge_styles:                   # edge styles: TikZ options
      relasi: {line width: 1pt}
    nodes:
      - id: x                      # unique, letters/digits only
        at: [0, 0]                 # centre of the box
        width: 3.4                 # text width
        style: construct           # optional, a key of `styles`
        title: Komposisi tim       # optional bold first line
        text: |                    # optional body (LaTeX); blank lines are ignored
          Indikator lintas situs
        cite: [herbsleb2001]       # optional; rendered as a last line with \\textcite
        inline_cite: true          # optional: \\parencite after the text instead; "line" puts it on its own line
        font: \\scriptsize         # optional override (size goes in the TikZ font key)
    groups:                        # background frames fitted around member nodes
      - id: teori
        members: [a, b]
        title: Landasan teori      # drawn at the top-left corner of the frame
        title_width: 4             # optional: wrap the title at this width (cm)
        style: {fill: gray!8}      # optional TikZ options
        pad: 0.2                   # optional space between members and frame
    edges:
      - from: x                    # node id, or node.anchor (x.east, x.south, x.north west)
        to: y
        style: relasi              # optional, a key of `edge_styles`
        label: berkaitan dengan    # optional
        label_pos: above           # optional: above, below, left, right, (default above)
        bend: 20                   # optional: bend left by N degrees (negative = right)
        path: "|-"                 # optional: orthogonal routing ("|-" or "-|")
        via: [[0, 4], [9, 4]]      # optional: route through fixed points (overrides path/bend)
        label_seg: 1               # optional: which segment of a `via` route carries the label
    legend:                        # optional, drawn below the diagram
      at: [0, -9]
      items:
        - {edge: relasi, text: Keterkaitan yang diuji}
        - {node: construct, text: Konstruk}
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
KA = HERE.parent
OUT_DIR = KA / "assets" / "diagrams"
PREVIEW_DIR = HERE / "preview"
DOCKER_IMAGE = "texlive/texlive:latest"
LIBRARIES = "arrows.meta,fit,backgrounds,positioning,calc,shapes.geometric"

NOHYPHEN = r"execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}"
BASE_NODE = rf"rectangle, rounded corners=2pt, draw=black!70, align=center, inner sep=3pt, {NOHYPHEN}"
BASE_EDGE = "-{Stealth[length=2.2mm]}, draw=black!75, line width=0.6pt"


def tikz_opts(d: dict | None) -> str:
    """{fill: blue!6, line width: 1pt, dashed: true} -> 'fill=blue!6, line width=1pt, dashed'."""
    if not d:
        return ""
    out = []
    for k, v in d.items():
        if v is True:
            out.append(str(k))
        elif v is False or v is None:
            continue
        else:
            out.append(f"{k}={v}")
    return ", ".join(out)


def node_body(n: dict) -> str:
    """Title (bold), text lines, citation line (grey). The font size goes in the TikZ `font` key, not here,
    because a size change inside the node text breaks the line spacing of wrapped lines."""
    parts = []
    if n.get("title"):
        parts.append(rf"\textbf{{{n['title'].strip()}}}")
    if n.get("text"):
        parts.extend(ln.strip() for ln in str(n["text"]).strip().splitlines() if ln.strip())
    if n.get("cite") and n.get("inline_cite"):
        cite = rf"\parencite{{{','.join(n['cite'])}}}"
        if n["inline_cite"] == "line":            # "(Author, Year)" on its own line, kept unbroken
            parts.append(rf"\mbox{{{cite}}}")
        elif parts:
            parts[-1] += " " + cite
        else:
            parts.append(cite)
    elif n.get("cite"):
        cites = "; ".join(rf"\textcite{{{k}}}" for k in n["cite"])
        parts.append(rf"\textcolor{{black!65}}{{{cites}}}")
    return r"\\ ".join(parts)


def endpoint(ref: str) -> str:
    """'a', 'a.east', '[yshift=3mm]a.east' or 'a.north -| b.south' -> TikZ coordinate."""
    return f"({ref})"


def endpoint_ids(ref: str) -> list[str]:
    ref = re.sub(r"^\[[^\]]*\]", "", ref)
    return [part.strip().split(".")[0] for part in re.split(r"-\||\|-", ref)]


def text_cm(n: dict, labels: dict, char_w: float) -> float:
    """Rough rendered length of a box's text in cm (for the mindmap layout)."""
    t = " ".join(str(n.get(k, "")) for k in ("title", "text"))
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?\{([^{}]*)\}", r"\2", t).replace("\\", " ")
    if n.get("cite"):
        t += " (" + "; ".join(re.sub(r" \((\d{4})\)$", r", \1", labels.get(k, k)) for k in n["cite"]) + ")"
    return len(t) * char_w


def expand_mindmap(spec: dict) -> dict:
    """layout: mindmap -> nodes/edges. Branches go left or right of the root; a branch's children are either
    leaves or groups with leaves. Rows are stacked top-down per side; parents sit at the mean height of their
    children; boxes are joined by horizontal S-curves. All sizes come from `mindmap:` in the spec."""
    m = spec["mindmap"]
    W = m["widths"]                       # text widths: root, branch, group, leaf
    gap, pad = m.get("gap", 0.3), 0.21    # gap between columns; 2 x inner sep (3pt)
    line_h, char_w = m.get("line_height", 0.34), m.get("char_width", 0.135)
    row_gap, group_gap, branch_gap = m.get("row_gap", 0.06), m.get("group_gap", 0.14), m.get("branch_gap", 0.32)
    labels = bib_labels()

    def h(n, width):
        lines = max(1, -(-text_cm(n, labels, char_w) // width))  # ceil
        lines += 1 if (n.get("title") and n.get("text")) else 0
        return lines * line_h + pad

    xb = W["root"] / 2 + gap + W["branch"] / 2 + pad
    xg = xb + W["branch"] / 2 + gap + W["group"] / 2 + pad
    xl = xg + W["group"] / 2 + gap + W["leaf"] / 2 + pad
    wide = W["group"] + gap + W["leaf"] + pad      # a leaf hanging directly from a branch spans both columns
    xw = xg - W["group"] / 2 + wide / 2

    nodes = [{"style": "root", **m["root"], "id": "root", "at": [0, 0], "width": W["root"]}]
    edges, uid = [], [0]

    def new_id(prefix):
        uid[0] += 1
        return f"{prefix}{uid[0]}"

    for side in ("left", "right"):
        sgn = -1 if side == "left" else 1
        out_a, in_a = (180, 0) if side == "left" else (0, 180)
        anc_out, anc_in = ("west", "east") if side == "left" else ("east", "west")
        placed = []                                         # (node, y_top, height) before centring
        y = 0.0
        for b in [b for b in m["branches"] if b.get("side", "right") == side]:
            bid = new_id("b")
            child_ys = []
            for c in b.get("children", []):
                if c.get("children"):
                    gid = new_id("g")
                    leaf_ys = []
                    for leaf in c["children"]:
                        lid = new_id("l")
                        hh = h(leaf, W["leaf"])
                        placed.append(({"style": "leaf", **leaf, "id": lid, "x": sgn * xl, "width": W["leaf"]}, y, hh))
                        leaf_ys.append(y - hh / 2)
                        edges.append(dict(src=gid, dst=lid))
                        y -= hh + row_gap
                    gh = h(c, W["group"])
                    span = leaf_ys[0] - leaf_ys[-1]
                    if gh > span + h(c["children"][-1], W["leaf"]):   # group taller than its rows: add room
                        y -= gh - span
                    gy = (leaf_ys[0] + leaf_ys[-1]) / 2
                    placed.append(({"style": "group", **{k: v for k, v in c.items() if k != "children"},
                                    "id": gid, "x": sgn * xg, "width": W["group"]}, gy + gh / 2, gh))
                    child_ys.append(gy)
                    edges.append(dict(src=bid, dst=gid))
                    y -= group_gap
                else:
                    lid = new_id("l")
                    hh = h(c, wide)
                    placed.append(({"style": "leaf", **c, "id": lid, "x": sgn * xw, "width": wide}, y, hh))
                    child_ys.append(y - hh / 2)
                    edges.append(dict(src=bid, dst=lid))
                    y -= hh + row_gap + group_gap / 2
            bh = h(b, W["branch"])
            by = (child_ys[0] + child_ys[-1]) / 2 if child_ys else y - bh / 2
            placed.append(({"style": "branch", **{k: v for k, v in b.items() if k not in ("children", "side")},
                            "id": bid, "x": sgn * xb, "width": W["branch"]}, by + bh / 2, bh))
            edges.append(dict(src="root", dst=bid))
            y -= branch_gap
        total = -y - branch_gap
        for node, top, hh in placed:
            node["at"] = [round(node.pop("x"), 3), round(top - hh / 2 + total / 2, 3)]
            nodes.append(node)
        for e in edges:
            if not e.get("done"):
                e.update(done=True, side_out=anc_out, side_in=anc_in, o=out_a, i=in_a)
        spec.setdefault("_height", {})[side] = total

    spec["nodes"] = nodes
    spec["edges"] = [dict(**{"from": f"{e['src']}.{e['side_out']}", "to": f"{e['dst']}.{e['side_in']}",
                             "out": e["o"], "in": e["i"], "style": "mm"}) for e in edges]
    spec.setdefault("edge_styles", {}).setdefault("mm", {"draw": "black!55", "line width": "0.5pt", "-": True})
    spec["_size"] = (2 * (xl + W["leaf"] / 2 + pad / 2), max(spec["_height"].values()))
    return spec


def build_tikz(spec: dict, name: str) -> str:
    if spec.get("layout") == "mindmap":
        spec = expand_mindmap(spec)
    font = spec.get("font", r"\footnotesize")
    styles = spec.get("styles", {})
    edge_styles = spec.get("edge_styles", {})
    L = [
        f"% GENERATED by diagrams/build_diagrams.py from diagrams/{name}.yaml -- do not edit by hand.",
        f"% Needs \\usetikzlibrary{{{LIBRARIES}}} in the preamble (thesis.tex).",
        r"\begin{tikzpicture}[",
        f"  box/.style={{{BASE_NODE}}},",
        f"  edge/.style={{{BASE_EDGE}}},",
        f"  lbl/.style={{{NOHYPHEN}}},",
    ]
    for s, opts in styles.items():
        L.append(f"  n-{s}/.style={{box, {tikz_opts(opts)}}},")
    for s, opts in edge_styles.items():
        L.append(f"  e-{s}/.style={{edge, {tikz_opts(opts)}}},")
    L.append("]")

    ids = set()
    for n in spec["nodes"]:
        nid = n["id"]
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", nid) or nid in ids:
            sys.exit(f"bad or duplicate node id: {nid!r}")
        ids.add(nid)
        st = f"n-{n['style']}" if n.get("style") else "box"
        x, y = n["at"]
        w = n.get("width", 3.0)
        nf = n.get("font", font)
        L.append(f"\\node[{st}, text width={w}cm, font=\\linespread{{1}}{nf}] ({nid}) at ({x},{y}) {{{node_body(n)}}};")

    # Groups: an invisible box fitted to the members, the title placed on top of it, and a visible frame
    # fitted around both (drawn on the background layer so it never covers boxes or arrows).
    for g in spec.get("groups", []):
        gid = g["id"]
        missing = [m for m in g["members"] if m not in ids]
        if missing:
            sys.exit(f"group {gid}: unknown members {missing}")
        members = "".join(f"({m})" for m in g["members"])
        pad = g.get("pad", 0.2)
        L.append(f"\\node[fit={members}, inner sep={pad}cm] ({gid}in) {{}};")
        fit = f"({gid}in)"
        if g.get("title"):
            tf = g.get("title_font", r"\scriptsize\bfseries")
            tw = f", text width={g['title_width']}cm" if g.get("title_width") else ""
            L.append(f"\\node[lbl, anchor=south west, inner sep=2pt, align=left{tw}, font=\\linespread{{1}}{tf}] "
                     f"({gid}title) at ({gid}in.north west) {{{g['title']}}};")
            fit += f"({gid}title)"
        opts = tikz_opts(g.get("style") or {"draw": "black!40", "dashed": True})
        L.append(r"\begin{scope}[on background layer]")
        L.append(f"\\node[fit={fit}, inner sep=0pt, rectangle, rounded corners=3pt, {opts}] ({gid}) {{}};")
        L.append(r"\end{scope}")

    for e in spec.get("edges", []):
        known = ids | {g["id"] for g in spec.get("groups", [])}
        for end in (e["from"], e["to"]):
            if any(i not in known for i in endpoint_ids(end)):
                sys.exit(f"edge endpoint not found: {end}")
        st = f"e-{e['style']}" if e.get("style") else "edge"
        label = ""
        if e.get("label"):
            pos = e.get("label_pos", "above")
            lf = e.get("label_font", r"\scriptsize")
            where = e.get("label_at", "midway")
            label = (f" node[lbl, {where}, {pos}, align=center, inner sep=1.5pt, fill=white, fill opacity=0.85, "
                     f"text opacity=1, font=\\linespread{{1}}{lf}] {{{e['label']}}}")
        src, dst = endpoint(e["from"]), endpoint(e["to"])
        if e.get("via"):
            # polyline through fixed points; the label sits on segment `label_seg` (0 = first)
            pts = [src] + [f"({x},{y})" for x, y in e["via"]] + [dst]
            seg = e.get("label_seg", len(pts) // 2 - 1)
            path = pts[0]
            for i, p_ in enumerate(pts[1:]):
                path += f" --{label if i == seg else ''} {p_}"
            L.append(f"\\draw[{st}] {path};")
        elif "out" in e:
            L.append(f"\\draw[{st}] {src} to[out={e['out']}, in={e['in']}]{label} {dst};")
        elif e.get("bend"):
            b = e["bend"]
            L.append(f"\\draw[{st}] {src} to[bend {'left' if b > 0 else 'right'}={abs(b)}]{label} {dst};")
        else:
            conn = {"|-": "|-", "-|": "-|"}.get(e.get("path"), "--")
            L.append(f"\\draw[{st}] {src} {conn}{label} {dst};")

    lg = spec.get("legend")
    if lg:
        x0, y0 = lg["at"]
        step = lg.get("step", 4.0)
        per_row = lg.get("per_row", 4)
        for i, it in enumerate(lg["items"]):
            x = x0 + (i % per_row) * step
            y = y0 - (i // per_row) * 0.5
            if "edge" in it:
                L.append(f"\\draw[e-{it['edge']}] ({x},{y}) -- ++(0.8,0);")
            else:
                L.append(f"\\node[n-{it['node']}, minimum width=0.6cm, minimum height=0.3cm, inner sep=0pt] at ({x + 0.4},{y}) {{}};")
            L.append(f"\\node[anchor=west, inner sep=1pt, font=\\scriptsize] at ({x + 0.95},{y}) {{{it['text']}}};")
    L.append(r"\end{tikzpicture}%")
    return "\n".join(L) + "\n"


# --- preview ----------------------------------------------------------------------------------------------
_ACC = {r'{\"o}': "ö", r'{\"u}': "ü", r'{\"a}': "ä", r"{\o}": "ø", r"{\'e}": "é"}


def bib_labels() -> dict:
    bib = (KA / "config" / "references.bib").read_text()
    labels = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S):
        key, body = m.group(1).strip(), m.group(2)
        au = re.search(r"author\s*=\s*\{(.*)\},?\s*\n", body)
        yr = re.search(r"year\s*=\s*\{(\d{4})", body)
        if not (au and yr):
            continue
        a = au.group(1)
        for k, v in _ACC.items():
            a = a.replace(k, v)
        fam = [x.split(",")[0].strip().strip("{}") for x in a.split(" and ")]
        who = fam[0] if len(fam) == 1 else (f"{fam[0]} dan {fam[1]}" if len(fam) == 2 else f"{fam[0]} dkk.")
        labels[key] = f"{who} ({yr.group(1)})"
    return labels


def preview(tex: str, name: str, max_w: float = 15.0) -> None:
    if not shutil.which("docker"):
        sys.exit("--preview needs docker (same image as build.sh)")
    labels = bib_labels()
    body = re.sub(r"\\textcite\{([^}]*)\}",
                  lambda m: "; ".join(labels.get(k.strip(), k) for k in m.group(1).split(",")), tex)
    body = re.sub(r"\\parencite\{([^}]*)\}", lambda m: "(" + "; ".join(
        re.sub(r" \((\d{4})\)$", r", \1", labels.get(k.strip(), k)) for k in m.group(1).split(",")) + ")", body)
    PREVIEW_DIR.mkdir(exist_ok=True)
    doc = PREVIEW_DIR / f"{name}.tex"
    doc.write_text(
        "\\documentclass[border=4pt,12pt]{standalone}\n\\usepackage{pslatex}\n\\usepackage[utf8]{inputenc}\n"
        "\\usepackage[T1]{fontenc}\n\\usepackage[dvipsnames]{xcolor}\n\\usepackage{tikz}\n"
        f"\\usetikzlibrary{{{LIBRARIES}}}\n"
        "\\newcommand{\\f}[1]{\\textit{#1}}\n\\begin{document}\n" + body + "\\end{document}\n"
    )
    r = subprocess.run(["docker", "run", "--rm", "-v", f"{PREVIEW_DIR}:/work", "-w", "/work", DOCKER_IMAGE,
                        "pdflatex", "-interaction=nonstopmode", "-halt-on-error", doc.name],
                       capture_output=True, text=True)
    pdf = PREVIEW_DIR / f"{name}.pdf"
    if r.returncode or not pdf.exists():
        sys.exit(r.stdout[-3000:])
    for ext in (".aux", ".log"):
        (PREVIEW_DIR / f"{name}{ext}").unlink(missing_ok=True)
    import pypdfium2 as pdfium
    page = pdfium.PdfDocument(str(pdf))[0]
    border = 2 * 4 / 72.27 * 2.54
    w_cm, h_cm = page.get_width() / 72 * 2.54 - border, page.get_height() / 72 * 2.54 - border
    page.render(scale=2.5).to_pil().save(PREVIEW_DIR / f"{name}.png")
    warn = f"  WARNING: wider than {max_w} cm" if w_cm > max_w else ""
    print(f"preview: {pdf.relative_to(KA.parent)} (drawing {w_cm:.2f} x {h_cm:.2f} cm){warn}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("names", nargs="*", help="spec names without .yaml (default: all)")
    ap.add_argument("--preview", action="store_true", help="also compile a standalone PDF/PNG preview")
    args = ap.parse_args()
    specs = [HERE / f"{n}.yaml" for n in args.names] or sorted(HERE.glob("*.yaml"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path in specs:
        spec = yaml.safe_load(path.read_text())
        tex = build_tikz(spec, path.stem)
        out = OUT_DIR / f"{path.stem}.tex"
        out.write_text(tex)
        print(f"wrote {out.relative_to(KA.parent)}")
        if args.preview:
            preview(tex, path.stem, spec.get("width", 15))


if __name__ == "__main__":
    main()
