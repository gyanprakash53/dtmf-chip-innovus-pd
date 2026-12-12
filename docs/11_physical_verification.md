# 11. Physical verification

**Lab 18-1, manual pp.147-154** | Script: [`scripts/10_verify.tcl`](../scripts/10_verify.tcl)

> These exercises ran on the course's **tdsp_core** test design with seeded errors (folder `FPR/work/VERIFY`), not on DTMF_CHIP. Running the same checks on my own route is an open item.

## Objective
Learn to find, view and fix geometric and connectivity violations.

## Results
| Check | Command | Result |
|---|---|---|
| DRC | `verify_drc` | 1,000 violations (the default report cap): Metal Short 834, MinStep 106, Adjacent Cut Spacing 40, ParallelRunLength Spacing 18, Influence Spacing 2. By layer: Metal1 940, Via12 40, Metal4 20 |
| Connectivity | `verifyConnectivity -type all -geomLoop -error 1000 -warning 50` | 1 problem: loop on net `EXECUTE_INST/n_4074`, no opens or shorts |
| Loop edit | delete loop segments, re-run `-geomLoop` | loop still reported, so the wire was not removed (a marker was deleted instead) |
| Geometry window | `verify_drc -view_window` | 12 violations on VDD special wires: 7 Off Grid or Wrong Way, 1 Protrusion, 4 Influence Spacing |

Influence rule on Metal4: a wire 3.0 um or wider needs 0.9 um spacing to perpendicular wires within 0.9 um.

![DRC markers](../images/11_verification/tdsp_core_verify_drc_markers.png)

![Loop in 3D](../images/11_verification/loop_n_4074_3d_view.png)
*The loop on n_4074 in the 3D viewer.*

Reports: [`reports/verification/`](../reports/verification/).

## What I learned
- The 1,000 figure is a reporting cap, not a count; raise it with `set_verify_drc_mode -limit`.
- Deleting a violation marker does not remove the wire; select the wire object, delete it with the edit form, and re-run the check.
- The first attempt (`run6.log`) failed because Innovus was started outside `FPR/work/VERIFY`.

Next: [12 QoR summary](12_qor_summary.md)
