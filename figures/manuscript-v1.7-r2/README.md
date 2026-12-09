# Manuscript figures at body-text size (data: release v1.7)

Data basis: release v1.7 (tag v1.7 @ 9da7637, doi:10.5281/zenodo.24563718;
547 measurements / 531 couples). data/ and derived/ are unchanged since the tag. Rendered for
CR-2026-12-07-figure-fonts (board H177) with

    PCETBASE_FIG_FOOTER=0 PCETBASE_FIG_OUT=figures/manuscript-v1.7-r2 python scripts/figures/render_all.py

The PNG (600 dpi) and SVG files re-render byte for byte at merge commit 2d2e33e (since the r3
change, CR-2026-12-08-figures-r3, fig3.py and fig6.py render the r3 layout; see
`figures/manuscript-v1.7-r3/`). `figures/manuscript-v1.7/` and the
release figure set in `figures/` stay as they were.

Script names keep the old numbers: fig2.py = manuscript Fig 2, fig3.py = Fig 4,
fig6.py = Fig 5, fig4.py = Fig 6.

## Size and fonts

Every figure is drawn at its print width, 16.0 cm, so the font size in the script is the
printed size. Embed at 16.0 cm (scale 1.0). Panel titles 10 pt, axis labels 9 pt, ticks,
legends, annotations and data labels 8 pt. `python test_figures.py` checks that no visible text
is below 7.0 pt, the width is 16.0 cm and the height is at most 22.0 cm.

| File | Manuscript | Size | Text |
|---|---|---|---|
| fig2.png | Fig 2 | 16.0 cm × 14.2 cm | 8 pt to 10 pt |
| fig3.png | Fig 4 | 16.0 cm × 21.3 cm | 8 pt to 10 pt |
| fig6.png | Fig 5 | 16.0 cm × 21.6 cm | 8 pt to 10 pt |
| fig4.png | Fig 6 | 16.0 cm × 16.8 cm | 8 pt to 10 pt |

## What the scripts print (identical to `figures/manuscript-v1.7/`)

- Fig 2: no-ladder rows not drawn (EP-09): 2 (BDFE-0508, BDFE-0509); n = 159 (H2O), 225 (MeCN), 25 (DMSO).
- Fig 4: bounded rows excluded from the statistics: 5 (BDFE-0093, BDFE-0100, BDFE-0141,
  BDFE-0142, BDFE-0458); eq 1 (code eq 18): n = 540, σ = 0.101 kcal/mol, 91.9 % within
  0.1 kcal/mol, 98.3 % within 0.3 kcal/mol; eq 2 (code eq 10): n = 309; panel d: n = 34.
- Fig 5: panel b 14 multi-member couples, 30 points.
- Fig 6: brackets MeCN 24.7 to 34.3 kcal/mol and 90.9 to 103.3 kcal/mol; H2O 26.8 to
  49.0 kcal/mol.

Every data label, count and ID equals the v1.7 render. Tick labels differ where an axis changed
size (other tick spacing); no plotted value changed.

## Moved or dropped labels (for the captions)

- Fig 2: the figure title "PCETbase recommended BDFE ladders" is dropped (the caption carries
  it). No landmark label is dropped; "AscH⁻ (ascorbate)" is set on two lines. Rungs are drawn
  shorter to make room for the 8 pt labels.
- Fig 4: the four case boxes of panel e are one full-width column, same wording. Panels a and d
  have more headroom on the y axis so the legend and the note sit above the data.
- Fig 5: panels stacked, (a) above (b). Panel b names each couple as a y tick label (before:
  a label above each row). The discordant marker is a filled diamond between label and axis
  (CPL-0377, CPL-0454, CPL-0460, CPL-0464, CPL-0470; the panel title keeps "◆ = discordant").
  The H[PVW11O40]4− inset is larger; its y ticks are 65 and 70 kcal/mol. Rungs in panel a are
  drawn slightly shorter.
- Fig 6: the figure title is dropped; the caption must carry the bracket definition (windows
  ≥ 5 kcal/mol between well-characterized couples). Each panel header ("MeCN · 191 couples +
  34 effective pairs …") is now the panel title.
