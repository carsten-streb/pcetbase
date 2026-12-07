"""Font-size and size check for the manuscript figures (CR-2026-12-07-figure-fonts, spec 7).

Renders fig2/fig3/fig4/fig6 in memory (nothing written), then for each figure checks:
  - drawn at the 16.0 cm print width (so script size = printed size),
  - height <= 22.0 cm,
  - every visible, non-empty Text artist inside the figure is >= 7.0 pt at 16.0 cm
    (tick labels, legend entries, annotations, inset text included).
Exit 1 on any failure. Run: python test_figures.py (needs matplotlib).
"""
import contextlib, importlib, io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "scripts", "figures"))
os.environ.setdefault("PCETBASE_FIG_FOOTER", "0")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.text import Text
import figcommon

CM = 2.54
failures, seen = [], {}

def check(fig, name):
    fig.canvas.draw()
    w, h = fig.get_size_inches()
    W, H = fig.canvas.get_width_height()
    if abs(w * CM - 16.0) > 0.01:
        failures.append(f"{name}: width {w * CM:.2f} cm, expected 16.0 cm")
    if h * CM > 22.0 + 1e-6:
        failures.append(f"{name}: height {h * CM:.2f} cm > 22.0 cm")
    scale = (16.0 / CM) / w
    sizes = []
    for t in fig.findobj(Text):
        if not t.get_visible() or not t.get_text().strip():
            continue
        bb = t.get_window_extent()
        if bb.x1 < 0 or bb.y1 < 0 or bb.x0 > W or bb.y0 > H:
            continue  # off-canvas (unused tick labels)
        pt = t.get_fontsize() * scale
        sizes.append(pt)
        if pt < figcommon.MIN_PT - 1e-9:
            failures.append(f"{name}: {pt:.2f} pt < {figcommon.MIN_PT} pt: {t.get_text()[:60]!r}")
    seen[name] = (w * CM, h * CM, len(sizes), min(sizes), max(sizes))
    plt.close(fig)

figcommon.SAVE_HOOK = check
for mod in ("fig2", "fig3", "fig4", "fig6"):
    with contextlib.redirect_stdout(io.StringIO()):
        importlib.import_module(mod).main()

for name, (w, h, n, lo, hi) in seen.items():
    print(f"{name}: {w:.1f} cm x {h:.1f} cm, {n} texts, {lo:.1f} pt to {hi:.1f} pt")
if len(seen) != 4:
    failures.append(f"expected 4 figures, saw {sorted(seen)}")
if failures:
    print("\n".join("FAIL " + f for f in failures))
    sys.exit(1)
print("all 4 figures: 16.0 cm wide, <= 22.0 cm tall, no text below %.1f pt" % figcommon.MIN_PT)
