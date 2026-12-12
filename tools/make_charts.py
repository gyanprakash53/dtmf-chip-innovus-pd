"""Regenerate the result charts from the CSV files in results/."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "charts")
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GREY, GREEN, RED = "#2b6cb0", "#dd6b20", "#718096", "#2f855a", "#c53030"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

def num(x):
    return float(x) if x not in ("", None) else None

qor = list(csv.DictReader(open(os.path.join(ROOT, "results", "qor_by_stage.csv"))))
stages = [r["stage"] for r in qor]

# 1. setup vs hold WNS by stage
fig, ax = plt.subplots(figsize=(10, 4.6))
x = range(len(stages)); w = 0.38
setup = [num(r["setup_wns_ns"]) for r in qor]; hold = [num(r["hold_wns_ns"]) for r in qor]
for i in x:
    if setup[i] is not None:
        ax.bar(i - w/2, setup[i], w, color=BLUE, label="Setup WNS" if i == 0 else None)
        ax.text(i - w/2, setup[i] + (0.06 if setup[i] >= 0 else -0.14), f"{setup[i]:+.3f}", ha="center", fontsize=7.5, color=BLUE)
    if hold[i] is not None:
        ax.bar(i + w/2, hold[i], w, color=ORANGE, label="Hold WNS" if i == 1 or (i == 2) else None)
        ax.text(i + w/2, hold[i] - 0.14, f"{hold[i]:+.3f}", ha="center", fontsize=7.5, color=ORANGE)
    else: ax.text(i + w/2, 0.05, "n/a", ha="center", fontsize=8, color=GREY)
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(list(x)); ax.set_xticklabels([s.replace(" ", "\n", 1) for s in stages], fontsize=8)
ax.set_ylabel("Worst negative slack (ns)"); ax.set_title("Setup and hold slack through the flow")
h, l = ax.get_legend_handles_labels(); ax.legend(dict(zip(l, h)).values(), dict(zip(l, h)).keys(), frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "wns_by_stage.png"), dpi=160); plt.close(fig)

# 2. failing hold paths
fig, ax = plt.subplots(figsize=(9, 4))
pts = [(r["stage"], int(r["hold_failing_paths"])) for r in qor if r["hold_failing_paths"]]
ax.bar([p[0].replace(" ", "\n", 1) for p in pts], [p[1] for p in pts], color=ORANGE)
for i, p in enumerate(pts): ax.text(i, p[1] + 2, str(p[1]), ha="center")
ax.set_ylabel("Failing hold paths"); ax.set_title("Hold violations: 72 from the SDC, 13 left after post-route optimisation")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "hold_failing_paths.png"), dpi=160); plt.close(fig)

# 3. density
fig, ax = plt.subplots(figsize=(9, 3.8))
ax.plot(stages, [float(r["density_pct"]) for r in qor], marker="o", color=BLUE)
ax.set_xticks(range(len(stages))); ax.set_xticklabels([s.replace(" ", "\n", 1) for s in stages], fontsize=8)
ax.set_ylabel("Placement density (%)"); ax.set_title("Density through the flow (peak 52.1% during hold fixing)")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "density_by_stage.png"), dpi=160); plt.close(fig)

# 4. wire length and via mix by layer
rt = list(csv.DictReader(open(os.path.join(ROOT, "results", "route_stats_by_layer.csv"))))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
a1.bar([r["layer"] for r in rt], [int(r["wire_length_um"]) / 1000 for r in rt], color=BLUE)
a1.set_ylabel("Wire length (mm)"); a1.set_title("Routed wire length by layer (total 315.6 mm)")
v = [r for r in rt if int(r["vias_above"]) > 0]
a2.bar([r["layer"] + "-" + "Via" for r in v], [int(r["multi_cut_vias"]) for r in v], color=GREEN, label="Multi-cut")
a2.bar([r["layer"] + "-" + "Via" for r in v], [int(r["single_cut_vias"]) for r in v], bottom=[int(r["multi_cut_vias"]) for r in v], color=RED, label="Single-cut")
a2.set_ylabel("Vias"); a2.set_title("Via cut mix (60.4% multi-cut)"); a2.legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "route_wirelength_and_vias.png"), dpi=160); plt.close(fig)

# 5. flow diagram
steps = [("Import", "Lab 5-1", "done"), ("Floorplan", "Labs 5, 7-1", "done"), ("Power plan", "Lab 7-1", "done"),
         ("Rail check", "Lab 7-1", "partial"), ("Placement", "Lab 10-1", "done"), ("Early GR", "Lab 10-2", "done"),
         ("Pre-CTS STA", "Lab 12", "done"), ("CTS", "Lab 14-1", "done"), ("Hold fix", "Lab 14-1", "partial"),
         ("Detail route", "Lab 15-1", "partial"), ("Verify", "Lab 18-1", "partial")]
col = {"done": GREEN, "partial": "#d69e2e"}
fig, ax = plt.subplots(figsize=(13, 2.6)); ax.axis("off"); ax.set_xlim(0, 11.6); ax.set_ylim(0, 2)
for i, (n, lab, st) in enumerate(steps):
    ax.add_patch(FancyBboxPatch((i * 1.05 + 0.05, 0.55), 0.95, 0.9, boxstyle="round,pad=0.02", fc=col[st], ec="none"))
    ax.text(i * 1.05 + 0.525, 1.1, n, ha="center", va="center", color="white", fontsize=8.5, weight="bold")
    ax.text(i * 1.05 + 0.525, 0.8, lab, ha="center", va="center", color="white", fontsize=7)
    if i < len(steps) - 1: ax.annotate("", xy=(i * 1.05 + 1.08, 1.0), xytext=(i * 1.05 + 1.0, 1.0), arrowprops=dict(arrowstyle="->", color=GREY))
ax.text(0.05, 0.2, "Green: completed with results.  Amber: completed with open items (hold, DRC, antenna, verification on own design).", fontsize=8, color=GREY)
fig.savefig(os.path.join(OUT, "flow_status.png"), dpi=160, bbox_inches="tight"); plt.close(fig)
print("charts written to", OUT)
