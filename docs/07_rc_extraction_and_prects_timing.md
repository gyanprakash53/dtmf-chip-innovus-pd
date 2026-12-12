# 07. RC extraction and pre-CTS timing

**Labs 12-1 and 12-2, manual pp.91-96** | Script: [`scripts/06_extract_and_timing.tcl`](../scripts/06_extract_and_timing.tcl)

## Objective
Turn the placed design into real delays (pre-route extraction), then run static timing analysis with ideal clocks to see where timing stands before the clock tree.

## Method
1. `extractRC`, `write_sdf -view dtmf_view_setup -ideal_clock_network DTMF_CHIP.sdf`.
2. `set_analysis_view -setup {dtmf_view_setup} -hold {dtmf_view_hold}`, `timeDesign -preCTS` with path, DRV and slack reports.
3. Inspect the hold view in Timing Debug (path histogram and Timing Path Analyzer); save `preCTSopt.inn`.

## Results: setup (`timeDesign -preCTS`)
| Metric | Value |
|---|---|
| WNS / TNS | +0.001 ns / 0 |
| Paths | 228 (219 reg2reg, 9 default I/O), none failing |
| reg2reg slack | +2.660 ns |
| max_fanout | 132 nets over the limit of 15 (clock buffers, scan_en buffers, test_mode pad net) |

## Results: hold (Timing Debug, ideal clocks)
| Metric | Value |
|---|---|
| Paths / failing | 219 / **72** |
| WNS / TNS | **-1.969 ns / -115.003 ns** |
| Worst path | launched by `vclk2` in `SPI_INST`, captured by `vclk1` (capture clock latency 2.000 ns), slack -1.960 ns |

![Hold timing debug](../images/07_timing/timing_debug_hold_prects_72_failing.png)

![Path analyzer](../images/07_timing/timing_path_analyzer_hold_vclk2_to_vclk1.png)

## Reading the result
The 72 hold violations exist **before** clock tree synthesis, with ideal clocks. They come from the SDC: `vclk1` has a 2 ns source latency, `vclk2` has none, and paths launched by `vclk2` and captured by `vclk1` have almost 2 ns less hold margin. CTS therefore did not cause them (see [09](09_post_cts_timing_and_hold.md)).

The I/O group is the setup bottleneck (slack 0.001 ns) because inputs have a 5 ns delay against a 7 ns clock.

Next: [08 Clock tree synthesis](08_clock_tree_synthesis.md)
