"""Fig 2 - ladder overview: H2O / MeCN / DMSO panels, recommended couples only."""
import matplotlib.pyplot as plt
from figcommon import (load_rows, recommended_per_couple, CLASS_COLORS, CLASS_LABELS,
                       provenance, save, display_name, bdfe_bound, off_ladder,
                       PRINT_W, FS_TITLE, FS_LABEL, FS_TEXT)

LANDMARK_KEYS = ["TEMPOH", "AscH- (ascorbate)", "hydroperoxyl", "toluene",
                 "[HPVW11O40]4- (1st", "{TiOH} Keggin POT, shell O-H (1st", "phenol ("]
DGH = {"H2O": 52.8, "MeCN": 52.0, "DMSO": 53.4}  # eq 18 secondary axis (Agarwal T1)

def landmarks(sub):
    """One labeled entry per keyword per panel, preferring the starred row."""
    out = []
    for key in LANDMARK_KEYS:
        hits = [r for r in sub if key.lower() in r["compound"].lower()]
        if hits:
            out.append(sorted(hits, key=lambda r: not r["_rec"])[0])
    return out

def main():
    rows = recommended_per_couple(load_rows())
    nl = [r["entry_id"] for r in rows if off_ladder(r)]
    print(f"no-ladder rows not drawn (EP-09): {len(nl)} ({', '.join(nl)})")
    rows = [r for r in rows if not off_ladder(r)]
    fig, axes = plt.subplots(1, 3, figsize=(PRINT_W, 5.6), sharey=True)
    for ax, sv in zip(axes, ["H2O", "MeCN", "DMSO"]):
        sub = [r for r in rows if r["solvent"] == sv]
        for r in sub:
            pairish = ("ox-base" in r["flags"]) or ("red-acid" in r["flags"]) or r["_cls"] == "pair"
            ax.hlines(r["_bdfe"], 0.15, 0.50, colors=CLASS_COLORS.get(r["_cls"], "0.3"),
                      lw=1.0, linestyles="dashed" if pairish else "solid", alpha=0.85)
            bop = bdfe_bound(r)
            if bop:  # EP-02: a bounded BDFE carries its operator at the left end of the rung
                ax.text(0.13, r["_bdfe"], bop, fontsize=FS_TEXT, ha="right", va="center",
                        color=CLASS_COLORS.get(r["_cls"], "0.3"))
        marked = sorted(landmarks(sub), key=lambda r: r["_bdfe"])
        ylab = None
        for r in marked:
            y = r["_bdfe"]
            ylab = y if ylab is None else max(y, ylab + 5.0)  # min label spacing at 8 pt
            # full label kept; a parenthetical goes to a second line so it fits at 8 pt
            lab = display_name(r["compound"], 22).replace(" (", "\n(", 1)
            ax.annotate(lab, xy=(0.52, y), xytext=(0.56, ylab),
                        fontsize=FS_TEXT, va="center", ha="left", color="0.2",
                        arrowprops=dict(arrowstyle="-", lw=0.4, color="0.55"))
        ax.set_xlim(0, 1.45); ax.set_xticks([])
        ax.set_title(display_name(sv), fontsize=FS_TITLE)
        ax.text(0.04, 0.02, f"n = {len(sub)}", transform=ax.transAxes, fontsize=FS_TEXT, color="0.35")
        if sv in DGH:
            sec = ax.secondary_yaxis("right",
                functions=(lambda b, d=DGH[sv]: (b - d) / 23.06,
                           lambda e, d=DGH[sv]: 23.06 * e + d))
            sec.tick_params(labelsize=FS_TEXT)
            if sv == "DMSO": sec.set_ylabel("E° (V vs H₂)", fontsize=FS_LABEL)
    axes[0].set_ylim(15, 115)
    axes[0].set_ylabel("BDFE (kcal mol$^{-1}$)")
    handles = [plt.Line2D([], [], color=c, lw=2, label=CLASS_LABELS[k])
               for k, c in CLASS_COLORS.items()]
    fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=FS_TEXT, frameon=False,
               bbox_to_anchor=(0.5, 0.005), handlelength=1.5, columnspacing=1.2)
    # no suptitle: the caption carries the title (CR-2026-12-07-figure-fonts, spec 2)
    fig.tight_layout(rect=(0, 0.17, 1, 1), w_pad=0.6)
    provenance(fig, "scripts/figures/fig2.py")
    save(fig, "fig2")

if __name__ == "__main__":
    main()
