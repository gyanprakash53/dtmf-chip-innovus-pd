# DTMF Receiver Physical Design in Cadence Innovus (TSMC 180 nm)

![Tool](https://img.shields.io/badge/Tool-Cadence%20Innovus%2025.11-blue)
![Node](https://img.shields.io/badge/Node-TSMC%20180%20nm%2C%206%20metals-informational)
![Flow](https://img.shields.io/badge/Flow-Netlist%20to%20Routed%20Layout-success)
![Scripting](https://img.shields.io/badge/Scripting-Tcl%20%7C%20Python-yellow)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A complete physical-design implementation of a **DTMF (dual-tone multi-frequency) receiver** with memories, a PLL and a pad ring, carried from a gate-level netlist to a routed layout in **Cadence Innovus**: floorplan, power grid, rail analysis, placement, clock tree synthesis, hold closure, shielded detail routing and physical verification. Each stage has a Tcl script, measured results, a screenshot from the tool and an engineering write-up.

![Flow](results/charts/flow_overview.png)

---

## 1. Design description

DTMF_CHIP decodes the two-tone signals used by telephone keypads. The core is a 32-bit signal-processing datapath with its own memories, a serial (SPI) interface, a digit register, test-control logic with scan, and an on-chip PLL, surrounded by a 71-instance pad ring. The project is based on the Cadence *Innovus Block Implementation* training design.

![Block diagram](results/charts/design_block_diagram.png)

| Parameter | Value |
|---|---|
| Top cell | DTMF_CHIP (core: DTMF_INST / dtmf_recvr_core) |
| Technology | TSMC 180 nm, 6 metal layers, site `tsm3site`, 2000 DBU per um |
| Tool and version | Cadence Innovus 25.11-s102_1 |
| Standard cells | 5,906 (266 combinational, 178 sequential, 18 tri-state types) |
| Hard macros | 4: RAM 256x16, RAM 128x16, ROM 512x16, PLL |
| IO instances / ports | 71 pad-ring instances / 57 primary ports (28 in, 29 out) |
| Nets | 6,467 |
| Cell area (pre-placement) | std cells 133,841 um^2, macros 293,649 um^2, IO pads 850,700 um^2 |
| Die / core | 1511.96 x 1512.12 um / 841.68 x 841.68 um (708,423 um^2) |
| Clocks | vclk1 at 7 ns and vclk2 at 14 ns, 0.25 ns uncertainty, 546 sinks |
| Test | 2 scan chains, 540 scan flops |
| Timing views | setup (slow libraries) and hold (fast libraries), one RC corner at 25 C |
| Constraints of note | 5 ns input delays, 2 ns source latency on vclk1, max fanout 15, 9 timing exceptions |

---

## 2. Key results

| Category | Result |
|---|---|
| Clock tree | 546 sinks, 6 clock roots, 13 clock buffers, skew **41 ps** (vclk1) and **117 ps** (vclk2) against a 169 ps target |
| Clock latency | insertion delay 0.25 to 0.49 ns, tree depth 4 |
| Placement | 5,536 cells placed at 48.6% density, setup WNS improved from -2.58 ns to +0.008 ns in one optimisation run |
| Congestion | early global route overflow 0.08% H and 0.07% V, 301.9 mm estimated wire |
| Setup timing | positive at every stage after placement, **+0.006 ns** after routing |
| Hold timing | WNS improved from **-1.987 ns (72 paths)** to **-0.028 ns (13 paths)** after hold fixing and post-route optimisation |
| Routing | 315.6 mm of wire, 41,699 vias with **60.4% multi-cut**, DRC violations reduced from 22 to 6 during detail routing |
| Signal integrity | critical net `read_data` shielded with VDD on both sides (70.8% coverage), post-route analysis with on-chip variation and SI |
| Power grid | worst static IR drop 47 mV (5.2% of 0.9 V), no IR or EM violations, 30 pad voltage sources |
| Automation | 11 Tcl stage scripts, 3 Python tools, CSV result tables and 7 generated charts |

![Slack by stage](results/charts/wns_by_stage.png)

---

## 3. Implementation, step by step

### Step 1: Design import and setup
Loaded the netlist, LEF, 12 Liberty libraries, SDC and a multi-mode multi-corner view file, creating separate setup and hold analysis views. The import finished with zero errors, and each class of library warning was reviewed and explained.

![Design browser](images/01_import/design_browser_hierarchy.png)

Key figures: 985 modules, 5,910 leaf cells (5,906 standard cells and 4 macros) | [write-up](docs/01_import_and_setup.md) | [script](scripts/00_import_design.tcl)

### Step 2: Floorplan
Sized the core from aspect ratio and utilisation targets with 100 um core-to-IO margins, placed the RAMs, ROM and PLL, added a 30 um halo around the PLL and routing blockages, and ran netlist checks for floating nets, fanout and tie connections.

![Floorplan](images/03_power_plan/macros_halos_rings_stripes.png)

Key figures: 841.68 x 841.68 um core, macros take about 41% of the core | [write-up](docs/02_floorplan.md) | [script](scripts/01_floorplan.tcl)

### Step 3: Power planning
Built the power-delivery hierarchy: Metal5/Metal6 core ring, a block ring around the PLL, Metal6 vertical stripes every 100 um, and Metal1 follow-pin rails connected through via stacks. Global net connections map logical power pins to the VDD and VSS nets.

![Power grid](images/03_power_plan/chip_power_grid_overview.png)

Key figures: 8 + 4 ring wires, 14 stripes, 558 rail wires, 3,841 vias, 336 core ports connected | [write-up](docs/03_power_planning.md) | [script](scripts/02_power_plan.tcl)

### Step 4: Early rail analysis
Ran static power analysis and rail analysis with 30 pad voltage sources against a 0.81 V threshold, then plotted the IR-drop map to locate the weakest part of the grid.

![IR drop](images/04_rail_analysis/ir_drop_map_linear.png)

Key figures: worst IR drop 47 mV (5.2%), average 21 mV, no violations | [write-up](docs/04_early_rail_analysis.md) | [script](scripts/03_early_rail_analysis.tcl)

### Step 5: Placement
Placed the standard cells with timing-driven `place_opt_design`, which combines global placement, buffering, sizing, area reclaim and legalisation, and reordered the two scan chains to shorten test wiring.

![Placement](images/05_placement/placement_cells_and_macros.png)

Key figures: 48.6% density, setup WNS -2.58 ns to +0.008 ns, scan wire 12,728 um to 12,618 um | [write-up](docs/05_placement.md) | [script](scripts/04_placement.tcl)

### Step 6: Early global route
Ran the early global router on Metal2 to Metal4 to estimate congestion and wire length before committing to detail routing, and inspected the congestion map.

![Congestion map](images/06_early_global_route/congestion_map_chip_view.png)

Key figures: overflow 0.08% H and 0.07% V, 301,906 um estimated wire, 56,951 vias | [write-up](docs/06_early_global_route.md) | [script](scripts/05_early_global_route.tcl)

### Step 7: RC extraction and pre-CTS timing
Extracted parasitics from the placed design, wrote an SDF file and analysed setup and hold with ideal clocks, using Timing Debug to examine path histograms and individual paths.

![Timing debug](images/07_timing/timing_debug_setup_prects.png)

Key figures: 228 timing paths, setup WNS +0.001 ns, reg2reg slack +2.66 ns | [write-up](docs/07_rc_extraction_and_prects_timing.md) | [script](scripts/06_extract_and_timing.tcl)

### Step 8: Clock tree synthesis
Generated the clock tree specification and ran CCOpt for six clock roots in two skew groups, then inspected the trees, skew and insertion delay in the Clock Tree Debugger.

![Clock tree debugger](images/08_cts/clock_tree_debugger_skew_groups.png)

Key figures: 13 buffers, 8,328 um of clock wire, skew 0.041 ns and 0.117 ns, 3.54 pF clock capacitance | [write-up](docs/08_clock_tree_synthesis.md) | [script](scripts/07_cts.tcl)

### Step 9: Post-CTS timing and hold closure
Re-timed with propagated clocks and traced the hold violations to cross-domain paths from vclk2 to vclk1, where the SDC places a 2 ns source latency on the capturing clock. Delay-cell insertion then reduced the violations.

![Hold path analysis](images/07_timing/timing_path_analyzer_hold_vclk2_to_vclk1.png)

Key figures: hold WNS -1.987 ns to -0.013 ns, 409 delay cells added, 183 cells resized | [write-up](docs/09_post_cts_timing_and_hold.md) | [script](scripts/08_post_cts_timing_and_hold.tcl)

### Step 10: Detail routing and post-route optimisation
Routed the shielded critical net first, then all other nets with timing-driven and SI-driven NanoRoute using medium multi-cut via effort. Post-route timing used on-chip variation, followed by setup and hold optimisation with ECO routing.

![Shielded net](images/10_detail_route/shielded_net_read_data_context.png)

Key figures: 315,567 um of wire, 41,699 vias, setup +0.006 ns, hold -0.028 ns after 123 delay cells | [write-up](docs/10_detail_routing.md) | [script](scripts/09_detail_route.tcl)

### Step 11: Physical verification
Practised the verification flow on the Cadence `tdsp_core` test block: DRC, connectivity and geometry-loop checks, the LEF influence-spacing rule, violation browsing and a 3D view of a loop.

![Loop in 3D](images/11_verification/loop_n_4074_3d_view.png)

Key figures: 5 violation types found by DRC, 1 geometry loop located, 12 influence-rule violations isolated | [write-up](docs/11_physical_verification.md) | [script](scripts/10_verify.tcl)

---

## 4. Result tables

### Timing through the flow
| Stage | Setup WNS (ns) | Hold WNS (ns) | Failing hold paths | Density |
|---|---|---|---|---|
| place_opt (start -> end) | -2.580 -> +0.008 | | | 48.66% -> 48.60% |
| Pre-CTS (ideal clocks) | +0.001 | -1.969 | 72 | 48.60% |
| Post-CTS | +0.016 | -1.987 | 72 | 48.86% |
| After hold fixing | +0.003 | -0.013 | 4 | 52.13% |
| Post-route | +0.006 | -0.211 | 139 | 48.85% |
| Post-route optimisation | +0.006 | -0.028 | 13 | 49.51% |

### Clock tree
| Skew group | Sinks | Insertion delay (ns) | Skew (ns) | Target (ns) |
|---|---|---|---|---|
| vclk1 | 394 | 0.450 to 0.491 | 0.041 | 0.169 |
| vclk2 and sub-clocks | 152 | 0.249 to 0.366 | 0.117 | 0.169 |

### Routing by layer
| Layer | Wire length (um) | Vias to next layer | Multi-cut share |
|---|---|---|---|
| Metal1 | 26,936 | 22,207 | 56.9% |
| Metal2 | 94,557 | 14,723 | 64.7% |
| Metal3 | 99,100 | 3,725 | 59.2% |
| Metal4 | 52,775 | 856 | 76.5% |
| Metal5 | 26,413 | 188 | 78.7% |
| Metal6 | 15,786 | - | - |
| **Total** | **315,567** | **41,699** | **60.4%** |

![Routing statistics](results/charts/route_wirelength_and_vias.png)

---

## 5. Conclusion

The project implemented DTMF_CHIP from netlist to a routed layout in TSMC 180 nm using the complete Innovus block flow. Setup timing was met at every stage after placement, the clock tree reached skew values well inside its target, the early congestion estimate predicted a routable design, and hold violations were reduced from -1.987 ns on 72 paths to -0.028 ns on 13 paths. Every stage is documented with scripts, measured data and screenshots so the flow can be followed and repeated.

### What I achieved
- Executed all major physical-design stages for a design with memories, a PLL, scan chains, two clocks and a pad ring.
- Built and analysed a multi-level power grid (ring, block ring, stripes, follow-pin rails) with static IR-drop analysis.
- Achieved 41 ps and 117 ps clock skew on a 546-sink, six-root clock network.
- Diagnosed the hold-time problem as a constraint effect and traced it through three stages of the flow with evidence from path reports.
- Applied shielded, timing-driven and SI-driven routing with multi-cut vias and post-route optimisation under on-chip variation.
- Practised DRC, connectivity and geometry-loop debugging, including viewing violations in 2D and 3D.
- Turned tool sessions into reusable Tcl scripts, CSV tables, charts and log parsers.

### Major learnings
1. **Constraints drive results.** A single `set_clock_latency` of 2 ns produced 72 hold violations with ideal clocks, long before the clock tree existed. Reading the SDC and the worst-path report first prevents wasted effort.
2. **Re-check hold after every optimisation.** A setup-only pass after hold fixing brought density back to its earlier value, a sign that hold buffers had been reclaimed. Comparing the same metric before and after each change exposes such effects.
3. **Know what an analysis covers.** Early rail analysis matched only 4 of 5,910 instances to current taps, so its IR figure is an early estimate, and coverage needs to be read together with the result.
4. **Placement and routing decisions begin in the floorplan.** Macro placement splits the standard-cell area into channels, and those channels are where congestion appears later.
5. **Reporting limits are not counts.** `verify_drc` stops at 1,000 violations by default, so the displayed number is a cap.
6. **Script everything.** Typed commands cost time and cause typos; stage scripts make every step repeatable and reviewable.
7. **Shielding, extra spacing and multi-cut vias trade routing resources for signal integrity and yield**, so apply them to the nets that need them.

### Skills and tools
| Area | Details |
|---|---|
| EDA | Cadence Innovus 25.11: floorplan, power planning, rail analysis, placement, CCOpt, NanoRoute, timing, verification |
| Concepts | MMMC, setup and hold, OCV, SI, skew groups, insertion delay, shielding, NDR, antenna effect, multi-cut vias, IR drop |
| Scripting | Tcl stage scripts, Python (log and report parsing, CSV tables, matplotlib charts) |
| Documentation | Stage write-ups, result tables, annotated screenshots, regenerated charts |

---

## 6. Repository guide

```
docs/        stage write-ups (00 to 14)
scripts/     Tcl stage scripts (00 to 10)
results/     CSV and JSON data, charts
reports/     selected tool reports: timing, CTS, rail analysis, routing, verification
images/      screenshots by stage
logs/        message-ID summaries per session
tools/       make_charts.py, parse_messages.py, summarize_timing.py
```

| Start here | |
|---|---|
| [Project overview](docs/00_project_overview.md) | design, constraints, flow table |
| [QoR summary](docs/12_qor_summary.md) | all stages in one view |
| [Lessons and debug log](docs/13_lessons_and_debug_log.md) | problems, causes and fixes |
| [Next steps](docs/14_roadmap.md) | planned refinements and extensions |

Scripts are run from the lab's `FPR/work` directory in stage order (`00_import_design.tcl` through `09_detail_route.tcl`). Charts and tables regenerate with:
```bash
python tools/make_charts.py
python tools/summarize_timing.py reports/timing/*.summary.rpt
```

---

**Author:** Gyan | VLSI Design and Technology | [LinkedIn](https://www.linkedin.com/in/your-profile) | [Email](mailto:you@example.com)
