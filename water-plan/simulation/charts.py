"""Draw the report charts from results.json (static PNGs for the PDF)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE / "results.json").read_text())
OUT = HERE / "charts"
OUT.mkdir(exist_ok=True)

TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
S1, S2, S3, S4 = "#257de0", "#f47230", "#00b894", "#f2a600"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "text.color": TEXT, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT, "axes.edgecolor": GRID, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "figure.dpi": 200,
})


def k(x, _=None):
    return f"{x/1000:.0f}k" if abs(x) >= 1000 or x == 0 else f"{x:.0f}"


def dot_whisker(ax, labels, p10, p50, p90, color=S1):
    y = range(len(labels))[::-1]
    for yi, a, m, b in zip(y, p10, p50, p90):
        ax.plot([a, b], [yi, yi], color=color, lw=2, solid_capstyle="round", zorder=2)
        ax.plot([m], [yi], "o", ms=7, color=color, mec="white", mew=1.5, zorder=3)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_formatter(k)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


# 1. Each lever on its own --------------------------------------------------------
names = {"leaks": "Fix tank overflows and leaks", "fixtures": "Low-flow taps and showers",
         "dualflush": "Dual-flush cisterns", "ro_reuse": "Reuse RO reject water",
         "metering": "Per-flat meters and billing", "rainwater": "Rainwater into the sump",
         "greywater": "Greywater recycling for flushing"}
lv = sorted(R["levers"].items(), key=lambda kv: kv[1]["mean"], reverse=True)
fig, ax = plt.subplots(figsize=(7.2, 3.1))
dot_whisker(ax, [names[k_] for k_, _ in lv], [v["p10"] for _, v in lv], [v["p50"] for _, v in lv],
            [v["p90"] for _, v in lv])
for i, (key, v) in enumerate(lv):
    yi = len(lv) - 1 - i
    ax.text(v["p90"] + 900, yi, k(v["p50"]), va="center", fontsize=8, color=TEXT2)
    if key == "greywater":
        ax.text(v["p90"] + 7500, yi, f"(≈{k(v['if_feasible_p50'])} if feasible; 50% odds)",
                va="center", fontsize=8, color=TEXT2)
    if key == "metering":
        ax.text(v["p90"] + 7500, yi, "(0 if not adopted; 30% chance)", va="center", fontsize=8, color=TEXT2)
    if key == "rainwater":
        ax.text(v["p90"] + 7500, yi, "(annual average; monsoon only)", va="center", fontsize=8, color=TEXT2)
ax.set_xlim(0, 112_000)
ax.set_xlabel("Litres per day saved or supplied (dot = median, line = 10th–90th percentile)")
fig.tight_layout()
fig.savefig(OUT / "levers.png")

# 2. Tanker need by portfolio, three scenarios --------------------------------------
scen = ["Today's conditions", "Moderate scarcity", "Severe scarcity"]
ports = list(R["scenarios"][scen[0]].keys())
fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.9), sharey=True)
for ax, sc in zip(axes, scen):
    d = R["scenarios"][sc]
    dot_whisker(ax, ports, [d[p]["tanker_p10"] for p in ports], [d[p]["tanker_p50"] for p in ports],
                [d[p]["tanker_p90"] for p in ports])
    ax.axvline(30_000, color=TEXT2, lw=1, ls=(0, (3, 3)), zorder=1)
    ax.set_title(sc, fontsize=9, color=TEXT, loc="left")
    ax.set_xlim(-2_000, 105_000)
axes[0].text(32_000, 3.5, "today: 30k", fontsize=7.5, color=TEXT2)
axes[1].set_xlabel("Tanker water needed, L/day (annual average)")
fig.tight_layout()
fig.savefig(OUT / "portfolios.png")

# 3. Month by month, moderate scarcity (mean of all runs) ----------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
series = [("Baseline (do nothing)", S1), ("B. A + fittings and metering", S2),
          ("C. B + rainwater harvesting", S3), ("D. C + greywater recycling", S4)]
fig, ax = plt.subplots(figsize=(7.2, 2.9))
for name, col in series:
    ax.plot(months, R["monthly"][name]["mean"], color=col, lw=2, label=name, marker="o", ms=4,
            mec="white", mew=1)
ax.yaxis.set_major_formatter(k)
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.tick_params(axis="x", colors=TEXT2)
ax.set_ylabel("Tanker L/day (average of runs)")
ax.axvspan(4.5, 8.5, color="#f3f6fa", zorder=0)
ax.text(6.5, 66_000, "monsoon", ha="center", fontsize=8, color=TEXT2)
ax.set_ylim(0, 72_000)
ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.13))
fig.tight_layout()
fig.savefig(OUT / "monthly.png")

# 4. Sensitivity of portfolio B --------------------------------------------------------
lab = {"meter_ok": "Metering adopted", "demand": "Total demand", "meter_saving": "Saving from metering",
       "supply_cut": "Size of municipal cut", "fixture_saving": "Saving per low-flow fitting",
       "loss_frac": "Leak and overflow loss today", "fixture_adoption": "Flats fitting low-flow taps",
       "flush_adoption": "Flats fitting dual flush", "loss_recovered": "Share of losses fixed",
       "flush_saving": "Saving per dual flush"}
sens = sorted(R["sensitivity_B_moderate"].items(), key=lambda kv: -abs(kv[1]))[:8][::-1]
fig, ax = plt.subplots(figsize=(7.2, 2.7))
vals = [v for _, v in sens]
ax.barh([lab.get(k_, k_) for k_, _ in sens], vals, color=[S2 if v > 0 else S1 for v in vals], height=0.6)
for i, v in enumerate(vals):
    ax.text(v + (0.01 if v > 0 else -0.01), i, f"{v:+.2f}", va="center", ha="left" if v > 0 else "right",
            fontsize=8, color=TEXT2)
ax.axvline(0, color=TEXT2, lw=0.8)
ax.set_xlim(-0.6, 0.45)
ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.set_xlabel("Rank correlation with tanker need (left = cuts tankers, right = raises them)")
fig.tight_layout()
fig.savefig(OUT / "sensitivity.png")
print("ok")
