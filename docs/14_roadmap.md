# 14. Roadmap: closing the project

Four weekly milestones; each ends with updated reports, screenshots and a commit.

| Week | Goal | Concrete tasks | Done when |
|---|---|---|---|
| 1 | Timing clean | `optDesign -postRoute -hold` after DRC fixes; confirm with `timeDesign -postRoute -hold`; write down the decision on the 2 ns source latency | Hold WNS >= 0 on all paths and setup still met |
| 2 | Routing clean | Reset `drouteEndIteration`, ECO route to remove 6 shorts; enable antenna fixing (diodes) | `verify_drc` 0, `verifyProcessAntenna` 0, `verifyConnectivity` clean on DTMF_CHIP |
| 3 | Power and signoff-style checks | Rerun power and rail analysis on the routed design; check nominal voltage; extract parasitics and run a final STA | IR drop and EM reported with full current coverage |
| 4 | Polish and publish | Finish Lab 16-1 wire editor and Lab 14-2; one-command script for the whole flow; final README numbers; short write-up | Repository tagged v1.0 with final results |

Stretch goals: compare two floorplans (macro arrangement) on congestion and timing; add a table of runtime per stage; record a short screen-capture walkthrough.
