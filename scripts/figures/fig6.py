"""Fig 6 (manuscript Fig 5) - dumbbell of every multi-member couple at the data tag
(CR-2026-11-14-manuscript-figures F-4): x = BDFE - recommended, marker by method,
open marker = sim-pKa, diamond left of the axis = discordant couple.
Manuscript set r3 (CR-2026-12-08-figures-r3, board H181): the POM region panel (old panel a)
with its H[PVW11O40]4- inset and the in-figure title are removed; the caption carries the title."""
import csv, os
import matplotlib.pyplot as plt
from figcommon import (ROOT, load_rows, CLASS_COLORS, provenance, save, display_name,
                       PRINT_W, FS_TEXT)

def main():
    # one panel, the couple names as y tick labels need the wide left margin
    fig = plt.figure(figsize=(PRINT_W, 4.6))
    axb = fig.add_subplot(fig.add_gridspec(1, 1, left=0.37, right=0.985, top=0.985, bottom=0.115)[0])
    # (b) F-4: one row per multi-member couple (computed, no hard-coded IDs)
    with open(os.path.join(ROOT, "data", "couples.csv"), newline="", encoding="utf-8") as f:
        cmeta = {c["couple_id"]: c for c in csv.DictReader(f)}
    from collections import defaultdict
    g = defaultdict(list)
    for r in load_rows():
        if r["_bdfe"] is not None and r["couple_id"]:
            g[r["couple_id"]].append(r)
    multi = {cid: ms for cid, ms in g.items() if len(ms) > 1}
    npts = sum(len(ms) for ms in multi.values())
    print(f"panel b: {len(multi)} multi-member couples, {npts} points")
    order = sorted(multi.items(), key=lambda kv: (kv[1][0]["_cls"] != "pom", min(m["_bdfe"] for m in kv[1])))
    # equil = hexagon, so the discordant diamond left of the axis has no marker twin (H180 N5)
    MK = {"sq": "o", "hyd": "s", "OCP": "^", "equil": "h", "hess": "v", "": "."}
    ylabels = []
    for yi, (cid, ms) in enumerate(order):
        rec = next((m for m in ms if m["_rec"]), ms[0])
        col = "0.45" if ms[0]["_cls"] == "pom" else CLASS_COLORS.get(ms[0]["_cls"], "0.2")
        dx = [m["_bdfe"] - rec["_bdfe"] for m in ms]
        axb.plot([min(dx), max(dx)], [yi, yi], color=col, lw=0.7, alpha=0.6, zorder=1)
        for m in ms:
            x = m["_bdfe"] - rec["_bdfe"]
            open_mk = "sim-pKa" in m["flags"]
            err = float(m["sigma_BDFE"]) if m["sigma_BDFE"] else None
            axb.errorbar(x, yi, xerr=err, fmt=MK.get(m["method"], "."), ms=4,
                         mfc="white" if open_mk else col, mec=col, color=col,
                         elinewidth=0.6, capsize=1.5, zorder=2)
        # TRIOL substituent as one superscript without a nested subscript, so no
        # second-level script (about 3.9 pt) remains in the label (H180 N2)
        name = display_name(ms[0]["compound"]).replace("^{\\mathrm{NO_{2}}}", "^{\\mathrm{NO2}}")
        # couple name as the y tick label (8 pt); a discordant couple gets a diamond marker
        # between label and axis (inside a mathtext label the ◆ glyph has no fallback)
        if cmeta.get(cid, {}).get("discordant") == "1":
            axb.plot([-0.022], [yi], marker="D", ms=3.5, color="0.25", ls="",
                     transform=axb.get_yaxis_transform(), clip_on=False)
        ylabels.append(f"{name} · {cid}")
    axb.axvline(0, color="0.8", lw=0.7, zorder=0)
    axb.set_yticks(range(len(order)), ylabels, fontsize=FS_TEXT)
    axb.tick_params(axis="y", length=0, pad=12)
    axb.grid(axis="y", color="0.92", lw=0.5, zorder=0)
    axb.set_xlabel("BDFE − recommended (kcal mol$^{-1}$)")
    axb.set_ylim(-2.2, len(order) - 0.4)
    hs = [plt.Line2D([], [], marker=MK[m], ls="", mec="0.2", mfc="0.2", ms=4, label=m) for m in ("sq", "hyd", "OCP", "equil")]
    hs.append(plt.Line2D([], [], marker="o", ls="", mec="0.2", mfc="white", ms=4, label="sim-pKa"))
    axb.legend(handles=hs, fontsize=FS_TEXT, frameon=False, loc="lower center", ncol=5,
               handletextpad=0.3, columnspacing=1.2)
    provenance(fig, "scripts/figures/fig6.py")
    save(fig, "fig6")

if __name__ == "__main__":
    main()
