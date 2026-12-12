# 09. Post-CTS timing and hold fixing

**Lab 14-1 steps 25-28, manual pp.109-110** | Script: [`scripts/08_post_cts_timing_and_hold.tcl`](../scripts/08_post_cts_timing_and_hold.tcl)

## Objective
Re-time with the real clock tree (propagated clocks) and repair hold violations with delay cells.

## Results
| Step | Setup WNS / TNS | Hold WNS / TNS | Failing hold paths | Density |
|---|---|---|---|---|
| `timeDesign -postCTS` / `-postCTS -hold` | +0.016 / 0 ns | -1.987 / -114.191 ns | 72 (all reg2reg) | 48.855% |
| `optDesign -postCTS -hold` | +0.003 / 0 ns | -0.013 / -0.028 ns | 4 | 52.132% |
| `optDesign -postCTS -setup` | +0.013 / 0 ns | not reported | not reported | 48.852% |

Hold fixing: 13 iterations, 409 cells added (mostly `DLY4X1`, 0.46 to 0.59 ns each), 183 cells resized (139 flops), 14 of 818 considered cells removed by hold area reclaim.

## Root cause analysis
The failing paths launch on `vclk2` and capture on `vclk1`. The SDC applies `set_clock_latency 2` on `vclk1`; the report shows a source insertion delay of 1.768 ns for `vclk1` against -0.165 ns for `vclk2`, plus 0.25 ns uncertainty. The capture clock arrives nearly 2 ns late, so data from `vclk2` flops changes before the hold window closes. The same 72 paths fail before CTS (ideal clocks, WNS -1.969 ns), so the violations are a constraint effect, not a clock-tree defect. Evidence: [`reports/timing/postCTS_worst_hold_path_excerpt.rpt`](../reports/timing/postCTS_worst_hold_path_excerpt.rpt).

## A flow mistake and how it showed up
After hold fixing, I ran `optDesign -postCTS -setup`. Density fell from 52.13% back to 48.85%, almost the pre-fix density (48.86%), which indicates setup-mode area reclaim removed most hold buffers because the hold view was not active. Hold was not re-checked before saving `postCTSopt.inv`. The routing session confirmed it: on the restored checkpoint, post-route hold was **-0.211 ns on 139 paths** ([10](10_detail_routing.md)).

## Recommended sequence
1. `optDesign -postCTS -setup`
2. `optDesign -postCTS -hold`
3. `timeDesign -postCTS -hold` as the last check, then save.
4. Before accepting hundreds of delay cells, decide with the constraint owner whether the 2 ns source latency is intended.

Next: [10 Detail routing](10_detail_routing.md)
