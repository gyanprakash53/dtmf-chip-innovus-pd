# 13. Lessons learned and debug log

| # | Problem | Evidence | Cause | Fix and lesson |
|---|---|---|---|---|
| 1 | Polarity errors at global net connect | `IMPDB-1220` (x20 shown) | Net VSS mapped to pin VDD | Correct rule `VSS -> pin VSS`; keep rules in a script |
| 2 | Scan setup failed | `IMPTCM-48` | Option typo in `specifyScanChain` | Source `scan.tcl` instead of typing |
| 3 | Large hold violation | WNS -1.969 ns pre-CTS, -1.987 ns post-CTS | 2 ns source latency on vclk1 in the SDC | Read the SDC and the worst-path report before accepting delay cells |
| 4 | Hold buffers lost | density 52.13% -> 48.85% | `optDesign -postCTS -setup` after hold fixing | Always finish with a hold check; post-route showed -0.211 ns |
| 5 | Rail result covers little current | 4 of 5,910 taps matched | Floorplan has no placed standard cells | Rerun after placement |
| 6 | Shorts and antenna violations remain | 6 shorts, 36 antenna | Single-pass route, 1 optimisation iteration, antenna fixing off | Enable fixing, run ECO route, verify |
| 7 | Clock extra-space attribute failed | `IMPSYT-6180` | Net name not found | Look up the real net name |
| 8 | Verification failed to start | `run6.log`: `verify.view` not found | Started in the wrong directory | Launch from the lab folder with a script |
| 9 | Loop not removed | same loop in both connectivity reports | Marker deleted, not the wire | Select the wire object first |

Message counts per log: [`logs/message_summary_by_run.csv`](../logs/message_summary_by_run.csv) (regenerate with `tools/parse_messages.py`).

## Principles I took away
- Check coverage before trusting a number (rail analysis).
- Compare the same metric before and after every change (density rise and fall gave away the lost hold buffers).
- Understand a constraint before spending area on it (2 ns source latency).
- Script every stage; typed commands cost me two stages.
