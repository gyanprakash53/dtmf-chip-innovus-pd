# Scripts

Tcl reconstructed from the Innovus command history (`innovus.cmd*`) of the actual sessions. They show the
exact options used at each stage. GUI-only actions (macro moves, net selection, viewing) are marked as comments.

| Script | Stage | Lab (manual pages) |
|---|---|---|
| `00_import_design.tcl` | Import | 5-1 (11-22) |
| `01_floorplan.tcl` | Floorplan | 5-2 to 5-7, 7-1 (23-47) |
| `02_power_plan.tcl` | Power plan | 7-1 (48-57) |
| `03_early_rail_analysis.tcl` | Early rail analysis | 7-1 (58-69) |
| `04_placement.tcl` | Placement | 10-1 (74-80) |
| `05_early_global_route.tcl` | Early global route | 10-2 (81-88) |
| `06_extract_and_timing.tcl` | RC extraction, pre-CTS STA | 12-1, 12-2 (91-96) |
| `07_cts.tcl` | Clock tree synthesis | 14-1 (99-110) |
| `08_post_cts_timing_and_hold.tcl` | Post-CTS timing, hold fix | 14-1 (109-110) |
| `09_detail_route.tcl` | Detail route, post-route opt | 15-1 (114-122) |
| `10_verify.tcl` | DRC / connectivity checks | 18-1 (147-154) |

The design inputs (netlist, LEF, Liberty, SDC, floorplan files, lab manual) belong to the Cadence training
material and are **not** in this repository. Run the scripts from the lab's `FPR/work` directory with those
files in place.
