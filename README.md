# DTMF Receiver Physical Design in Cadence Innovus (TSMC 180 nm)

![Tool](https://img.shields.io/badge/Tool-Cadence%20Innovus%2025.11-blue)
![Node](https://img.shields.io/badge/Node-TSMC%20180%20nm%2C%206M-informational)
![Stage](https://img.shields.io/badge/Flow-Floorplan%20to%20Detail%20Route-success)
![Status](https://img.shields.io/badge/Status-Signoff%20items%20in%20progress-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

Netlist-to-routed-layout implementation of **DTMF_CHIP** (5,906 standard cells, 2 RAMs, 1 ROM, 1 PLL, 71 pad-ring instances) in **Cadence Innovus 25.11**: floorplan, power grid, static IR analysis, scan-aware placement, early global route, clock tree synthesis, hold fixing, shielded detail routing and physical verification. Every stage has a script, a measured result table, annotated screenshots and a write-up of what went wrong and why.

> Built on the Cadence *Innovus Block Implementation* training design (certification project). The design database and lab manual are Cadence material and are **not** included; see [NOTICE.md](NOTICE.md).

![Flow status](results/charts/flow_status.png)

## Highlights
- **Clock tree:** 546 sinks across 6 clock roots, 13 clock buffers, skew **41 ps / 117 ps** against a 169 ps target, no CTS violations.
- **Timing:** setup met at every stage after placement (+0.006 ns post-route); hold failures traced to a **2 ns source latency in the SDC**, not to the clock tree.
- **Routing:** 315.6 mm of wire, 41,699 vias with 60.4% multi-cut, a VDD-shielded critical net (70.8% coverage), 0.33% global overflow.
- **Engineering findings:** found that a setup-only optimisation most likely removed the 409 hold buffers just inserted; found that early rail analysis covered only 4 of 5,910 instances.
- **Reproducible:** 11 Tcl stage scripts taken from the real command history, CSV result tables and Python tools that regenerate the charts and log summaries.

## Results at a glance
| Area | Result |
|---|---|
| Die / core | 1511.96 x 1512.12 um / 841.68 x 841.68 um |
| Placement | 5,536 cells placed, density 48.6%, setup WNS -2.58 -> +0.008 ns in `place_opt` |
| Early global route | overflow 0.08% H / 0.07% V, 301.9 mm estimated wire |
| Clock | skew 0.041 ns (vclk1), 0.117 ns (vclk2); insertion delay 0.25 to 0.49 ns |
| Post-route timing | setup +0.006 ns, hold -0.028 ns on 13 paths (from -1.987 ns on 72) |
| IR drop (early, partial) | worst 47 mV (5.2%) on a 0.9 V rail, 0 violations |
| Open items | 6 Metal2 shorts, 36 antenna violations, 13 hold paths |

![Slack through the flow](results/charts/wns_by_stage.png)

## Stage-by-stage walkthrough
| # | Stage | What it shows | Write-up | Script |
|---|---|---|---|---|
| 1 | Import and setup | MMMC views, library handling, 1,017 warnings explained | [docs/01](docs/01_import_and_setup.md) | [00](scripts/00_import_design.tcl) |
| 2 | Floorplan | Core sizing, macro placement, halos, blockages, netlist checks | [docs/02](docs/02_floorplan.md) | [01](scripts/01_floorplan.tcl) |
| 3 | Power planning | Rings, block ring, M6 stripes, follow-pin rails, a debugged PG-mapping error | [docs/03](docs/03_power_planning.md) | [02](scripts/02_power_plan.tcl) |
| 4 | Early rail analysis | Static IR drop map, honest coverage caveat | [docs/04](docs/04_early_rail_analysis.md) | [03](scripts/03_early_rail_analysis.tcl) |
| 5 | Placement | `place_opt_design`, scan chain reordering | [docs/05](docs/05_placement.md) | [04](scripts/04_placement.tcl) |
| 6 | Early global route | Congestion, overflow, wire length by layer | [docs/06](docs/06_early_global_route.md) | [05](scripts/05_early_global_route.tcl) |
| 7 | RC extraction and pre-CTS STA | Setup and hold with ideal clocks, 72 hold failures before CTS | [docs/07](docs/07_rc_extraction_and_prects_timing.md) | [06](scripts/06_extract_and_timing.tcl) |
| 8 | Clock tree synthesis | Skew groups, insertion delay, buffer usage | [docs/08](docs/08_clock_tree_synthesis.md) | [07](scripts/07_cts.tcl) |
| 9 | Post-CTS hold fixing | Root-cause analysis of the hold violations | [docs/09](docs/09_post_cts_timing_and_hold.md) | [08](scripts/08_post_cts_timing_and_hold.tcl) |
| 10 | Detail routing | Shielding, NanoRoute passes, OCV/SI post-route optimisation | [docs/10](docs/10_detail_routing.md) | [09](scripts/09_detail_route.tcl) |
| 11 | Physical verification | DRC, connectivity, geometry loop, influence rule (course test design) | [docs/11](docs/11_physical_verification.md) | [10](scripts/10_verify.tcl) |

Summary pages: [project overview](docs/00_project_overview.md) | [QoR across the flow](docs/12_qor_summary.md) | [lessons and debug log](docs/13_lessons_and_debug_log.md) | [roadmap](docs/14_roadmap.md)

| Placement | Clock tree | IR drop map |
|---|---|---|
| ![placement](images/05_placement/placement_cells_and_macros.png) | ![ctd](images/08_cts/clock_tree_debugger_skew_groups.png) | ![ir](images/04_rail_analysis/ir_drop_map_linear.png) |

## Engineering findings worth reading
1. **The hold problem is an SDC effect.** 72 hold paths fail by about 2 ns with ideal clocks, before CTS. They launch on `vclk2` and capture on `vclk1`, which has a 2 ns source latency. [docs/09](docs/09_post_cts_timing_and_hold.md)
2. **A setup-only pass appears to have undone the hold fix.** Density fell from 52.13% to 48.85% after `optDesign -postCTS -setup`, and the post-route check later found -0.211 ns on 139 paths. [docs/09](docs/09_post_cts_timing_and_hold.md)
3. **A passing number can hide thin coverage.** The 47 mV IR drop matched 4 of 5,910 instances. [docs/04](docs/04_early_rail_analysis.md)
4. **A report cap is not a count.** `verify_drc` stopped at exactly 1,000 violations. [docs/11](docs/11_physical_verification.md)

## Repository layout
```
docs/        stage write-ups (00-14)
scripts/     Tcl stage scripts reconstructed from the Innovus command history
results/     CSV and JSON tables, charts (results/charts)
reports/     curated tool reports: timing, CTS, rail analysis, routing, verification
images/      annotated screenshots by stage
logs/        message-ID counts per session (regenerate with tools/parse_messages.py)
tools/       make_charts.py, parse_messages.py, summarize_timing.py
```

## Reproducing
The design inputs (netlist, LEF, Liberty, SDC, floorplan files) belong to the Cadence training material and are not in this repository. With the lab environment in place, run the stage scripts in order from `FPR/work`:
```tcl
source scripts/00_import_design.tcl
source scripts/01_floorplan.tcl
# ... through scripts/09_detail_route.tcl
```
Post-processing needs only Python 3 with matplotlib:
```bash
python tools/make_charts.py
python tools/summarize_timing.py reports/timing/*.summary.rpt
```

## Status and next steps
Hold, DRC and antenna are the open items; the four-week plan to close them is in [docs/14_roadmap.md](docs/14_roadmap.md). Physical verification so far ran on the course's `tdsp_core` test design; running it on this route is part of the plan.

## Skills demonstrated
Floorplanning and macro placement, power grid design, static IR analysis, scan-aware placement, congestion analysis, MMMC static timing (setup/hold, OCV, SI), CTS analysis, hold closure, NanoRoute with shielding and NDRs, DRC and connectivity debugging, Tcl scripting, Python post-processing, technical writing.

## Author
**Gyan** - VLSI Design and Technology, targeting physical design and digital implementation roles.
[LinkedIn](https://www.linkedin.com/in/your-profile) | [Email](mailto:you@example.com)
