"""Monte Carlo model of water self-reliance strategies for a 360-flat, two-tower society.

Every uncertain input is drawn from a range (see PARAMS below). The same random draws are
shared across portfolios (common random numbers), so differences between portfolios come
from the strategies, not from luck. Sensiblue is modelled as disinfection only: it saves
no water in this model.

Run:  python3 water_mc.py  -> writes results.json and charts/*.png next to this file.
"""
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent
N = 20_000
rng = np.random.default_rng(20261216)

# ---------------------------------------------------------------- baseline ----
FLATS = 360
TANKER_NOW = 30_000                       # L/day, as supplied today
D_NOMINAL = 300_000                       # L/day, from the technical assessment
MUNICIPAL = D_NOMINAL - TANKER_NOW        # 270,000 L/day municipal (BMC) supply
DAYS = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# Mumbai monsoon pattern: share of annual rainfall by month (approximate).
RAIN_SHARE = np.array([0, 0, 0, 0, 0.01, 0.21, 0.35, 0.24, 0.14, 0.04, 0.01, 0])
# Municipal cuts lift once the lakes refill (assumed Aug-Sep); applied in the other months.
CUT_MONTHS = np.array([1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1], dtype=float)

# Share of domestic use by purpose (IS 1172 breakdown of 135 L/person/day).
USE = {"bathing": 55, "clothes": 20, "flushing": 30, "utensils": 10, "cleaning": 10, "cooking": 5, "drinking": 5}
TOTAL = sum(USE.values())
SH = {k: v / TOTAL for k, v in USE.items()}


def tri(lo, mode, hi, n=N):
    return rng.triangular(lo, mode, hi, n)


def uni(lo, hi, n=N):
    return rng.uniform(lo, hi, n)


def bern(p, n=N):
    return (rng.random(n) < p).astype(float)


# ---------------------------------------------------- uncertain inputs (shared) ----
P = {
    "demand": tri(285_000, 300_000, 315_000),
    # 1. Fix overflows and leaks
    "loss_frac": uni(0.02, 0.08),            # share of supply lost to tank overflow and leaks today
    "loss_recovered": uni(0.6, 0.9),         # share of that loss stopped by repairs
    # 2. Low-flow taps and showers (aerators, flow restrictors)
    "fixture_saving": uni(0.15, 0.30),       # saving on bathing + utensil water where fitted
    "fixture_adoption": uni(0.5, 0.9),
    # 3. Dual-flush cisterns / flush-volume reduction
    "flush_saving": uni(0.20, 0.40),
    "flush_adoption": uni(0.3, 0.7),
    # 4. Reuse RO reject water for mopping and flushing
    "ro_share": uni(0.3, 0.8),               # flats with an RO purifier
    "ro_output": uni(10, 20),                # L of RO water per flat per day
    "ro_recovery": uni(0.25, 0.40),          # RO product / RO feed
    "ro_capture": uni(0.3, 0.7),             # share of reject actually reused
    # 5. Per-flat metering and volumetric billing
    "meter_ok": bern(0.7),                   # committee adopts and enforces it
    "meter_saving": uni(0.03, 0.12),
    # 6. Rainwater harvesting into the sump (after sealing the sewage ingress)
    "rain_mm": tri(1_500, 2_300, 3_200),     # annual rainfall
    "roof_m2": uni(1_500, 2_500),            # two tower roofs
    "roof_coef": uni(0.80, 0.90),
    "paved_m2": uni(1_000, 3_000),           # podium and paved areas
    "paved_coef": uni(0.50, 0.70),
    "capture_eff": uni(0.5, 0.85),           # storage overflow on heavy days, first flush
    "rain_ok": bern(0.8),                    # sewage ingress sealed and water passes tests
    # 7. Greywater recycling (bath and laundry water -> treated -> flushing)
    "grey_ok": bern(0.5),                    # separate drains and space for a plant are feasible
    "grey_capacity": uni(40_000, 80_000),    # L/day plant capacity
    "grey_uptime": uni(0.75, 0.95),
    "grey_collect": uni(0.5, 0.8),           # share of bath + laundry water that can be collected
    # Tanker price, for the money estimate only (assumption: Rs 1,500-4,000 per 10,000 L)
    "tanker_rs_per_l": uni(0.15, 0.40),
}

SCENARIOS = {
    "Today's conditions": (0.00, 0.00),
    "Moderate scarcity": (0.10, 0.15),
    "Severe scarcity": (0.20, 0.30),
}
SCEN_CUT = {k: uni(*v) for k, v in SCENARIOS.items()}
# A mixed future: 50% like today, 35% moderate, 15% severe years.
pick = rng.choice(3, size=N, p=[0.50, 0.35, 0.15])
SCEN_CUT["Mixed future"] = np.choose(pick, [SCEN_CUT[k] for k in SCENARIOS])

LEVERS = ["leaks", "fixtures", "dualflush", "ro_reuse", "metering", "rainwater", "greywater"]
PORTFOLIOS = {
    "Baseline (do nothing)": [],
    "A. Quick wins": ["leaks", "fixtures", "ro_reuse"],
    "B. A + fittings and metering": ["leaks", "fixtures", "ro_reuse", "dualflush", "metering"],
    "C. B + rainwater harvesting": ["leaks", "fixtures", "ro_reuse", "dualflush", "metering", "rainwater"],
    "D. C + greywater recycling": ["leaks", "fixtures", "ro_reuse", "dualflush", "metering", "rainwater", "greywater"],
}


def simulate(levers, cut):
    """Return monthly arrays (N x 12) of L/day: own supply, tanker need, plus demand after savings."""
    d = P["demand"].copy()
    on = set(levers)
    savings = np.zeros(N)
    if "leaks" in on:
        s = d * P["loss_frac"] * P["loss_recovered"]
        savings += s
    use = d - savings
    if "fixtures" in on:
        savings += use * (SH["bathing"] + SH["utensils"]) * P["fixture_saving"] * P["fixture_adoption"]
    flush = use * SH["flushing"]
    if "dualflush" in on:
        cut_flush = flush * P["flush_saving"] * P["flush_adoption"]
        savings += cut_flush
        flush = flush - cut_flush
    if "ro_reuse" in on:
        reject = P["ro_output"] * (1 / P["ro_recovery"] - 1)
        savings += FLATS * P["ro_share"] * reject * P["ro_capture"]
    if "metering" in on:
        savings += (d - savings) * P["meter_saving"] * P["meter_ok"]
    need = d - savings                                  # L/day still to be supplied

    grey = np.zeros(N)
    if "greywater" in on:
        generated = need * (SH["bathing"] + SH["clothes"]) * P["grey_collect"]
        grey = np.minimum.reduce([P["grey_capacity"] * P["grey_uptime"], generated, flush]) * P["grey_ok"]

    rain = np.zeros((N, 12))
    if "rainwater" in on:
        litres_per_mm = P["roof_m2"] * P["roof_coef"] + P["paved_m2"] * P["paved_coef"]   # 1 mm on 1 m2 = 1 L
        annual = P["rain_mm"] * litres_per_mm * P["capture_eff"] * P["rain_ok"]
        rain = annual[:, None] * RAIN_SHARE[None, :] / DAYS[None, :]
        rain = np.minimum(rain, (need - grey)[:, None])

    municipal = MUNICIPAL * (1 - cut[:, None] * CUT_MONTHS[None, :])
    gap = need[:, None] - grey[:, None] - rain - municipal
    tanker = np.clip(gap, 0, None)
    return {"need": need, "savings": savings, "grey": grey, "rain": rain, "tanker": tanker}


def annual_avg(monthly):
    return (monthly * DAYS).sum(axis=1) / DAYS.sum()


def pct(x, q):
    return float(np.percentile(x, q))


results = {"N": N, "scenarios": {}, "levers": {}, "monthly": {}}

# Each lever on its own, today's conditions (savings and own supply in L/day, annual average)
for lv in LEVERS:
    base = simulate([], SCEN_CUT["Today's conditions"])
    r = simulate([lv], SCEN_CUT["Today's conditions"])
    gain = (base["need"] - r["need"]) + r["grey"] + annual_avg(r["rain"])
    results["levers"][lv] = {"p10": pct(gain, 10), "p50": pct(gain, 50), "p90": pct(gain, 90), "mean": float(gain.mean())}
    if lv == "greywater":
        ok = P["grey_ok"] == 1
        results["levers"][lv]["if_feasible_p50"] = pct(gain[ok], 50)

for sc, cut in SCEN_CUT.items():
    results["scenarios"][sc] = {}
    for name, levers in PORTFOLIOS.items():
        r = simulate(levers, cut)
        t = annual_avg(r["tanker"])
        own = r["grey"] + annual_avg(r["rain"])
        external_cut = 1 - (r["need"] - own) / P["demand"]          # fall in water bought or piped in
        months_with_tanker = (r["tanker"] > 1).sum(axis=1)
        results["scenarios"][sc][name] = {
            "tanker_p10": pct(t, 10), "tanker_p50": pct(t, 50), "tanker_p90": pct(t, 90),
            "p_no_tanker_year": float((months_with_tanker == 0).mean()),
            "p_tanker_below_15k": float((t < 15_000).mean()),
            "months_p50": pct(months_with_tanker, 50),
            "own_share_p50": pct(own / r["need"], 50),
            "external_cut_p10": pct(external_cut, 10), "external_cut_p50": pct(external_cut, 50),
            "external_cut_p90": pct(external_cut, 90),
            "savings_p50": pct(P["demand"] - r["need"], 50),
            "tanker_rs_lakh_p50": pct(t * 365 * P["tanker_rs_per_l"] / 1e5, 50),
        }
        if sc == "Moderate scarcity":
            results["monthly"][name] = {
                "p50": [pct(r["tanker"][:, m], 50) for m in range(12)],
                "p10": [pct(r["tanker"][:, m], 10) for m in range(12)],
                "p90": [pct(r["tanker"][:, m], 90) for m in range(12)],
                "mean": [float(r["tanker"][:, m].mean()) for m in range(12)],
            }

# Avoided tanker spend vs baseline, moderate scarcity (common random numbers -> paired difference)
base_t = annual_avg(simulate([], SCEN_CUT["Moderate scarcity"])["tanker"])
results["avoided_spend_moderate"] = {}
for name, levers in PORTFOLIOS.items():
    t = annual_avg(simulate(levers, SCEN_CUT["Moderate scarcity"])["tanker"])
    rs = (base_t - t) * 365 * P["tanker_rs_per_l"] / 1e5
    results["avoided_spend_moderate"][name] = {"p10": pct(rs, 10), "p50": pct(rs, 50), "p90": pct(rs, 90)}

# Sensitivity: which inputs move portfolio B's tanker need most (moderate scarcity)?
def rank(x):
    return np.argsort(np.argsort(x))

tb = annual_avg(simulate(PORTFOLIOS["B. A + fittings and metering"], SCEN_CUT["Moderate scarcity"])["tanker"])
inputs = dict(P)
inputs["supply_cut"] = SCEN_CUT["Moderate scarcity"]
results["sensitivity_B_moderate"] = {
    k: float(np.corrcoef(rank(v), rank(tb))[0, 1]) for k, v in inputs.items()
    if k != "tanker_rs_per_l" and np.std(v) > 0
}

(OUT / "results.json").write_text(json.dumps(results, indent=2))
print(json.dumps({k: results[k] for k in ("levers",)}, indent=1))
for sc in results["scenarios"]:
    print("\n==", sc)
    for name, v in results["scenarios"][sc].items():
        print(f"{name:32s} tanker P50 {v['tanker_p50']:8.0f} [{v['tanker_p10']:7.0f}-{v['tanker_p90']:7.0f}]"
              f"  P(no tanker yr) {v['p_no_tanker_year']:.2f}  P(<15k) {v['p_tanker_below_15k']:.2f}"
              f"  months {v['months_p50']:.0f}  ext cut {v['external_cut_p50']:.3f}  own {v['own_share_p50']:.3f}")
print(json.dumps(results["avoided_spend_moderate"], indent=1))
