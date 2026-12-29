#!/usr/bin/env python3
"""Monte Carlo: price effects of a hypothetical US declaration of war on Cuba.

    python3 simulate_cuba.py [--draws 100000] [--seed 2026]

Cuba sells the US almost nothing, so the main channel is not lost Cuban goods but the two
sea lanes beside it (Straits of Florida, Yucatan Channel), which carry US Gulf trade.
Goods stuck in the Gulf become scarcer abroad and more plentiful at home, so some US prices fall.

  D = share of Gulf sea trade lost over the period, after convoys and detours
  F = rise in freight and insurance cost for ships using the lanes
Every constant marked (est) is judgement, not data.
"""
import argparse, csv, os
import numpy as np
from simulate import HERE, clear_market, sigmoid_around, summary

# lost: median D. freight: median F. fear: mean oil risk premium. All (est).
SCENARIOS = {
    "open":     dict(label="Shipping lanes stay open", lost=.003, freight=.10, fear=.01),
    "harassed": dict(label="Ships attacked or delayed", lost=.07, freight=.45, fear=.04),
    "shut":     dict(label="Lanes mostly shut", lost=.35, freight=1.20, fear=.10),
}
HORIZONS = {"m3": dict(lost=1.0, freight=1.0, fear=1.0, el=1.0), "m12": dict(lost=.3, freight=.4, fear=.3, el=2.0)}

GULF_OIL_EXPORTS = 10.6      # mb/d crude + fuels, EIA September 2026 via Fortune
WORLD_OIL = 103.0            # mb/d (est)
US_OIL_USE = 20.3            # mb/d (est)
GULF_LNG = .94               # share of US LNG leaving from the Gulf, White House via Fortune
US_LNG_WORLD_SHARE = .30     # Wood Mackenzie, Jan-Aug 2026 (EIA: 26% in 2025)
SFL_FUEL_FROM_GULF = .75      # Port Everglades; .73 of it assumed hard to replace (est)
LNG_SHARE_US_GAS = .16       # share of US gas output exported as LNG (est)
CUBA_COBALT = 2000 / 310000  # USGS MCS 2026, mine output 2025
CUBA_NICKEL = 25240 / 3.9e6  # Moa joint venture 2025 / USGS world output
STILL_RUNNING = .20          # share of that 2025 output not already stopped (est); Moa halted June 2026
CUBA_CHICKEN = .006          # US chicken sold to Cuba as share of US output by value (est from $193m, Jan-Aug 2025)

ITEMS = [  # id, name, where, grade, note
    ("cigars", "Cuban cigars", "abroad", "C", "Blockade stops exports. Not legal to sell in the US"),
    ("lng", "Liquefied natural gas", "abroad", "B", "US Gulf cargoes delayed"),
    ("oil", "Crude oil, world price", "abroad", "B", "US Gulf exports delayed, plus a fear premium"),
    ("sflgas", "Gasoline, southeast Florida", "us", "B", "Fuel arrives by sea through the Straits"),
    ("bananas", "Bananas", "us", "C", "Many land at Gulf and Florida ports"),
    ("coffee", "Ground coffee", "us", "C", "Beans land at New Orleans, Houston and Florida"),
    ("goods", "Imported goods in containers", "us", "C", "Freight and insurance cost, Gulf share only"),
    ("nickel", "Nickel", "both", "A", "Cuba is under 1% of supply and mostly stopped already"),
    ("cobalt", "Cobalt", "both", "A", "Cuba is under 1% of supply and mostly stopped already"),
    ("gasoline", "Gasoline, US average", "us", "C", "Dearer world oil against fuel stuck at home"),
    ("chicken", "Chicken", "us", "B", "Sales to Cuba end, leaving slightly more at home"),
    ("corn", "Corn, US farm price", "us", "C", "Gulf grain exports delayed"),
    ("soy", "Soybeans, US farm price", "us", "C", "Gulf grain exports delayed"),
    ("natgas", "Natural gas, US", "us", "B", "LNG exports delayed, leaving more at home"),
]

def run(scen, hor, n, seed, el_mult=1.0, trapped=None):
    """trapped: fixed 0-1 weight on 'stuck at home' pricing; default is random 0.2-0.8 (est)."""
    s, h = SCENARIOS[scen], HORIZONS[hor]
    g = np.random.default_rng(seed); sev = g.standard_normal(n)
    corr = lambda: np.sqrt(.6) * sev + np.sqrt(.4) * g.standard_normal(n)
    el = lambda e: e * h["el"] * el_mult * np.exp(.4 * g.standard_normal(n))
    D = sigmoid_around(s["lost"] * h["lost"], .8, corr())
    F = s["freight"] * h["freight"] * np.exp(.5 * corr())
    fear = s["fear"] * h["fear"] * g.gamma(2, .5, n)
    seg = g.uniform(.2, .8, n) if trapped is None else np.full(n, trapped)
    halt = sigmoid_around(.92, .8, corr())                          # Cuban exports stopped
    scarcity = lambda loss, e: clear_market(loss, 0, el(e))         # log price rise
    glut = lambda extra, e: -np.log1p(extra) / el(e)                # log price fall
    lp = {}
    lp["oil"] = scarcity(GULF_OIL_EXPORTS * D / WORLD_OIL * .92, .20) + fear
    us_oil = (1 - seg) * lp["oil"] + seg * glut(GULF_OIL_EXPORTS * D / US_OIL_USE * .7, .30)
    crude_part = .5 * np.exp(.15 * g.standard_normal(n))            # crude share of pump price (est)
    gas = np.expm1(us_oil) * crude_part
    lp["gasoline"] = np.log1p(gas)
    lp["sflgas"] = np.log1p(gas + np.expm1(scarcity(SFL_FUEL_FROM_GULF * .73 * D, .45)) * .6 + .02 * F)
    lp["lng"] = scarcity(US_LNG_WORLD_SHARE * GULF_LNG * D * .9, .40)
    lp["natgas"] = glut(LNG_SHARE_US_GAS * GULF_LNG * D * .8, .35)
    for k, port, stay, e, fr, share in [("bananas", .45, .40, .70, .25, .45), ("coffee", .45, .30, .45, .05, .30),
                                        ("goods", .15, .15, 1.0, .06, .60)]:   # port share, not reroutable, elasticity, freight share, pass-through (est)
        lp[k] = np.log1p(np.expm1(scarcity(port * stay * D, e) + np.log1p(fr * port * F)) * share)
    lp["corn"], lp["soy"] = seg * glut(.10 * .7 * D, .30), seg * glut(.24 * .7 * D, .35)
    lp["nickel"] = scarcity(CUBA_NICKEL * STILL_RUNNING * halt, .30)
    lp["cobalt"] = scarcity(CUBA_COBALT * STILL_RUNNING * halt, .30)
    lp["chicken"] = glut(CUBA_CHICKEN * halt, .60)
    lp["cigars"] = scarcity(.7 * halt * (1 - g.uniform(.1, .5, n) * (1 if hor == "m3" else .3)), 1.5 / h["el"] ** .5)
    return {k: np.expm1(v) for k, v in lp.items()} | {"_D": D}

def main():
    a = argparse.ArgumentParser(); a.add_argument("--draws", type=int, default=100_000)
    a.add_argument("--seed", type=int, default=2026); a = a.parse_args(); rows = []
    for sc in SCENARIOS:
        for ho in HORIZONS:
            r = run(sc, ho, a.draws, a.seed)
            rows += [dict(scenario=sc, horizon=ho, id=i, item=nm, where=wh, grade=gr, why=why,
                          p_fall=float((r[i] < 0).mean()), **summary(r[i])) for i, nm, wh, gr, why in ITEMS]
    sens = []
    for lab, kw in [("Base case", {}), ("Elasticities halved", dict(el_mult=.5)), ("Elasticities doubled", dict(el_mult=2)),
                    ("Little gets stuck at home", dict(trapped=.1)), ("Nearly all gets stuck at home", dict(trapped=.9))]:
        r = run("shut", "m3", a.draws, a.seed, **kw)
        sens.append(dict(case=lab, **{i: float(np.median(r[i])) for i in ("oil", "gasoline", "sflgas", "natgas", "lng")}))
    for name, data in [("cuba_summary", rows), ("cuba_sensitivity", sens)]:
        with open(os.path.join(HERE, "results", name + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader()
            w.writerows({k: (round(v, 4) if isinstance(v, float) else v) for k, v in d.items()} for d in data)
    print(f"{'3 months, ' + format(a.draws, ',') + ' draws':34}" + "".join(f"{s['label']:>30}" for s in SCENARIOS.values()))
    t = {(x["scenario"], x["horizon"], x["id"]): x for x in rows}
    for i, nm, wh, *_ in ITEMS:
        c = [t[s, "m3", i] for s in SCENARIOS]
        print(f"{nm:29}{wh:>5}" + "".join(f"{x['p50']:+.1%} ({x['p5']:+.0%} to {x['p95']:+.0%})".rjust(30) for x in c) + f"   12m shut {t['shut','m12',i]['p50']:+.1%}")
    for x in sens: print(x["case"].ljust(32), {k: f"{v:+.0%}" for k, v in x.items() if k != "case"})

if __name__ == "__main__":
    main()
