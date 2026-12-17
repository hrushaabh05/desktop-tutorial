"""Builds charts and the PDF report from analysis/output (run cdcp_monte_carlo.py first)."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
L = 100_000
s = json.load(open(os.path.join(OUT, "summary.json")))
r = np.load(os.path.join(OUT, "runs.npz"))

BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#9aa5b1"
INK, INK2, GRID = "#191919", "#666666", "#e6e9ec"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.titleweight": "bold", "axes.titlesize": 10, "axes.titlecolor": INK, "axes.titlelocation": "left",
})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)


def hist_with_markers(ax, data, color, xlabel, zero=True, zero_label=True, p5_left=True):
    lo, hi = np.percentile(data, [0.5, 99.5])
    ax.hist(data, bins=np.linspace(lo, hi, 60), color=color, edgecolor="white", linewidth=0.6)
    ax.grid(axis="x", visible=False)
    ymax = ax.get_ylim()[1]
    for q, lab in ((5, "P5"), (50, "Median"), (95, "P95")):
        v = np.percentile(data, q)
        ax.axvline(v, color=INK, lw=1, ls=(0, (3, 2)))
        left = q == 5 and p5_left
        ax.text(v, ymax * 0.97, (f"{lab} \n₹{v:.1f} L " if left else f" {lab}\n ₹{v:.1f} L"), va="top",
                ha="right" if left else "left", fontsize=8, color=INK)
    if zero and lo < 0:
        ax.axvline(0, color=ORANGE, lw=2)
        if zero_label:
            ax.text(0, ymax * 0.55, "Break-even ", ha="right", fontsize=8, color=INK,
                    bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlabel(xlabel); ax.set_ylabel("Number of simulated runs")


# 1. 3-year net gain distribution
fig, ax = plt.subplots(figsize=(7.2, 3.1))
hist_with_markers(ax, r["net_3y"] / L, BLUE, "3-year net gain after all investment (₹ lakh)")
ax.set_title("Spread of 3-year outcomes across 20,000 simulated markets")
save(fig, "c1_net3y.png")

# 2. Year-1 operating profit + net after setup (two panels, one axis each)
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))
hist_with_markers(axes[0], r["op_profit"][:, 0] / L, BLUE, "Year 1 operating profit (₹ lakh)", zero_label=False, p5_left=False)
axes[0].set_title("Year 1 operating profit")
hist_with_markers(axes[1], r["net_y1"] / L, BLUE, "Year 1 net after setup cost (₹ lakh)", zero_label=False, p5_left=False)
axes[1].set_title("Year 1 after recovering setup cost"); axes[1].set_ylabel("")
save(fig, "c2_y1.png")

# 3. Seats per batch
seats = r["seats"][:, :12]
avg = seats.sum(1) / np.maximum(r["batches_run"][:, 0], 1)
fig, ax = plt.subplots(figsize=(7.2, 2.6))
ax.hist(avg, bins=np.arange(3.5, 20.6, 0.5), color=BLUE, edgecolor="white", linewidth=0.6)
ax.axvline(5, color=ORANGE, lw=2)
ax.text(5.1, ax.get_ylim()[1] * 0.9, "5 seats = covers all\nrunning costs", fontsize=8, color=INK, va="top")
ax.axvline(12, color=INK, lw=1, ls=(0, (3, 2)))
ax.text(12.1, ax.get_ylim()[1] * 0.9, "12 = earlier\nbase case", fontsize=8, color=INK, va="top")
ax.grid(axis="x", visible=False)
ax.set_xlabel("Average delegates per batch in Year 1 (capacity 20)"); ax.set_ylabel("Number of simulated runs")
ax.set_title("How many seats fill per batch")
save(fig, "c3_seats.png")

# 4. Payback cumulative probability
pb = r["payback"]
months = np.arange(1, 37)
cum = [(pb <= m).mean() * 100 for m in months]
fig, ax = plt.subplots(figsize=(7.2, 2.6))
ax.plot(months, cum, color=BLUE, lw=2)
for m in (12, 24, 36):
    v = (pb <= m).mean() * 100
    ax.plot([m], [v], "o", color=BLUE, ms=6, mec="white", mew=1.5)
    ax.annotate(f"{v:.0f}% by month {m}", (m, v), textcoords="offset points", xytext=(6, -14) if m < 36 else (-6, -14), ha="left" if m < 36 else "right", fontsize=8, color=INK)
ax.set_xlim(0, 37); ax.set_ylim(0, 100); ax.set_xticks([0, 6, 12, 18, 24, 30, 36])
ax.set_xlabel("Months after launch"); ax.set_ylabel("% of runs that have\nrecovered setup cost")
ax.set_title("Chance of having earned back the setup cost, by month")
save(fig, "c4_payback.png")

# 5. Price sweep
sw = s["price_sweep"]
p = np.array([x["price"] for x in sw]) / 1000
p10 = np.array([x["y1_op_P10"] for x in sw]); p50 = np.array([x["y1_op_P50"] for x in sw]); p90 = np.array([x["y1_op_P90"] for x in sw])
fig, ax = plt.subplots(figsize=(7.2, 2.9))
ax.fill_between(p, p10, p90, color=BLUE, alpha=0.18, lw=0, label="P10–P90 range")
ax.plot(p, p50, color=BLUE, lw=2, marker="o", ms=5, mec="white", mew=1.2, label="Median")
ax.axhline(0, color=INK2, lw=0.8)
best = p[np.argmax(p50)]
ax.annotate(f"Best median at ₹{best:.0f}k", (best, p50.max()), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=8, color=INK)
ax.axvline(55, color=ORANGE, lw=1.5, ls=(0, (3, 2)))
ax.text(55.4, p90.max() * 0.98, "Planned ₹55k", fontsize=8, color=INK, va="top")
ax.set_xlabel("Course fee per delegate (₹ thousand, excl. GST)"); ax.set_ylabel("Year 1 operating profit (₹ lakh)")
ax.set_title("What fee the local market can bear")
ax.legend(frameon=False, loc="lower right", fontsize=8)
save(fig, "c5_price.png")

# 6. Grid: demand x purchasing power
g = np.array(s["grid_median_3y_net_L"]); gs = np.array(s["grid_avg_seats"])
cmap = LinearSegmentedColormap.from_list("div", ["#e76624", "#f2f2f2", "#1f5fae"])
fig, ax = plt.subplots(figsize=(7.2, 3.6))
im = ax.imshow(g, cmap=cmap, norm=TwoSlopeNorm(0, vmin=min(g.min(), -1), vmax=g.max()), origin="lower", aspect="auto")
labels = ["Lowest 20%", "Low", "Middle", "High", "Highest 20%"]
ax.set_xticks(range(5), labels); ax.set_yticks(range(5), labels)
ax.set_xlabel("Purchasing power of local professionals →"); ax.set_ylabel("Enquiry volume (demand) →")
ax.grid(False)
for i in range(5):
    for j in range(5):
        dark = abs(g[i, j]) > 0.55 * g.max()
        ax.text(j, i, f"₹{g[i, j]:.0f} L\n{gs[i, j]:.1f} seats", ha="center", va="center", fontsize=7.5,
                color="white" if dark else INK)
ax.set_xticks(np.arange(-.5, 5), minor=True); ax.set_yticks(np.arange(-.5, 5), minor=True)
ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="minor", length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.set_label("Median 3-year net gain (₹ lakh)", color=INK2)
cb.outline.set_visible(False)
ax.set_title("Median 3-year net gain and average seats, by market condition")
save(fig, "c6_grid.png")

# 7. Sensitivity
sens = s["sensitivity_spearman_3y_net"]
items = sorted(sens.items(), key=lambda kv: abs(kv[1]))
fig, ax = plt.subplots(figsize=(7.2, 2.7))
vals = [v for _, v in items]
ax.barh([k for k, _ in items], vals, color=[BLUE if v > 0 else ORANGE for v in vals], height=0.6)
for i, v in enumerate(vals):
    ax.text(v + (0.015 if v >= 0 else -0.015), i, f"{v:+.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=8, color=INK)
ax.axvline(0, color=INK2, lw=0.8); ax.set_xlim(-0.3, 0.9); ax.grid(axis="y", visible=False)
ax.set_xlabel("Rank correlation with 3-year net gain (blue raises profit, orange lowers it)")
ax.set_title("What drives the result")
save(fig, "c7_sens.png")

# 8. Delegates by education and funding (Year 1, mean)
seg = s["y1_mean_delegates_by_segment"]
names = list(seg.keys())
self_f = np.array([seg[n]["self_funded"] for n in names]); spon = np.array([seg[n]["sponsored"] for n in names])
fig, ax = plt.subplots(figsize=(7.2, 2.3))
y = np.arange(len(names))[::-1]
ax.barh(y, spon, color=BLUE, height=0.55, label="Employer-sponsored")
ax.barh(y, self_f, left=spon + 0.6, color=ORANGE, height=0.55, label="Self-funded")
for yi, a_, b_ in zip(y, spon, self_f):
    ax.text(a_ / 2, yi, f"{a_:.0f}", ha="center", va="center", color="white", fontsize=8, fontweight="bold")
    ax.text(a_ + 0.6 + b_ + 0.8, yi, f"{b_:.0f} self-funded  ·  {(a_ + b_):.0f} total", va="center", fontsize=8, color=INK)
ax.set_yticks(y, names); ax.grid(axis="y", visible=False); ax.set_xlim(0, 125)
ax.set_xlabel("Average delegates in Year 1")
ax.legend(frameon=False, loc="lower right", fontsize=8, ncol=1)
ax.set_title("Who fills the seats: education level and who pays")
save(fig, "c8_segments.png")
print("charts written")
