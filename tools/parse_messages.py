"""Count Innovus warning / error message IDs per log file.

Usage: python tools/parse_messages.py path/to/run1.log path/to/run2.log ... > logs/message_summary_by_run.csv
Counts are of messages printed in the log (Innovus suppresses repeats after 20, see EMS-27).
"""
import re, sys, csv, collections

PAT = re.compile(r"\*\*(WARN|ERROR): \(([A-Z0-9_]+-[0-9]+)\)")
SUM = re.compile(r"Message Summary:\s*(\d+) warning\(s\), (\d+) error\(s\)")

def main(paths):
    w = csv.writer(sys.stdout)
    w.writerow(["log", "severity", "message_id", "printed_count"])
    totals = []
    for p in paths:
        c = collections.Counter()
        tot = None
        with open(p, errors="ignore") as f:
            for line in f:
                m = PAT.search(line)
                if m: c[(m.group(1), m.group(2))] += 1
                s = SUM.search(line)
                if s: tot = (int(s.group(1)), int(s.group(2)))
        for (sev, mid), n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])):
            w.writerow([p.split("/")[-1], sev, mid, n])
        totals.append((p.split("/")[-1], tot))
    sys.stderr.write("session totals (from the last Message Summary line): %s\n" % totals)

if __name__ == "__main__":
    main(sys.argv[1:])
