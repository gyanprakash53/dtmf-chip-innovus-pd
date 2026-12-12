"""Turn Innovus optDesign / timeDesign summary reports into one CSV row each.

Usage: python tools/summarize_timing.py reports/timing/*.summary.rpt
"""
import re, sys, csv

def parse(path):
    t = open(path, errors="ignore").read()
    cmd = re.search(r"Command:\s+(.*)", t)
    mode = re.search(r"\|\s+(Setup|Hold) mode", t)
    wns = re.search(r"WNS \(ns\):\|\s*(-?[\d.]+)", t)
    tns = re.search(r"TNS \(ns\):\|\s*(-?[\d.]+)", t)
    vio = re.search(r"Violating Paths:\|\s*(\d+)", t)
    den = re.search(r"Density:\s*([\d.]+)%", t)
    return [path.split("/")[-1], cmd.group(1).strip() if cmd else "", mode.group(1) if mode else "",
            wns.group(1) if wns else "", tns.group(1) if tns else "", vio.group(1) if vio else "",
            den.group(1) if den else ""]

w = csv.writer(sys.stdout)
w.writerow(["file", "command", "mode", "wns_ns", "tns_ns", "violating_paths", "density_pct"])
for p in sys.argv[1:]:
    w.writerow(parse(p))
