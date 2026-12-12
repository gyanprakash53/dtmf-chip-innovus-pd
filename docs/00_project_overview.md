# 00. Project overview

## What this project is
A physical-design implementation of **DTMF_CHIP**, a dual-tone multi-frequency (telephone keypad) receiver with 2 RAMs, a ROM, a PLL and a 71-instance pad ring, taken from a gate-level netlist through floorplan, power planning, placement, clock tree synthesis and detail routing in **Cadence Innovus 25.11** on a **TSMC 180 nm, 6-metal** process. The work follows the Cadence *Innovus Block Implementation* lab (v26.1). The design files and the lab manual are Cadence training material and are not redistributed here; this repository holds my scripts, measurements, screenshots and engineering notes.

## Design at a glance
| Item | Value |
|---|---|
| Top cell | DTMF_CHIP |
| Standard cells / macros / IO instances | 5,906 / 4 (2 RAM, 1 ROM, 1 PLL) / 71 |
| Nets / primary I/O | 6,467 / 57 (28 in, 29 out) |
| Sequential cells / scan | 178 flop types, 540 scan bits in 2 chains |
| Die | 1511.96 x 1512.12 um (2000 DBU per um) |
| Core | 841.68 x 841.68 um (708,423 um^2), rows of site `tsm3site` |
| Area split (pre-placement) | std cells 133,841 um^2, macros 293,649 um^2, IO pads 850,700 um^2 |
| Clocks | `vclk1` 7 ns, `vclk2` 14 ns, uncertainty 0.25 ns |
| Analysis views | `dtmf_view_setup` (slow libs) and `dtmf_view_hold` (fast libs), one RC corner at 25 C |

## Constraints that shape every result
- `vclk1` is generated from `TEST_CONTROL_INST/i_150/Y` and carries a **2 ns source latency** in the SDC; `vclk2` has none.
- All paths launched from `vclk1` are false paths, so only `vclk2 -> vclk1` crossings are timed. This is the root of the large hold violations (see [09](09_post_cts_timing_and_hold.md)).
- Inputs have a 5 ns input delay against the 7 ns clock, which makes the 9 I/O paths the tightest setup group.
- `set_max_fanout 15` is applied globally.

## Flow and status
![Flow status](../results/charts/flow_status.png)

| # | Stage | Lab (manual pp.) | Doc | Status |
|---|---|---|---|---|
| 1 | Import and setup | 5-1 (11-22) | [01](01_import_and_setup.md) | Done |
| 2 | Floorplan | 5-2..5-7, 7-1 (23-47) | [02](02_floorplan.md) | Done |
| 3 | Power plan | 7-1 (48-57) | [03](03_power_planning.md) | Done |
| 4 | Early rail analysis | 7-1 (58-69) | [04](04_early_rail_analysis.md) | Done, needs rerun on placed design |
| 5 | Placement | 10-1 (74-80) | [05](05_placement.md) | Done |
| 6 | Early global route | 10-2 (81-88) | [06](06_early_global_route.md) | Done |
| 7 | RC extraction and pre-CTS timing | 12-1, 12-2 (91-96) | [07](07_rc_extraction_and_prects_timing.md) | Done |
| 8 | Clock tree synthesis | 14-1 (99-110) | [08](08_clock_tree_synthesis.md) | Done |
| 9 | Post-CTS timing and hold | 14-1 (109-110) | [09](09_post_cts_timing_and_hold.md) | Done, hold not clean |
| 10 | Detail routing | 15-1 (114-122) | [10](10_detail_routing.md) | Done, 6 DRC and 36 antenna open |
| 11 | Physical verification | 18-1 (147-154) | [11](11_physical_verification.md) | Exercises done on a test design |

## Tools
Cadence Innovus 25.11-s102_1 (Voltus-based rail analysis and Quantus-based extraction inside the tool), Linux, Tcl, Python 3 for post-processing (`tools/`).
