# Manuscript figures r3: Figs 4 and 5 without the POM focus and the case panel (data: release v1.7)

Data basis: release v1.7 (tag v1.7 @ 9da7637, doi:10.5281/zenodo.24563718;
547 measurements / 531 couples). data/ and derived/ are unchanged since the tag. Rendered for
CR-2026-12-08-figures-r3 (board H181) with

    PCETBASE_FIG_FOOTER=0 PCETBASE_FIG_OUT=figures/manuscript-v1.7-r3 python scripts/figures/render_all.py

The PNG (600 dpi) and SVG files re-render byte for byte. `figures/manuscript-v1.7-r2/`,
`figures/manuscript-v1.7/` and the release figure set in `figures/` stay as they were.

Script names keep the old numbers: fig2.py = manuscript Fig 2, fig3.py = Fig 4,
fig6.py = Fig 5, fig4.py = Fig 6.

## Size and fonts

Every figure is drawn at its print width, 16.0 cm. Embed at 16.0 cm (scale 1.0). Panel titles
10 pt, axis labels 9 pt, ticks, legends, annotations and data labels 8 pt. `python test_figures.py`
checks that no visible text is below 7.0 pt, the width is 16.0 cm and the height is at most
22.0 cm.

| File | Manuscript | Size | Against r2 |
|---|---|---|---|
| fig2.png | Fig 2 | 16.0 cm × 14.2 cm | byte-identical |
| fig3.png | Fig 4 | 16.0 cm × 15.0 cm | panel e removed; panel c one colour |
| fig6.png | Fig 5 | 16.0 cm × 11.7 cm | panel b only |
| fig4.png | Fig 6 | 16.0 cm × 16.8 cm | byte-identical |

## What the scripts print (identical to r2)

- Fig 2: no-ladder rows not drawn (EP-09): 2 (BDFE-0508, BDFE-0509).
- Fig 4: bounded rows excluded from the statistics: 5 (BDFE-0093, BDFE-0100, BDFE-0141,
  BDFE-0142, BDFE-0458); eq 1 (code eq 18): n = 540, σ = 0.101 kcal/mol, 91.9 % within
  0.1 kcal/mol, 98.3 % within 0.3 kcal/mol; eq 2 (code eq 10): n = 309; panel d: n = 34.
- Fig 5: 14 multi-member couples, 30 points.
- Fig 6: brackets MeCN 24.7 to 34.3 kcal/mol and 90.9 to 103.3 kcal/mol; H2O 26.8 to
  49.0 kcal/mol.

Every data label, count and ID in the kept panels equals r2 (text strings of the SVGs compared).

## What changed against r2 (for the captions)

- Fig 4 (fig3.py): panel e (named audit cases 1, 3, 5, 6b) removed; the cases are in SI
  Table S1a. Panel c: all classes in one grey (no POM highlight); title "(c) by class".
  Panel c y ticks every 0.05 kcal/mol with 2 decimals, as panel b (H180 N3). Panel d y ticks
  now 0.0 to 0.4 kcal/mol at one decimal (shorter panel, 4.7 cm instead of 5.2 cm, so matplotlib
  picks a wider tick spacing; no plotted value changed). Panel d therefore shows 1 decimal and
  panels b and c show 2. Panels a to d keep their letters.
- Fig 5 (fig6.py): only the former panel b (multi-member couples). Removed: panel a (POM
  region, MeCN), the H[PVW11O40]4− inset and the in-figure title "(b) multi-member couples
  (n = 14; grey = POM, ◆ = discordant)"; the caption carries it. No panel letter. Kept: couple
  names with record IDs as y tick labels, grey rows = polyoxometalates, open markers =
  simulation-fitted pKa, filled diamond left of the axis = discordant couple (CPL-0377,
  CPL-0454, CPL-0460, CPL-0464, CPL-0470, as flagged at v1.7).
- Fig 5 marker: "equil" is now a hexagon (was a diamond), so the discordant diamond has no
  twin in the legend (H180 N5). One couple uses equil (CPL-0396).
- Fig 5 labels: the TRIOL substituent is one superscript "NO2" without a nested subscript, so
  no second-level script (about 3.9 pt) remains (H180 N2). First-level sub- and superscripts
  in formulas print at 0.7 × 8 pt = 5.6 pt, as in r2.

## Reproducing r2

From this change on, fig3.py and fig6.py render the r3 layout. To re-render the r2 set,
check out merge commit 2d2e33e.
