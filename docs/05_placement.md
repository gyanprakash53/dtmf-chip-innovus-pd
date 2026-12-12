# 05. Placement

**Lab 10-1, manual pp.74-80** | Script: [`scripts/04_placement.tcl`](../scripts/04_placement.tcl)

## Objective
Place all standard cells legally on rows to minimise wire length, congestion and timing violations, and reorder scan chains to shorten test wiring.

## Method
1. Load the provided floorplan `dtmf.fp` (it does not contain my own power grid).
2. `defIn scan_input.def` and define two scan chains (`scan1`: `Pscanin1ip -> Pscanout1op`, `scan2`: `Pscanin2ip -> Pscanout2op`).
3. `place_opt_design`: global placement, pre-CTS optimisation (DRV fixing, buffering, sizing, area reclaim), incremental placement and legalisation.
4. `scanTrace`, `defOutBySection -scanChains scan.def`, view the chains, `saveDesign placeOpt.inn`.

## Results
| Metric | Value |
|---|---|
| Buffers/inverters removed before placement | 370 |
| Standard cells placed | 5,536 movable (301 inverters, 0 buffers) |
| Nets / terms | 5,891 / 21,734 (3.69 terms per net) |
| Total standard-cell length / area | 25.8126 mm / 130,096 um^2 |
| Density (cell area / placeable area 267,812 um^2) | 48.601% |
| Scan | 2 chains, 540 bits; scan wire 12,728 -> 12,618 um after reorder; longest link 533 -> 523 um |
| Runtime | place_opt 52 s cpu (1 min 15 s real); library load 5 min 36 s real |

| place_opt snapshot | Setup WNS (ns) | Density |
|---|---|---|
| Start (drv_fixing) | -2.580 (TNS -11.495) | 48.66% |
| global_opt | +0.133 | - |
| incremental replacement | -0.041 | - |
| wns_fixing | +0.058 | - |
| Final | +0.008 (TNS 0) | 48.601% |

![Placement](../images/05_placement/placement_cells_and_macros.png)
*Standard cells in the channels between the macros after place_opt.*

## Notes
- The SI warnings (IMPESI-3311 x256, -3189 x16, -3086 x12) mean the libraries have no noise models; this is a library limitation.
- Two typed commands failed with `IMPTCM-48` (scan chain option typo, and a mistyped hold-timing command). Scripts in `scripts/` avoid this.

Next: [06 Early global route](06_early_global_route.md)
