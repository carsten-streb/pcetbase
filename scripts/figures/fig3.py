"""Fig 3 (manuscript Fig 4) - audit: eq 18 residual histogram, sigma by solvent/class, eq 10
pKa-dependence panel (CR-2026-11-14-manuscript-figures F-2). The named case boxes (old panel e)
and the POM highlight in panel c were removed for the manuscript set r3
(CR-2026-12-08-figures-r3, board H181): the cases are in SI Table S1a."""
import statistics
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter
from figcommon import (load_rows, load_analysis, CLASS_COLORS, provenance, save, display_name,
                       is_bounded, off_ladder, PRINT_W, FS_TITLE, FS_TEXT)

def main():
    meta = {r["entry_id"]: r for r in load_rows()}
    # EP-02: rows with inequality bounds are excluded from all residual statistics
    ana_all = load_analysis()
    ana = [a for a in ana_all if not is_bounded(meta[a["entry_id"]]) and not off_ladder(meta[a["entry_id"]])]
    print(f"no-ladder rows excluded from the statistics (EP-09): "
          f"{', '.join(a['entry_id'] for a in ana_all if off_ladder(meta[a['entry_id']]))}")
    print(f"bounded rows excluded from the statistics: {sum(1 for a in ana_all if is_bounded(meta[a['entry_id']]))} "
          f"({', '.join(a['entry_id'] for a in ana_all if is_bounded(meta[a['entry_id']]))})")
    prim, revw = [], []
    for a in ana:
        if not a["eq18_residual_kcal"]: continue
        v = float(a["eq18_residual_kcal"])
        (prim if meta[a["entry_id"]]["doi"] else revw).append(v)

    # two rows of two panels; the case-box row (old panel e) is gone (CR-2026-12-08-figures-r3)
    fig = plt.figure(figsize=(PRINT_W, 5.9))
    gs = fig.add_gridspec(2, 2, hspace=0.62, wspace=0.42,
                          left=0.11, right=0.985, top=0.95, bottom=0.135)
    ax_a = fig.add_subplot(gs[0, 0]); ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0]); ax_d = fig.add_subplot(gs[1, 1])

    bins = [x / 10 for x in range(-12, 13)]
    ax_a.hist(revw, bins=bins, color="0.6", alpha=0.7, label=f"review-tabulated (n={len(revw)})")
    ax_a.hist(prim, bins=bins, color="#e34948", alpha=0.7, label=f"primary/recomputed (n={len(prim)})")
    ax_a.set_xlabel("eq 1 residual (kcal mol$^{-1}$)"); ax_a.set_ylabel("entries")
    ax_a.set_ylim(0, ax_a.get_ylim()[1] * 1.45)  # headroom: the 8 pt legend sits above the bars
    ax_a.legend(fontsize=FS_TEXT, frameon=False, loc="upper left", borderaxespad=0.3)
    ax_a.set_title("(a) closure residuals", fontsize=FS_TITLE, loc="left")

    by_solv = {}
    for a in ana:
        if a["eq18_residual_kcal"]:
            by_solv.setdefault(a["solvent"], []).append(float(a["eq18_residual_kcal"]))
    solvs = [s for s, v in sorted(by_solv.items(), key=lambda kv: -len(kv[1])) if len(v) >= 5]
    ax_b.bar(range(len(solvs)), [statistics.pstdev(by_solv[s]) for s in solvs], color="0.45")
    ax_b.set_xticks(range(len(solvs)), [display_name(s) for s in solvs], rotation=45, ha="right",
                    rotation_mode="anchor", fontsize=FS_TEXT)
    ax_b.set_ylabel("σ(eq 1 residual) (kcal mol$^{-1}$)"); ax_b.set_title("(b) by solvent (n ≥ 5)", fontsize=FS_TITLE, loc="left")

    by_cls = {}
    for a in ana:
        if a["eq18_residual_kcal"]:
            by_cls.setdefault(meta[a["entry_id"]]["_cls"], []).append(float(a["eq18_residual_kcal"]))
    clss = [c for c, v in sorted(by_cls.items(), key=lambda kv: -len(kv[1])) if len(v) >= 5]
    ax_c.bar(range(len(clss)), [statistics.pstdev(by_cls[c]) for c in clss],
             color="0.45")  # one colour for all classes (no POM highlight, CR-2026-12-08-figures-r3)
    ax_c.set_xticks(range(len(clss)), clss, rotation=45, ha="right", rotation_mode="anchor", fontsize=FS_TEXT)
    ax_c.set_ylabel("σ(eq 1 residual) (kcal mol$^{-1}$)"); ax_c.set_title("(c) by class", fontsize=FS_TITLE, loc="left")
    # ticks every 0.05 kcal/mol with 2 decimals, as panel b (H180 N3)
    ax_c.yaxis.set_major_locator(MultipleLocator(0.05)); ax_c.yaxis.set_major_formatter(FormatStrFormatter("%.2f"))

    # (d) eq 2 (Bordwell) residual vs pKa for TMH hyd/OCP rows: the 1.364 vs 1.37 factor
    # (selection computed from the data; expect n = 34 at the v1.5 tag)
    pts = []
    for a in ana:
        m = meta[a["entry_id"]]
        if m["class"] == "tmh" and m["method"] in ("hyd", "OCP") and a["eq10_residual_kcal"]:
            pka = m["pKa_b"] or m["pKa_a"]  # form-2 rows close through the oxidized diagonal
            if pka: pts.append((float(pka), float(a["eq10_residual_kcal"])))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ax_d.scatter(xs, ys, s=10, color=CLASS_COLORS["tmh"], alpha=0.85, lw=0)
    if xs:
        lo, hi = min(xs), max(xs)
        ax_d.plot([lo, hi], [0.006 * lo, 0.006 * hi], color="0.3", lw=0.9, ls="--")
    ax_d.axhline(0, color="0.8", lw=0.6)
    ax_d.set_xlabel("pK$_a$(XH)"); ax_d.set_ylabel("eq 2 residual (kcal mol$^{-1}$)")
    ax_d.text(0.03, 0.95, "line: 0.006·pK$_a$\n1.364 (hydricity) vs 1.37 (Bordwell) factor",
              transform=ax_d.transAxes, fontsize=FS_TEXT, va="top")
    ax_d.set_ylim(ax_d.get_ylim()[0], ax_d.get_ylim()[1] * 1.3)  # headroom for the 8 pt note
    # starts above the y-axis label so the 10 pt title ends inside the figure
    ax_d.set_title(f"(d) hyd/OCP pK$_a$ dependence (n = {len(pts)})", fontsize=FS_TITLE, loc="left", x=-0.17)
    mean_res = statistics.mean(ys) if ys else float("nan")
    dev = [abs(y - 0.006 * x) for x, y in pts]
    print(f"panel d: n = {len(pts)}, mean residual {mean_res:+.2f}, max |res - 0.006 pKa| = {max(dev):.3f}" if pts else "panel d empty")

    n18 = len(prim) + len(revw)
    all18 = prim + revw
    within01 = 100 * sum(1 for v in all18 if abs(v) <= 0.1) / n18
    within03 = 100 * sum(1 for v in all18 if abs(v) <= 0.3) / n18
    n10 = sum(1 for a in ana if a["eq10_residual_kcal"])
    print(f"eq18: n = {n18}, sigma = {statistics.pstdev(all18):.3f}, {within01:.1f}% within 0.1, {within03:.1f}% within 0.3; eq10 n = {n10}")

    provenance(fig, "scripts/figures/fig3.py")
    save(fig, "fig3")

if __name__ == "__main__":
    main()
