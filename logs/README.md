# Logs

Full Innovus logs are not committed (they are large and contain training-design data).
`message_summary_by_run.csv` lists the warning and error message IDs printed in each session log,
produced by `tools/parse_messages.py`. Counts are of messages printed in the log; Innovus stops printing a
message ID after 20 occurrences (EMS-27), so the tool's own session totals can be higher.

| Log | Session |
|---|---|
| run1.log | Import and floorplan |
| run2.log | Power planning |
| innovus.log6 | Early rail analysis |
| run4.log | Placement, early global route, timing, CTS, post-CTS hold fixing |
| run5.log | Detail routing and post-route optimisation |
