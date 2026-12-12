# 08. Clock tree synthesis

**Lab 14-1, manual pp.99-110** | Script: [`scripts/07_cts.tcl`](../scripts/07_cts.tcl)

## Objective
Distribute each clock to all sinks with low skew, controlled transition times and small insertion delay, using buffered trees.

## Method
1. CTS cell lists: the clock buffer and inverter families CLKBUFX1..XL and CLKINVX1..XL are offered; library trimming for the setup corner removed 2 of 9 buffers and 4 of 8 inverters (7 buffers and 4 inverters remain).
2. `create_ccopt_clock_tree_spec -file dtmf_clk.spec` (clock roots, sinks, skew groups).
3. `clock_opt_design`: clustering, tree construction, fixing slew and cap, insertion-delay and power reduction, legalisation, post-CTS optimisation. 1 min 1 s real.
4. Clock Tree Debugger to inspect trees, skew and insertion delay.

## Results
| Metric | Value |
|---|---|
| Clock roots / skew groups | 6 / 2 (`vclk1/common`, `vclk2/common`) |
| Sinks | 546 (vclk1 394; vclk2 and four sub-clocks 152) |
| Buffers | 13 (CLKBUFX20 x3, X16 x1, X12 x6, X3 x3), 661.95 um^2; no inverters or clock gates |
| Clock wire | 337 um trunk + 7,991 um leaf = 8,328.5 um |
| Clock capacitance | sink 2.182 pF + wire 1.124 pF + buffers 0.235 pF = 3.541 pF |
| Targets | skew 0.169 ns, transition 0.372 ns |
| `vclk1` | insertion delay 0.450 to 0.491 ns (avg 0.477), skew **0.041 ns** |
| `vclk2` | insertion delay 0.249 to 0.366 ns (avg 0.345), skew **0.117 ns** |
| Transitions | trunk max 0.341 ns, leaf max 0.312 ns |
| Tree depth | 4 levels |
| CTS constraint violations | none |

![Skew groups](../images/08_cts/clock_tree_debugger_skew_groups.png)
*Clock Tree Debugger with the skew-group table (vclk1 0.041 ns, vclk2 0.117 ns).*

![Clock tree](../images/08_cts/clock_tree_debugger_overview.png)

## Notes
- After clustering, `vclk2` skew was 0.309 ns against the 0.169 ns target; later CTS steps (post-conditioning, sizing) brought it to 0.117 ns.
- `IMPCCOPT-1182` (x6) says no clock-gating cells are in the property list; expected because the design has no clock gates.
- Excerpt of the statistics: [`reports/cts/cts_final_stats_excerpt.txt`](../reports/cts/cts_final_stats_excerpt.txt).

Next: [09 Post-CTS timing and hold](09_post_cts_timing_and_hold.md)
