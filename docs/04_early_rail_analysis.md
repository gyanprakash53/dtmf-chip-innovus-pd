# 04. Early rail analysis

**Lab 7-1 Early Rail Analysis, manual pp.58-69** | Script: [`scripts/03_early_rail_analysis.tcl`](../scripts/03_early_rail_analysis.tcl)

## Objective
Check static IR drop of the power grid before placement, so grid changes are still cheap.

## Method
1. Load the provided `dtmf_power.fp` (macros and I/O placed, standard cells not placed).
2. Static power analysis (`set_power_analysis_mode -method static`, default input activity 0.2 at a 10 ns period) writes average currents to `run1/static_VDD.ptiavg`.
3. Rail setup: VDD 0.9 V, threshold 0.81 V (10% budget), 30 pad voltage sources from `DTMF_CHIP.pp` (`create_power_pads -auto_fetch`).
4. `analyze_rail -type net VDD`, then `read_power_rail_results` and `set_power_rail_display -plot ir` (manual p.68).

## Results
| Metric | Value |
|---|---|
| Voltage at instances (min / avg / max) | 0.853 V / 0.879 V / 0.900 V |
| Worst IR drop | 47 mV (5.2% of 0.9 V), average 21 mV |
| IR and EM violations | 0 |
| Grid | 1,927 resistor elements, 202 current taps, 1,704 nodes |
| Total static current | 42.8 mA |
| Power analysis total | 105.374 (internal 97.84%, switching 2.15%, leakage 0.004%) in the tool report unit |

![IR drop map](../images/04_rail_analysis/ir_drop_map_linear.png)
*Linear IR-drop map: the worst region (0.853 to 0.859 V, red) sits at the far end of the follow-pin rails away from the stripes.*

## Caveat
The log reports **4 of 5,910 instances matched to current taps (0.07%)**, because `dtmf_power.fp` has no placed standard cells. The 47 mV figure therefore reflects mostly macro and pad current and is an early estimate. It must be rerun on the placed and routed design (see [roadmap](14_roadmap.md)). The nominal voltage of the libraries should also be checked, since the manual uses 0.9 V while 180 nm libraries are usually 1.8 V.

The analysis ran five times with identical results (`run1/VDD_25C_avg_1..5`).

Next: [05 Placement](05_placement.md)
