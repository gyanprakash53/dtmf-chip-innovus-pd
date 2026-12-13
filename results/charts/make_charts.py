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


# ---- 6. neutral flow overview and design block diagram -------------------------------------------
def flow_overview():
    names = ["Import", "Floorplan", "Power plan", "Rail analysis", "Placement", "Early GR",
             "Pre-CTS STA", "CTS", "Hold fixing", "Detail route", "Verification"]
    fig, ax = plt.subplots(figsize=(13, 1.8)); ax.axis("off"); ax.set_xlim(0, 11.6); ax.set_ylim(0, 1.6)
    for i, n in enumerate(names):
        ax.add_patch(FancyBboxPatch((i * 1.05 + 0.05, 0.3), 0.95, 0.9, boxstyle="round,pad=0.02", fc=BLUE, ec="none"))
        ax.text(i * 1.05 + 0.525, 0.75, n, ha="center", va="center", color="white", fontsize=8.5, weight="bold")
        if i < len(names) - 1:
            ax.annotate("", xy=(i * 1.05 + 1.08, 0.75), xytext=(i * 1.05 + 1.0, 0.75), arrowprops=dict(arrowstyle="->", color=GREY))
    fig.savefig(os.path.join(OUT, "flow_overview.png"), dpi=160, bbox_inches="tight"); plt.close(fig)

def block_diagram():
    from matplotlib.patches import Rectangle
    LOGIC, MEM, PLL, TEST, CLK, DATA = "#2b6cb0", "#dd6b20", "#2f855a", "#4a5568", "#805ad5", "#1a202c"
    fig, ax = plt.subplots(figsize=(14, 8.4)); ax.axis("off"); ax.set_xlim(0, 14); ax.set_ylim(-1.1, 8.3)

    def shadowbox(x, y, w, h, fc, ec="none", lw=0, alpha=1.0):
        ax.add_patch(FancyBboxPatch((x + 0.05, y - 0.05), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#000000", ec="none", alpha=0.10))
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=lw, alpha=alpha))

    def block(x, y, w, h, title, sub, fc, ty=0.62, sy=0.28):
        shadowbox(x, y, w, h, fc)
        ax.text(x + w / 2, y + h * ty, title, ha="center", va="center", color="white", fontsize=10.5, weight="bold")
        if sub: ax.text(x + w / 2, y + h * sy, sub, ha="center", va="center", color="white", fontsize=8.3, alpha=0.95)

    def arrow(p1, p2, color=DATA, style="-|>", ls="-", rad=0.0, lw=1.8):
        ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0,
                                                         connectionstyle=f"arc3,rad={rad}", mutation_scale=14))

    # title band
    ax.text(0.2, 8.05, "DTMF_CHIP", fontsize=17, weight="bold", color="#1a365d")
    ax.text(2.45, 8.07, "physical-design view  |  TSMC 180 nm  |  5,906 cells  |  4 macros  |  71 IO instances  |  546 clock sinks",
            fontsize=10, color=GREY, va="baseline")

    # die and pad ring
    ax.add_patch(FancyBboxPatch((0.2, 0.1), 13.6, 7.6, boxstyle="round,pad=0.02,rounding_size=0.25", fc="#edf2f7", ec=GREY, lw=1.4))
    pad = dict(fc="#cbd5e0", ec="#a0aec0", lw=0.5)
    for k in range(17):
        ax.add_patch(Rectangle((1.05 + k * 0.72, 7.25), 0.42, 0.34, **pad))      # top
        ax.add_patch(Rectangle((1.05 + k * 0.72, 0.21), 0.42, 0.34, **pad))      # bottom
    for k in range(16):
        ax.add_patch(Rectangle((0.3, 1.0 + k * 0.4), 0.34, 0.26, **pad))           # left
        ax.add_patch(Rectangle((13.36, 1.0 + k * 0.4), 0.34, 0.26, **pad))         # right
    for cx, cy in [(0.3, 0.21), (13.3, 0.21), (0.3, 7.15), (13.3, 7.15)]:
        ax.add_patch(Rectangle((cx, cy), 0.4, 0.4, fc="#a0aec0", ec="#718096", lw=0.6))

    # core
    ax.add_patch(FancyBboxPatch((1.0, 0.85), 12.0, 6.25, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec=LOGIC, lw=1.8))
    ax.text(1.2, 6.85, "DTMF_INST  (dtmf_recvr_core)", fontsize=10, weight="bold", color=LOGIC, va="center")

    # blocks
    block(1.4, 5.0, 2.4, 1.5, "SPI_INST", "serial interface", LOGIC, ty=0.82, sy=0.60)
    ax.add_patch(FancyBboxPatch((1.55, 5.08), 2.1, 0.32, boxstyle="round,pad=0.01,rounding_size=0.08", fc="#f6ad55", ec="none"))
    ax.text(2.6, 5.24, "vclk2 to vclk1 crossing", ha="center", va="center", fontsize=7.6, color="#1a202c", weight="bold")
    block(4.3, 5.0, 4.3, 1.5, "TDSP_CORE_INST", "ALU_32  |  MPY_32  |  EXECUTE  |  glue logic", LOGIC)
    block(9.1, 5.0, 2.4, 1.5, "DIGIT_REG_INST", "decoded digit register", LOGIC)
    block(6.9, 3.3, 5.7, 1.3, "TEST_CONTROL_INST", "clock and test muxes  |  2 scan chains, 540 flops", TEST, ty=0.84, sy=0.58)
    for xx, tag, c in [(7.15, "vclk1  7 ns", "#2c5282"), (9.0, "vclk2  14 ns", "#6b46c1")]:
        ax.add_patch(FancyBboxPatch((xx, 3.4), 1.6, 0.26, boxstyle="round,pad=0.01,rounding_size=0.08", fc=c, ec="none"))
        ax.text(xx + 0.8, 3.53, tag, ha="center", va="center", fontsize=7.8, color="white", weight="bold")
    block(1.4, 1.2, 2.2, 1.6, "RAM_256x16", "test RAM macro", MEM)
    block(3.9, 1.2, 2.2, 1.6, "RAM_128x16", "test RAM macro", MEM)
    block(6.4, 1.2, 2.4, 1.6, "ARB_INST", "ROM_512x16 macro", MEM)
    block(9.3, 1.2, 3.3, 1.6, "PLLCLK_INST", "on-chip clock generation", PLL)

    # data arrows: core <-> memories
    arrow((4.7, 5.0), (2.5, 2.82), style="<|-|>", rad=0.18)
    arrow((5.3, 5.0), (5.0, 2.82), style="<|-|>")
    arrow((6.0, 5.0), (7.1, 2.82), style="<|-|>", rad=-0.12)
    ax.text(3.35, 4.0, "memory buses", fontsize=8.5, color=DATA, style="italic", ha="center")
    # clock arrows
    arrow((10.95, 2.82), (10.95, 3.28), color=CLK, ls="--")
    ax.text(11.15, 3.04, "clock", fontsize=8, color=CLK, style="italic", va="center")
    arrow((7.6, 4.62), (6.9, 4.98), color=CLK, ls="--")
    arrow((10.4, 4.62), (10.4, 4.98), color=CLK, ls="--")
    arrow((6.9, 4.0), (3.0, 4.98), color=CLK, ls="--", rad=-0.25)
    # core -> digit register
    arrow((8.6, 5.75), (9.08, 5.75))
    # pad arrows
    arrow((0.82, 5.75), (1.38, 5.75))
    ax.text(0.47, 6.12, "spi in", fontsize=8, color=DATA, ha="center", bbox=dict(fc="white", ec="none", pad=1.5))
    arrow((11.52, 5.75), (13.3, 5.75))
    ax.text(12.4, 6.0, "digit outputs", fontsize=8, color=DATA, ha="center")
    arrow((11.0, 0.58), (11.0, 1.18), color=CLK, ls="--")
    ax.text(11.2, 0.62, "refclk", fontsize=8, color=CLK, va="center")

    # legend and caption
    for k, (label, col, ls) in enumerate([("data", DATA, "-"), ("clock", CLK, "--")]):
        ax.plot([0.3 + k * 1.8, 0.9 + k * 1.8], [-0.35, -0.35], color=col, ls=ls, lw=2)
        ax.text(1.0 + k * 1.8, -0.35, label, fontsize=9, va="center", color="#2d3748")
    for k, (label, col) in enumerate([("standard-cell logic", LOGIC), ("memory macros", MEM), ("PLL macro", PLL), ("test and clock control", TEST)]):
        ax.add_patch(Rectangle((4.2 + k * 2.4, -0.47), 0.3, 0.24, fc=col, ec="none"))
        ax.text(4.6 + k * 2.4, -0.35, label, fontsize=9, va="center", color="#2d3748")
    ax.text(7.0, -0.85, "Simplified functional view of the logical hierarchy; arrows show signal classes, not individual nets.",
            fontsize=8, color=GREY, ha="center", style="italic")
    fig.savefig(os.path.join(OUT, "design_block_diagram.png"), dpi=170, bbox_inches="tight"); plt.close(fig)

flow_overview(); block_diagram()
print("overview charts written")
