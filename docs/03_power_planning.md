# 03. Power planning

**Lab 7-1 Power Planning, manual pp.48-57** | Script: [`scripts/02_power_plan.tcl`](../scripts/02_power_plan.tcl)

## Objective
Deliver VDD and VSS from the pads to every cell with low resistance: pad -> ring -> stripes -> follow-pin rails -> cell pins.

## Method and settings (from the command history)
| Structure | Layers | Settings | Result |
|---|---|---|---|
| Core ring | Metal5 top/bottom, Metal6 left/right | width 8, spacing 1, offset 1 | 8 wires, 8 Via56 |
| PLL block ring | Metal5 / Metal6 | same widths, `-around selected` | 4 wires, 6 Via56 |
| Stripes | Metal6 vertical | width 8, spacing 1, set-to-set 100, start/stop offset 100 | 14 wires, 152 vias |
| Follow-pin rails | Metal1 to Metal6 via stacks | `sroute -connect corePin`, layers 1-6 | 558 wires, 3,841 vias, 336 core ports, 168 follow-pin connections |
| Preplaced flop | - | `DTMF_INST/DIGIT_REG_INST/digit_out_reg_3` at (787.835, 679.915) | orientation changed R0 to MX |

Global net connect maps logical PG pins to physical nets: `VDD -> pin VDD`, `VSS -> pin VSS`. The checkpoint after this stage is `powerplaning1`.

![Chip power grid](../images/03_power_plan/chip_power_grid_overview.png)
*Ring, stripes and follow-pin rails over the standard-cell area.*

| Zoom | View |
|---|---|
| VDD/VSS stripe pairs | ![stripes](../images/03_power_plan/vdd_vss_stripe_pairs_zoom.png) |
| PLL block ring | ![pll ring](../images/03_power_plan/pll_block_ring_zoom.png) |

## Issues
- **IMPDB-1220 (20 shown):** one global-net-connect rule mapped net `VSS` to pin `VDD`. The error text says the polarity does not match. Fix: `globalNetConnect VSS -type pgpin -pin VSS -inst *`. Lesson: keep these rules in `power.tcl` and clear before re-applying.
- **IMPPP-531 (13) and IMPPP-570 (8):** vias not created or trimmed for enclosure rules near ring and macro edges. Check with connectivity and DRC (open item).
- **IMPFP-10137 / 9996:** `R0` is not legal for the row site, the tool placed the preplaced flop with `MX`.

Next: [04 Early rail analysis](04_early_rail_analysis.md)
