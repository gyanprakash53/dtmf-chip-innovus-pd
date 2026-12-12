# 02. Floorplan

**Labs 5-2 to 5-7 and 7-1 Floorplanning, manual pp.23-47** | Script: [`scripts/01_floorplan.tcl`](../scripts/01_floorplan.tcl)

## Objective
Define the die, core, rows, macro positions and blockages so that placement, power and routing have a sound base.

## Method
1. **Core sizing (p.30).** `floorPlan -site tsm3site -r 0.990 0.7026 100 100 100 100`: aspect ratio 0.99, 70.26% utilisation, 100 um core-to-IO margins. This gave a 786.72 x 771.12 um core in the working session.
2. **Macro moves (pp.25-27, 37-43).** Interactive rotate and flip of the RAMs (`flipOrRotateObject -rotate R90`, `-flip MX`), module-guide moves and a relative floorplan for the ROM (`create_relative_floorplan ... -horizontal_edge_separate {1 -40 1} -vertical_edge_separate {0 -10 0}`).
3. **Provided macro placement (p.44).** `loadFPlan dtmf_blocks.fp` places the 4 macros: RAM_256x16 and RAM_128x16 at the top, PLL bottom-left, ROM bottom-right.
4. **Halo and blockages (pp.44-47).** `addHaloToBlock {30 30 30 30}` on the PLL, 3 routing blockages with `createRouteBlk`, then `saveFPlan dtmf_fp.fp`.
5. **Netlist check (p.34).** `checkDesign -netlist`.

## Results
| Item | Value |
|---|---|
| Die | 1511.96 x 1512.12 um |
| IO box | (235.00, 235.00) to (1276.96, 1277.12) um |
| Core box (final floorplan files) | (335.28, 335.44) to (1176.96, 1177.12) um = 841.68 x 841.68 um, 708,423 um^2 |
| Macro area | 293,649 um^2, about 41% of the core |
| Std-cell area before placement | 133,841 um^2 |
| Core utilisation (std + macros) | about 60% (derived) |
| PLL halo | 30 um on all sides |
| Routing blockages | 3 |

### `checkDesign -netlist`
| Finding | Value |
|---|---|
| Output floating nets | 192 |
| Dont-use cells | 4 macros (pllclk, ram_128x16A, ram_256x16A, rom_512x16A) |
| High-fanout nets | 3 (largest has 541 pins) |
| RAM control pins without a tie-low net | 4 (WEN, CEN on two RAMs), IMPDB-2136 |

![Macros with halos](../images/03_power_plan/macros_halos_rings_stripes.png)
*Placed macros with halos (pink) and the power structures built in the next stage.*

## Notes
- `IMPFP-10191` ("block not completely inside the core") appears when the core is resized while macros keep old coordinates. Reloading `dtmf_blocks.fp` fixed it.
- The macros split the standard-cell area into narrow channels, which is where congestion later appeared ([10](10_detail_routing.md)).
- Four more hard placement blockages were created after `dtmf_fp.fp` was saved; they are in the session history but not in the saved floorplan.

Next: [03 Power planning](03_power_planning.md)
