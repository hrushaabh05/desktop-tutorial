"""
Monte Carlo simulation: CDCP training programme at Syselec House, Thane (Wagle MIDC).

Simulates 3 years (36 monthly batches) many times. In each run the market is drawn at random:
  * how many local professionals enquire (demand index),
  * how much they can pay (purchasing-power index),
  * their education mix (diploma / graduate / post-graduate),
  * EPI's per-delegate fee, the setup cost and the other cost inputs.

Each enquirer registers only if (a) they intend to act on it, which depends on education, and
(b) their willingness to pay, which depends on education, on whether their employer sponsors
them, and on the purchasing-power index, is at least the course fee. Seats are capped at 20 per
batch: overflow waits for the next batch, and a batch below 4 delegates is postponed. Exam pass
rates, which depend on education, feed word of mouth and so next year's demand.

All inputs are planning assumptions, not EPI's figures. Change them in ASSUMPTIONS below.

Run:  python3 analysis/cdcp_monte_carlo.py   (writes CSV + charts into analysis/output/)
"""
import json
import os

import numpy as np
from scipy.stats import norm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT, exist_ok=True)

N_SIMS = 20_000
SEED = 2026
L = 100_000  # one lakh

ASSUMPTIONS = {
    "price": 55_000,                 # course fee per delegate (excl. GST)
    "capacity": 20,                  # seats per batch
    "min_batch": 4,                  # below this the batch is postponed
    "batches_per_year": 12,
    "base_enquiries_per_month": 75,  # qualified enquiries a month when the demand index = 1
    # Education segments of neighbouring professionals
    "segments": ["Diploma / ITI", "Graduate engineer", "Post-grad / manager"],
    "edu_mix_mean": [0.45, 0.40, 0.15],       # share of enquiries; Dirichlet-varied per run
    "edu_mix_concentration": 40,
    "intent": [0.25, 0.35, 0.40],             # share of enquirers who actually act on it
    "sponsored_share": [0.20, 0.45, 0.65],    # employer pays
    "wtp_self_median": [28_000, 45_000, 65_000],   # self-funded willingness to pay (median)
    "wtp_sponsored_median": 80_000,                 # employer training budgets (median)
    "wtp_sigma": 0.35,                               # lognormal spread across individuals
    "pass_rate": [0.72, 0.88, 0.94],
    "no_show_rate": 0.06,
    "postpone_drop": 0.30,           # share of delegates lost when a batch is postponed
    # Market-wide uncertainty, drawn once per run
    "demand_index_sigma": 0.30,      # lognormal
    "ppi_sigma": 0.15,               # purchasing-power index, lognormal
    "growth_mean": 0.10, "growth_sd": 0.08,   # yearly demand growth
    "word_of_mouth": 1.5,            # demand uplift per point of pass rate above 85%
    # Costs (triangular min / mode / max)
    "epi_fee": (18_000, 22_000, 26_000),
    "catering_kit": (2_500, 3_000, 3_500),
    "batch_fixed": (70_000, 85_000, 1_05_000),   # trainer, marketing, admin per batch run
    "annual_overhead": (6_00_000, 7_00_000, 8_50_000),
    "setup": (15_00_000, 17_50_000, 21_00_000),
    "refresh_y3": 2_00_000,
}


def p_afford(price, median, sigma, ppi):
    """Share of people whose willingness to pay (lognormal) is at least the price."""
    return 1 - norm.cdf((np.log(price) - np.log(median * ppi)) / sigma)


def simulate(a, n=N_SIMS, seed=SEED, price=None, record=True):
    rng = np.random.default_rng(seed)
    price = a["price"] if price is None else price
    tri = lambda t: rng.triangular(*t, size=n)

    demand_idx = rng.lognormal(0, a["demand_index_sigma"], n)
    ppi = rng.lognormal(0, a["ppi_sigma"], n)
    mix = rng.dirichlet(np.array(a["edu_mix_mean"]) * a["edu_mix_concentration"], n)  # n x 3
    epi_fee, cat = tri(a["epi_fee"]), tri(a["catering_kit"])
    batch_fixed, overhead, setup = tri(a["batch_fixed"]), tri(a["annual_overhead"]), tri(a["setup"])
    growth = rng.normal(a["growth_mean"], a["growth_sd"], (n, 3))

    intent = np.array(a["intent"])
    spon = np.array(a["sponsored_share"])
    # Registration probability per enquirer, by segment and funding (n x 3)
    p_self = intent * (1 - spon) * p_afford(price, np.array(a["wtp_self_median"]), a["wtp_sigma"], ppi[:, None])
    p_spon = intent * spon * p_afford(price, a["wtp_sponsored_median"], a["wtp_sigma"], ppi[:, None])

    months = 12 * 3
    seats = np.zeros((n, months))
    profit_y = np.zeros((n, 3))
    delegates_seg = np.zeros((n, 3, 2))  # segment x (self, sponsored), year 1
    passed_y = np.zeros((n, 3)); attended_y = np.zeros((n, 3))
    batches_run = np.zeros((n, 3))
    queue = np.zeros((n, 3, 2))
    wom = np.ones(n)
    level = demand_idx.copy()

    for m in range(months):
        y = m // 12
        if m % 12 == 0 and y > 0:
            pr = passed_y[:, y - 1] / np.maximum(attended_y[:, y - 1], 1)
            wom = np.clip(1 + a["word_of_mouth"] * (pr - 0.85), 0.8, 1.2)
            level = level * (1 + growth[:, y]) * wom
        lam = a["base_enquiries_per_month"] * level[:, None] * mix
        new = np.stack([rng.poisson(lam * p_self), rng.poisson(lam * p_spon)], axis=2)
        want = queue + new
        total = want.sum(axis=(1, 2))
        run = total >= a["min_batch"]
        take = np.minimum(total, a["capacity"])
        frac = np.where(total > 0, take / np.maximum(total, 1), 0)[:, None, None]
        seated = np.where(run[:, None, None], np.floor(want * frac + 0.5), 0)
        # floor+round can exceed capacity by rounding; trim from the largest cell
        over = seated.sum(axis=(1, 2)) - a["capacity"]
        if (over > 0).any():
            flat = seated.reshape(n, -1)
            idx = flat.argmax(axis=1)
            flat[np.arange(n), idx] -= np.maximum(over, 0)
            seated = flat.reshape(n, 3, 2)
        left = want - seated
        # postponed batches lose some people; overflow from a full batch waits
        queue = np.where(run[:, None, None], left, np.floor(left * (1 - a["postpone_drop"])))
        queue = np.floor(queue * 0.9)  # some waiting delegates drift away each month
        att = rng.binomial(seated.sum(axis=(1, 2)).astype(int), 1 - a["no_show_rate"])
        seat_n = seated.sum(axis=(1, 2))
        seats[:, m] = seat_n
        seg_att = seated.sum(axis=2)
        pr_mix = np.where(seat_n[:, None] > 0, seg_att / np.maximum(seat_n[:, None], 1), 0)
        passed = rng.binomial(att, np.clip((pr_mix * np.array(a["pass_rate"])).sum(1), 0, 1))
        passed_y[:, y] += passed; attended_y[:, y] += att
        if y == 0:
            delegates_seg[:, :, :] += seated
        # Registration fees are kept for no-shows (they reschedule); EPI fee is paid per delegate who sits
        revenue = seat_n * price
        cost = att * epi_fee + seat_n * cat + np.where(run, batch_fixed, 0)
        profit_y[:, y] += revenue - cost
        batches_run[:, y] += run

    infl = np.array([1.0, 1.05, 1.10])
    op_profit = profit_y - overhead[:, None] * infl
    investment = setup + a["refresh_y3"]
    net_y1 = op_profit[:, 0] - setup
    net_3y = op_profit.sum(1) - investment

    # payback month: first month cumulative (batch profit - monthly overhead) >= setup
    monthly = np.zeros((n, months))
    # approximate per-month profit from batch seats (recompute deterministically)
    att_ratio = 1 - a["no_show_rate"]
    for m in range(months):
        y = m // 12
        s = seats[:, m]
        monthly[:, m] = s * price - s * att_ratio * epi_fee - s * cat - np.where(s > 0, batch_fixed, 0) \
            - overhead * infl[y] / 12
    cum = np.cumsum(monthly, axis=1)
    paid = cum >= setup[:, None]
    payback = np.where(paid.any(1), paid.argmax(1) + 1, np.nan)

    res = dict(
        demand_idx=demand_idx, ppi=ppi, mix=mix, epi_fee=epi_fee, setup=setup, overhead=overhead,
        batch_fixed=batch_fixed, seats=seats, op_profit=op_profit, net_y1=net_y1, net_3y=net_3y,
        investment=investment, payback=payback, batches_run=batches_run,
        delegates_seg=delegates_seg, pass_rate_y1=passed_y[:, 0] / np.maximum(attended_y[:, 0], 1),
    )
    return res


def pct(x, q):
    return float(np.nanpercentile(x, q))


def summarise(r):
    y1 = r["op_profit"][:, 0]
    seats_y1 = r["seats"][:, :12]
    run_y1 = seats_y1[seats_y1 > 0]
    s = {
        "runs": int(len(y1)),
        "avg_seats_per_batch_run_P10_P50_P90": [pct(seats_y1.sum(1) / np.maximum(r["batches_run"][:, 0], 1), q) for q in (10, 50, 90)],
        "delegates_y1_P10_P50_P90": [pct(seats_y1.sum(1), q) for q in (10, 50, 90)],
        "batches_run_y1_P10_P50_P90": [pct(r["batches_run"][:, 0], q) for q in (10, 50, 90)],
        "y1_operating_profit_L_P5_P50_P95": [pct(y1, q) / L for q in (5, 50, 95)],
        "y1_net_after_setup_L_P5_P50_P95": [pct(r["net_y1"], q) / L for q in (5, 50, 95)],
        "prob_y1_operating_loss": float((y1 < 0).mean()),
        "prob_y1_net_loss": float((r["net_y1"] < 0).mean()),
        "net_3y_L_P5_P50_P95": [pct(r["net_3y"], q) / L for q in (5, 50, 95)],
        "prob_3y_net_loss": float((r["net_3y"] < 0).mean()),
        "roi_3y_P5_P50_P95": [pct(r["net_3y"] / r["investment"], q) for q in (5, 50, 95)],
        "payback_months_P10_P50_P90": [pct(r["payback"], q) for q in (10, 50, 90)],
        "prob_payback_within_12m": float((r["payback"] <= 12).mean()),
        "prob_payback_within_24m": float((r["payback"] <= 24).mean()),
        "prob_no_payback_in_36m": float(np.isnan(r["payback"]).mean()),
        "share_batches_full_y1": float((run_y1 >= 20).mean()),
        "y1_pass_rate_median": pct(r["pass_rate_y1"], 50),
    }
    seg = r["delegates_seg"].mean(0)  # 3 x 2
    s["y1_mean_delegates_by_segment"] = {
        name: {"self_funded": float(seg[i, 0]), "sponsored": float(seg[i, 1])}
        for i, name in enumerate(ASSUMPTIONS["segments"])
    }
    return s


if __name__ == "__main__":
    a = ASSUMPTIONS
    r = simulate(a)
    summary = summarise(r)

    # Price sweep: how purchasing power caps the fee
    prices = np.arange(35_000, 85_001, 5_000)
    sweep = []
    for p in prices:
        rp = simulate(a, n=8_000, seed=7, price=p)
        sweep.append(dict(price=int(p),
                          seats_med=pct(rp["seats"][:, :12].sum(1), 50),
                          y1_op_P10=pct(rp["op_profit"][:, 0], 10) / L,
                          y1_op_P50=pct(rp["op_profit"][:, 0], 50) / L,
                          y1_op_P90=pct(rp["op_profit"][:, 0], 90) / L,
                          net3_P50=pct(rp["net_3y"], 50) / L,
                          prob_3y_loss=float((rp["net_3y"] < 0).mean())))
    summary["price_sweep"] = sweep

    # Sensitivity: spearman rank correlation of each input with 3-year net
    from scipy.stats import spearmanr
    inputs = {
        "Demand (enquiry volume)": r["demand_idx"],
        "Purchasing power": r["ppi"],
        "Share of graduates + post-grads": r["mix"][:, 1] + r["mix"][:, 2],
        "EPI fee per delegate": r["epi_fee"],
        "Setup cost": r["setup"],
        "Annual overhead": r["overhead"],
        "Per-batch fixed cost": r["batch_fixed"],
    }
    summary["sensitivity_spearman_3y_net"] = {k: float(spearmanr(v, r["net_3y"])[0]) for k, v in inputs.items()}

    # Grid: P(3-year net > 0) and median Y1 seats by demand x purchasing-power quintile
    dq = np.digitize(r["demand_idx"], np.quantile(r["demand_idx"], [.2, .4, .6, .8]))
    pq = np.digitize(r["ppi"], np.quantile(r["ppi"], [.2, .4, .6, .8]))
    grid = np.full((5, 5), np.nan); grid_seats = np.full((5, 5), np.nan)
    for i in range(5):
        for j in range(5):
            sel = (dq == i) & (pq == j)
            grid[i, j] = np.median(r["net_3y"][sel]) / L
            grid_seats[i, j] = np.median(r["seats"][sel, :12].sum(1) / np.maximum(r["batches_run"][sel, 0], 1))
    summary["grid_median_3y_net_L"] = grid.round(1).tolist()
    summary["grid_avg_seats"] = grid_seats.round(1).tolist()

    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    np.savez_compressed(os.path.join(OUT, "runs.npz"),
                        **{k: v for k, v in r.items() if isinstance(v, np.ndarray)})
    import csv
    with open(os.path.join(OUT, "runs_sample.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run", "demand_index", "purchasing_power_index", "diploma_share", "graduate_share",
                    "postgrad_share", "epi_fee", "setup", "y1_delegates", "y1_batches_run",
                    "y1_operating_profit", "y1_net_after_setup", "net_3y", "payback_month"])
        for i in range(2000):
            w.writerow([i, round(r["demand_idx"][i], 3), round(r["ppi"][i], 3), *np.round(r["mix"][i], 3),
                        round(r["epi_fee"][i]), round(r["setup"][i]), int(r["seats"][i, :12].sum()),
                        int(r["batches_run"][i, 0]), round(r["op_profit"][i, 0]), round(r["net_y1"][i]),
                        round(r["net_3y"][i]), "" if np.isnan(r["payback"][i]) else int(r["payback"][i])])
    print(json.dumps({k: v for k, v in summary.items() if k not in ("price_sweep",)}, indent=1))
    for s in sweep:
        print(s)
