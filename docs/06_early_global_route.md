# 06. Early global route

**Lab 10-2, manual pp.81-88** | Script: [`scripts/05_early_global_route.tcl`](../scripts/05_early_global_route.tcl)

## Objective
Estimate routability and wire length quickly, before the real router runs, using only Metal2 to Metal4.

## Method
`setDesignMode -bottomRoutingLayer 2 -topRoutingLayer 4`, `earlyGlobalRoute`, then the congestion map (Route > Congestion). Checkpoints `earlyGlobalrouted.inn` and `pr.inn`.

## Results
| Metric | Value |
|---|---|
| Nets read / routed | 6,008 / 5,951 (6 clock nets) |
| Overflow | 0.13% H and 0.08% V in the layer group; 0.08% H and 0.07% V after the router |
| Estimated wire length | 301,906 um (total 315,377 um) |
| Per layer | Metal2 101,783 um, Metal3 159,578 um, Metal4 54,016 um |
| Vias | 56,951 |
| HPWL | 250,366 um |
| Hotspots | none reported |

![Congestion map](../images/06_early_global_route/congestion_map_chip_view.png)
*Congestion map window with chip view; diamonds show required versus available tracks per gcell.*

## Reading the result
About 0.1% overflow means the placement is routable. The later detail route finds its worst congestion on Metal2 in the narrow channel between macros ([10](10_detail_routing.md)), which early global route did not flag.

Next: [07 RC extraction and pre-CTS timing](07_rc_extraction_and_prects_timing.md)
