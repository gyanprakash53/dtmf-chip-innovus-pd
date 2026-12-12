# 10. Detail routing and post-route optimisation

**Lab 15-1, manual pp.114-122** | Script: [`scripts/09_detail_route.tcl`](../scripts/09_detail_route.tcl)

## Objective
Create the signal wiring with NanoRoute, protect a critical net with shielding, and re-time with real parasitics, on-chip variation and signal integrity.

## Method
1. Restore `postCTSopt.inv.dat`; shield `DTMF_INST/TDSP_CORE_INST/read_data` with VDD (`setAttribute -shield_net VDD`).
2. Pass 1 (pp.115-116): route only the shielded net, timing and SI driven. 3 s, no DRC.
3. Pass 2 (pp.118-121): route all nets, multi-cut via effort medium, post-route wire spreading. 33 s.
4. `setAnalysisMode -analysisType onChipVariation`, `timeDesign -postRoute` and `-hold`, `optDesign -postRoute -setup -hold`, `saveDesign DTMF_detailrouted.inv`.

![Shielded net](../images/10_detail_route/shielded_net_read_data_zoom.png)
*`read_data` (selected, white) with its VDD/VSS shield wires.*

## Results
| Metric | Value |
|---|---|
| Nets | 6,394 at route time (428 trivial), 6,517 after hold cells |
| Global-route overflow | 0.33% total, worst layer Metal2; hotspot x 423-484, y 665-867 um |
| DRC during detail route | 22 (3 spacing, 19 shorts) then **6 Metal2 shorts** |
| Antenna | **36 violations on 35 nets** (antenna fixing was off in the full pass) |
| Shield on `read_data` | both sides, 172.0 um net, 243.6 um shield wire, ratio 0.708 |
| Final wire length | 315,567 um (Metal1 26,936; Metal2 94,557; Metal3 99,100; Metal4 52,775; Metal5 26,413; Metal6 15,786) |
| Vias | 41,699: 25,181 multi-cut (60.4%), 16,518 single-cut (39.6%) |
| Setup after route | WNS +0.006 ns (reg2reg +0.997 ns), TNS 0 |
| Hold before optimisation | -0.211 ns / -8.886 ns, 139 paths |
| Hold after `optDesign -postRoute` | **-0.028 ns / -0.112 ns, 13 paths** (123 hold cells added, density 49.508%) |
| max_fanout violations | 132 nets, unchanged |

![Wire length and vias](../results/charts/route_wirelength_and_vias.png)

![Routed design](../images/10_detail_route/routed_design_with_violation_markers.png)
*Routed design; white crosses mark the remaining DRC and antenna violations.*

## Open items
- Fix the 6 Metal2 shorts (route stopped after one optimisation iteration, `drouteEndIteration 1`).
- Enable antenna fixing and diode insertion, then confirm with `verifyProcessAntenna`.
- Clear the last 13 hold paths and re-check.
- `setAttribute -net DTMF_INST/clk -preferred_extra_space 2` failed (`IMPSYT-6180`, net not found); find the real clock net name.

Next: [11 Physical verification](11_physical_verification.md)
