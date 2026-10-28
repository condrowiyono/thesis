"""Shared chart style and Indonesian formatting for the analysis notebooks.

Palette: dataviz reference palette, light mode (blue/orange/aqua validated all-pairs). Figure text comes
from data/derived/figures/teks-gambar.json (written with the naskah-id skill); `tx` falls back to the given
English default until a key has been written.
"""
import json
import logging
import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import Markdown, display
from statsmodels.stats.proportion import proportion_confint

SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
C_SINGLE, C_CROSS, C_THIRD = "#2a78d6", "#eb6834", "#1baf7a"


def apply():
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # font-weight fallback notices
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 9.5,
        "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "axes.labelcolor": INK2,
        "axes.titlecolor": INK, "axes.titlesize": 10, "axes.titleweight": "normal", "axes.titlelocation": "left",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "grid.linestyle": "-",
        "xtick.color": AXIS, "ytick.color": AXIS, "xtick.labelcolor": INK2, "ytick.labelcolor": INK2,
        "legend.frameon": False, "legend.labelcolor": INK2,
        "lines.linewidth": 2, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
        "figure.dpi": 110, "savefig.dpi": 200, "savefig.bbox": "tight",
        "mathtext.fontset": "custom", "mathtext.rm": "Helvetica Neue", "mathtext.it": "Helvetica Neue:italic",
    })


def load_text(fig_dir: Path) -> dict:
    path = fig_dir / "teks-gambar.json"
    return json.loads(path.read_text()) if path.exists() else {}


def tx(T: dict, fig: str, key: str, default: str) -> str:
    return T.get(fig, {}).get(key, default)


def it(text: str) -> str:
    """*term* -> italic in the same sans face (foreign terms such as effort, assignee)."""
    return re.sub(r"\*([^*]+)\*", lambda m: "$\\mathit{" + m.group(1).replace(" ", "\\ ") + "}$", text)


def num_id(v, decimals=None) -> str:
    """Indonesian number format: 1.153 · 5,0 · −0,12."""
    v = float(v)
    if decimals is None:
        s = f"{v:,.0f}" if v.is_integer() else f"{v:,.2f}".rstrip("0")
    else:
        s = f"{v:,.{decimals}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".").replace("-", "−")


def signed_id(v, decimals=2) -> str:
    return ("+" if v >= 0 else "−") + num_id(abs(v), decimals)


ID_NUM = plt.FuncFormatter(lambda v, _: num_id(v))
ID_PCT = plt.FuncFormatter(lambda v, _: f"{v * 100:.0f}%")
ID_PP = plt.FuncFormatter(lambda v, _: ("+" if v > 0 else "") + f"{v * 100:.0f}".replace("-", "−"))


def save(fig, path: Path, T: dict | None = None, key: str | None = None):
    """Save the PNG, show it, and print its caption and description (if written) underneath."""
    fig.savefig(path)
    plt.show()
    t = (T or {}).get(key or "", {})
    if t.get("caption"):
        text = f"**Gambar — {t['caption']}.** {t.get('keterangan', '')}"
        if t.get("sumber"):
            text += f"  \n{t['sumber']}"
        display(Markdown(text))


def dot_ci(ax, y, est, lo, hi, color, horizontal=True, label=None):
    """Dot + 95% CI whisker; the 2px surface ring keeps overlapping dots legible."""
    err = [[est - lo], [hi - est]]
    kw = dict(fmt="o", color=color, ecolor=color, elinewidth=2, capsize=0, markersize=7,
              markeredgecolor=SURFACE, markeredgewidth=2, label=label, zorder=3)
    if horizontal:
        ax.errorbar([est], [y], xerr=err, **kw)
    else:
        ax.errorbar([y], [est], yerr=err, **kw)


def rate(x: pd.Series) -> pd.Series:
    """Share of True with a 95% Wilson interval."""
    k, n = int(x.sum()), len(x)
    lo, hi = proportion_confint(k, n, method="wilson") if n else (np.nan, np.nan)
    return pd.Series({"n": n, "k": k, "rate": k / n if n else np.nan, "lo": lo, "hi": hi})
