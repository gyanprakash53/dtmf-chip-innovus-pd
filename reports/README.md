# Reports

Selected tool reports, trimmed where large.

| Folder | Files | Notes |
|---|---|---|
| `floorplan/` | `checkDesign_netlist.rpt`, `floorplan_boxes.txt` | Netlist check and die/IO/core boxes |
| `rail_analysis/` | `VDD.main.rpt`, `VDD.pg_integrity.rpt`, `power_report_excerpt.rpt` | Early static rail analysis |
| `timing/` | `prects_timeDesign_setup`, `postcts_optDesign_hold`, `postcts_optDesign_setup_only`, `postroute_optDesign_setup`, `postroute_optDesign_hold` summaries; `optDesign_flow_QOR_summary.rpt`; worst hold path excerpt | File names state the command that produced each summary |
| `cts/` | `cts_final_stats_excerpt.txt` | Final CTS statistics and skew groups |
| `routing/` | `shield_read_data.rpt`, `nanoroute_excerpts.txt` | Shielding and NanoRoute summaries |
| `verification/` | connectivity before/after, DRC window, first 150 lines of the full DRC run | Run on the course test design tdsp_core |
