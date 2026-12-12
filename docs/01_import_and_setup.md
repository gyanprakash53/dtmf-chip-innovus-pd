# 01. Import and setup

**Lab 5-1, manual pp.11-22** | Script: [`scripts/00_import_design.tcl`](../scripts/00_import_design.tcl)

## Objective
Load the netlist, physical libraries, timing libraries and constraints into Innovus and confirm the database is consistent before any physical work.

## Inputs (not in this repository)
| Input | Role |
|---|---|
| `lef/all.lef` | Technology and cell LEF: layers, pitches, via rules, cell sizes and pins |
| 12 Liberty libraries | Timing, power and function per corner (slow set for setup, fast set for hold) |
| `verilog/dtmf_chip_ak.v`, `stubs.v` | Gate-level netlist and macro stubs |
| `dtmf.sdc` | Clocks, I/O delays and exceptions |
| `dtmf.view` | MMMC view file: libraries, RC corner, constraint mode, two analysis views |
| `captable/t018s6mlv.capTbl`, `QRC/t018s6mm.tch` | RC extraction data |
| `dtmf.io` | Pad placement |

## Method
1. Start Innovus and load `dtmf.globals` through the Design Import form (the same variables are set in `00_import_design.tcl`).
2. Run `init_design`; the MMMC file creates `dtmf_view_setup` (max corner) and `dtmf_view_hold` (min corner).
3. Open the Design Browser and walk the hierarchy.

## Results
| Metric | Value |
|---|---|
| Errors / warnings at import | 0 / 1,017 |
| Top hierarchy (Design Browser) | DTMF_INST (dtmf_recvr_core): 5,910 leaf cells (5,906 std + 4 blocks), 57 terms, 269 nets, 13 sub-modules |
| Modules | 985 |
| Cell mix | 266 combinational, 178 sequential, 18 tristate; 18 buffers, 18 inverters, 4 delay cells usable |
| SDC | 9 path exceptions |

| Warning ID | Count | Meaning |
|---|---|---|
| IMPVL-159 | 932 | VDD/VSS pins in LEF but not in the Liberty model (handled by global net connect) |
| IMPLF-201 / 200 | 50 / 4 | Antenna data missing in LEF for macros and pads |
| TECHLIB-9108 / 302 / 1177 | 16 / 6 / 4 | Library thresholds, missing functions on bus-holder and pad cells, short templates |
| IMPFP-3961, IMPSYC-2, IMPEXT-6202 | 2, 2, 1 | Unused site classes, pads without timing, cap table plus QRC tech file |

![Design browser](../images/01_import/design_browser_hierarchy.png)
*Design Browser after import.*

## What I learned
- Warnings from vendor libraries are normal; what matters is the zero error count and understanding each class.
- The MMMC view file is the single place that ties libraries, RC and SDC to setup and hold analysis.

Next: [02 Floorplan](02_floorplan.md)
