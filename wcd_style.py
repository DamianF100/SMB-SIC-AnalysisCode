"""
Shared figure style for the WCD paper (Copernicus, copernicus.cls).

Import this at the top of every plotting script so all figures share the
same font, sizes, line widths and export settings:

    import wcd_style as ws
    ws.apply()
    fig = plt.figure(figsize=(ws.W_FULL, 9.5 * ws.CM))
    ...
    ws.save(fig, "f07")

Widths follow the Copernicus template:
    figure*  (two-column) -> \\includegraphics[width=12cm]
    figure   (one-column) -> \\includegraphics[width=8.3cm]
Figures are saved at exactly these widths (no bbox_inches="tight"), so LaTeX
does not rescale them and the font sizes below stay what they say.
"""

from pathlib import Path

import matplotlib as mpl
from matplotlib.font_manager import fontManager

# ------------------------------------------------------------------ sizes
CM = 1 / 2.54
W_FULL = 12.0 * CM      # figure*  (large figures)
W_SINGLE = 8.3 * CM     # figure   (small figures)

FS = 8                  # axis labels, tick labels, colour-bar labels
FS_SMALL = 7            # legends, annotations, map grid labels
FS_PANEL = 9            # (a), (b), ... panel labels

LW_AXES = 0.6           # axes frame, colour-bar outline, coastlines
LW_GRID = 0.5           # grid / graticule lines
LW_DATA = 1.0           # data lines

GRID_COLOR = "0.45"
LABEL_GREY = "0.35"     # secondary text (map grid labels)

# ------------------------------------------------------------------ output
OUT_DIR = Path(r"D:\PolarRESHackthon\Paper V3")


# ------------------------------------------------------------------ font
def _pick_font(candidates=("Arial", "Helvetica", "Nimbus Sans",
                           "Liberation Sans", "DejaVu Sans")):
    installed = {f.name for f in fontManager.ttflist}
    for name in candidates:
        if name in installed:
            return name
    return "DejaVu Sans"


FONT = _pick_font()


def apply():
    """Set the rcParams shared by all figures."""
    if FONT != "Arial":
        print(f"[wcd_style] Arial not found - using '{FONT}'. "
              f"Install Arial for the submitted version.")
    mpl.rcParams.update({
        # one sans-serif family everywhere, maths included
        "font.family": "sans-serif",
        "font.sans-serif": [FONT],
        "mathtext.fontset": "custom",
        "mathtext.rm": FONT,
        "mathtext.it": f"{FONT}:italic",
        "mathtext.bf": f"{FONT}:bold",
        "mathtext.cal": FONT, "mathtext.sf": FONT, "mathtext.tt": FONT,
        "axes.unicode_minus": True,
        # sizes
        "font.size": FS,
        "axes.labelsize": FS,
        "axes.titlesize": FS,
        "xtick.labelsize": FS,
        "ytick.labelsize": FS,
        "legend.fontsize": FS_SMALL,
        "legend.title_fontsize": FS_SMALL,
        "figure.titlesize": FS,
        # lines and ticks
        "axes.linewidth": LW_AXES,
        "lines.linewidth": LW_DATA,
        "grid.linewidth": LW_GRID,
        "grid.color": GRID_COLOR,
        "xtick.major.width": LW_AXES, "ytick.major.width": LW_AXES,
        "xtick.minor.width": LW_AXES * 0.75, "ytick.minor.width": LW_AXES * 0.75,
        "xtick.major.size": 3, "ytick.major.size": 3,
        "xtick.minor.size": 1.8, "ytick.minor.size": 1.8,
        "legend.frameon": False,
        # export: embedded TrueType fonts, editable text
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "pdf.compression": 6,
        "figure.dpi": 150,
        "savefig.dpi": 300,
    })


def panel_label(ax, label, x=0.0, y=1.0, **kw):
    """Copernicus-style panel label '(a)', top left, outside the axes."""
    ax.text(x, y, label, transform=ax.transAxes, fontsize=FS_PANEL,
            fontweight="bold", ha="left", va="bottom", **kw)


def save(fig, name, out_dir=OUT_DIR):
    """Save <name>.pdf (vector, fonts embedded) and <name>.png (300 dpi)."""
    out_dir = Path(out_dir)
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as err:
        print(f"[skipped] {out_dir}: {err}")
        return
    pdf = out_dir / f"{name}.pdf"
    fig.savefig(pdf)
    fig.savefig(out_dir / f"{name}.png", dpi=300)
    size_mb = pdf.stat().st_size / 1e6
    flag = "  <-- over the 2 MB limit!" if size_mb > 2 else ""
    w_cm = fig.get_figwidth() * 2.54
    print(f"[saved] {pdf}  ({size_mb:.2f} MB, {w_cm:.1f} cm wide){flag}")
