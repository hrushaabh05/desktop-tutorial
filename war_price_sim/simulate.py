#!/usr/bin/env python3
"""Monte Carlo: US price effects of a hypothetical US declaration of war on South American countries.

    python3 simulate.py [--draws 100000] [--seed 2026]

For each random draw and product:
  1. Every country gets two correlated random losses: goods it stops selling to the US
     (embargo) and goods it stops exporting to anyone (blockade, damage).
  2. Supply lost to the US = fungibility * world loss + (1 - fungibility) * US-specific loss,
     less whatever inventories absorb.
  3. Constant-elasticity market clearing turns lost supply into a price:
     P1/P0 = ((1 - demand_drop) / (1 - loss)) ** (1 / (demand_el + supply_el))
  4. Freight, insurance, oil-driven shipping cost and a trading risk premium are added.
  5. Pass-through converts the commodity change into a shelf-price change.
All changes are relative to the same day without a war, not to a forecast.
"""
import argparse, csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = ["BRA", "COL", "CHL", "PER", "ECU", "ARG", "VEN", "BOL", "URY", "PRY", "GUY"]
# embargo / outage: median loss for a country at war and for a neutral neighbour.
# freight: median rise in shipping+insurance. panic: mean trading premium. drag: mean demand drop.
SCENARIOS = {
    "two":       dict(label="Colombia and Venezuela", at_war=["COL", "VEN"],
                      neutral_embargo=.06, neutral_outage=.02, freight=.12, panic=.03, drag=.003),
    "andean":    dict(label="Andes and Venezuela", at_war=["COL", "VEN", "ECU", "PER", "BOL"],
                      neutral_embargo=.12, neutral_outage=.04, freight=.25, panic=.05, drag=.006),
    "continent": dict(label="All of South America", at_war=C,
                      neutral_embargo=.0, neutral_outage=.0, freight=.45, panic=.08, drag=.012),
}
WAR_EMBARGO, WAR_OUTAGE = .92, .25
HORIZONS = {"m3": dict(label="3 months", el=1.0, unfung=1.0, buf=1.0, panic=1.0, outage=1.0),
            "m12": dict(label="12 months", el=2.0, unfung=.65, buf=.3, panic=.3, outage=.8)}
MAX_MULT = 10.0  # price ceiling (10x): rationing or substitution would take over

def load(path=os.path.join(HERE, "products.csv")):
    text = {"id", "name", "retail_item", "group", "grade", "source"}
    with open(path) as f:
        return [{k: (v if k in text else float(v)) for k, v in r.items()} for r in csv.DictReader(f)]

def sigmoid_around(median, sd, z):
    """Random share in (0,1) with the given median; z is standard normal."""
    m = np.clip(median, 1e-4, 1 - 1e-4)
    return 1 / (1 + np.exp(-(np.log(m / (1 - m)) + sd * z)))

def clear_market(loss, demand_drop, elasticity):
    return (1 / elasticity) * (np.log1p(-demand_drop) - np.log1p(-np.minimum(loss, .97)))

def run(products, scen, hor, n, seed, el_mult=1.0, unfung_mult=1.0, embargo=WAR_EMBARGO, outage=WAR_OUTAGE):
    s, h = SCENARIOS[scen], HORIZONS[hor]
    g = np.random.default_rng(seed)
    sev = g.standard_normal(n)                     # shared war severity
    corr = lambda k=None, rho=.5: np.sqrt(rho) * (sev if k is None else sev[:, None]) + \
        np.sqrt(1 - rho) * g.standard_normal(n if k is None else (n, k))
    war = np.array([c in s["at_war"] for c in C])
    out = sigmoid_around(np.where(war, outage, max(s["neutral_outage"], 1e-4)) * h["outage"], .8, corr(len(C)))
    emb = sigmoid_around(np.where(war, embargo, max(s["neutral_embargo"], 1e-4)), .8, corr(len(C)))
    us_cut = 1 - (1 - out) * (1 - emb)             # neither shipped elsewhere nor to the US
    freight = s["freight"] * np.exp(.5 * corr())
    drag = s["drag"] * np.exp(.6 * corr())
    panic = s["panic"] * h["panic"] * g.gamma(2, .5, n)
    res, d_oil = {}, None
    for p in sorted(products, key=lambda p: p["id"] != "crude"):   # oil first: it moves freight
        w = np.array([p["w_" + c] for c in C]); u = np.array([p["us_" + c] for c in C])
        L_world = out @ w
        L_us = p["import_dep"] * (us_cut @ u) if p["import_dep"] else L_world
        unf = np.clip((1 - p["fungibility"]) * h["unfung"] * unfung_mult * np.exp(.2 * g.standard_normal(n)), 0, 1)
        buf = np.clip(p["buffer"] * h["buf"] * g.uniform(.5, 1.5, n), 0, .9)
        loss = (unf * L_us + (1 - unf) * L_world) * (1 - buf)
        el = (p["demand_el"] + p["supply_el"]) * h["el"] * el_mult * np.exp(.4 * g.standard_normal(n))
        lp = clear_market(loss, drag * p["cyclical"], el)
        if p["exchange_traded"]: lp = lp + panic
        lp = np.minimum(lp, np.log(MAX_MULT))
        if d_oil is None: d_oil = np.expm1(lp)
        ship = np.maximum(freight + .3 * np.maximum(d_oil, 0), 0)
        d = np.expm1(np.minimum(lp + np.log1p(p["freight_share"] * ship), np.log(MAX_MULT)))
        pt = np.clip(p["passthrough"] * (1 if hor == "m3" else 1.15) * np.exp(.25 * g.standard_normal(n)), 0, 1)
        res[p["id"]] = dict(commodity=d, retail=d * pt, loss=loss)
    return res

def summary(x):
    q = np.percentile(x, [5, 25, 50, 75, 95])
    return dict(p5=q[0], p25=q[1], p50=q[2], p75=q[3], p95=q[4], mean=float(x.mean()),
                p_up10=float((x > .10).mean()), p_up25=float((x > .25).mean()), p_double=float((x > 1).mean()))

def backtest(products, n, seed):
    """Feed two known oil supply losses through the same market-clearing equation."""
    g = np.random.default_rng(seed); p = next(q for q in products if q["id"] == "crude")
    out = []
    for name, loss, actual in [("Gulf War, Jul-Oct 1990", .07, 36 / 17 - 1),
                               ("Hormuz closure, Feb-Mar 2026", 10.1 / 107.1, 103.84 / 70.84 - 1)]:
        el = (p["demand_el"] + p["supply_el"]) * np.exp(.4 * g.standard_normal(n))
        L = loss * (1 - p["buffer"] * g.uniform(.5, 1.5, n))
        x = np.expm1(clear_market(L, 0, el))
        out.append(dict(event=name, world_loss=loss, actual=actual, percentile=float((x < actual).mean()), **summary(x)))
    return out

def main():
    a = argparse.ArgumentParser(); a.add_argument("--draws", type=int, default=100_000)
    a.add_argument("--seed", type=int, default=2026); a = a.parse_args()
    prods = load(); rows = []
    for sc in SCENARIOS:
        for ho in HORIZONS:
            r = run(prods, sc, ho, a.draws, a.seed)
            for p in prods:
                for m in ("commodity", "retail"):
                    rows.append(dict(scenario=sc, horizon=ho, id=p["id"], product=p["name"], retail_item=p["retail_item"],
                                     group=p["group"], grade=p["grade"], measure=m,
                                     median_supply_lost=float(np.median(r[p["id"]]["loss"])),
                                     p_hit_ceiling=float((r[p["id"]]["commodity"] > MAX_MULT - 1.001).mean()),
                                     **summary(r[p["id"]][m])))
    sens = []
    for lab, kw in [("Base case", {}), ("Elasticities halved", dict(el_mult=.5)), ("Elasticities doubled", dict(el_mult=2)),
                    ("Rerouting much easier", dict(unfung_mult=.5)), ("Leaky embargo (60%)", dict(embargo=.6)),
                    ("Heavy export damage (50%)", dict(outage=.5)), ("No export damage", dict(outage=1e-4))]:
        r = run(prods, "continent", "m3", a.draws, a.seed, **kw)
        sens += [dict(case=lab, id=p["id"], commodity_p50=float(np.median(r[p["id"]]["commodity"])),
                      retail_p50=float(np.median(r[p["id"]]["retail"]))) for p in prods]
    bt = backtest(prods, a.draws, a.seed)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    for name, data in [("summary", rows), ("sensitivity", sens), ("backtest", bt)]:
        with open(os.path.join(HERE, "results", name + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader()
            w.writerows({k: (round(v, 4) if isinstance(v, float) else v) for k, v in d.items()} for d in data)
    for sc in SCENARIOS:
        print(f"\n{SCENARIOS[sc]['label']} - 3 months, {a.draws:,} draws (median, 90% range)")
        t = {(x["id"], x["measure"]): x for x in rows if x["scenario"] == sc and x["horizon"] == "m3"}
        t12 = {(x["id"], x["measure"]): x for x in rows if x["scenario"] == sc and x["horizon"] == "m12"}
        for p in sorted(prods, key=lambda p: -t[p["id"], "commodity"]["p50"]):
            c, r = t[p["id"], "commodity"], t[p["id"], "retail"]
            print(f"  {p['name']:20}{c['p50']:+7.0%} ({c['p5']:+.0%} to {c['p95']:+.0%})".ljust(48) +
                  f"{p['retail_item']:32}{r['p50']:+6.1%} ({r['p5']:+.0%} to {r['p95']:+.0%})  12m {t12[p['id'],'commodity']['p50']:+.0%}")
    print("\nBacktest on oil")
    for b in bt: print(f"  {b['event']}: lost {b['world_loss']:.1%}; model {b['p50']:+.0%} ({b['p5']:+.0%} to {b['p95']:+.0%}); actual {b['actual']:+.0%} (percentile {b['percentile']:.0%})")

if __name__ == "__main__":
    main()
