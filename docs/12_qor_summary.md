# 12. Quality of results

Source data: [`results/qor_by_stage.csv`](../results/qor_by_stage.csv), regenerate charts with `python tools/make_charts.py`.

![WNS by stage](../results/charts/wns_by_stage.png)

![Hold failing paths](../results/charts/hold_failing_paths.png)

![Density](../results/charts/density_by_stage.png)

| Stage | Setup WNS (ns) | Hold WNS (ns) | Failing hold paths | Density |
|---|---|---|---|---|
| place_opt end | +0.008 | not run | - | 48.601% |
| pre-CTS | +0.001 | -1.969 | 72 | 48.601% |
| post-CTS | +0.016 | -1.987 | 72 | 48.855% |
| post-CTS hold fix | +0.003 | -0.013 | 4 | 52.132% |
| post-CTS setup-only opt | +0.013 | not reported | - | 48.852% |
| post-route | +0.006 | -0.211 | 139 | 48.852% |
| post-route opt | +0.006 | -0.028 | 13 | 49.508% |

## Final snapshot
| Area | Metric | Value |
|---|---|---|
| Timing | Setup WNS / TNS | +0.006 / 0 ns |
| Timing | Hold WNS / TNS | -0.028 / -0.112 ns (13 paths) |
| Clock | Skew vs target | 0.041 and 0.117 ns vs 0.169 ns |
| Route | Wire length / vias | 315,567 um / 41,699 (60.4% multi-cut) |
| Route | DRC / antenna | 6 shorts / 36 violations |
| Power | Worst IR drop (early, partial) | 47 mV (5.2%) |
