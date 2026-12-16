"""Monte Carlo of 5-year returns on a pre-leased Mumbai commercial unit.
Monthly cash flows, 100k paths, all amounts in Rs crore."""
import numpy as np
N, M = 100_000, 60
rng = np.random.default_rng(42)

DEPOSIT = 2.42
RENT0 = 0.315            # Rs 31.5 L / month passing rent
OUT0 = 0.369 / 12        # monthly outgoings incl. GST

def simulate(price, lockin_months, seed=42):
    r = np.random.default_rng(seed)
    t0 = -(price * 1.06 + 0.50) + DEPOSIT              # stamp duty ~6% + fees
    # --- uncertain inputs (one draw per path) ---
    hazard = r.uniform(0.05, 0.15, N) / 12             # tenant exit hazard per month after lock-in
    mkt_gap = r.normal(0.0, 0.10, N)                   # market rent vs passing rent today (over/under-rented)
    g_mkt = r.normal(0.03, 0.025, N)                   # market rent growth p.a.
    vac_len = np.round(r.triangular(3, 8, 18, N)).astype(int)   # months empty after tenant leaves
    tax_shock = r.random(N) < 0.25                     # BMC capital-value revision
    exit_cap = np.clip(r.normal(0.069, 0.007, N), 0.055, 0.095)  # buyer's yield at exit
    # --- state ---
    occupied = np.ones(N, bool); vac_left = np.zeros(N, int)
    rent = np.full(N, RENT0); rent_start = np.zeros(N, int); new_tenant = np.zeros(N, bool)
    left_ever = np.zeros(N, bool)
    cfs = np.zeros((N, M + 1)); cfs[:, 0] = t0
    for m in range(1, M + 1):
        mkt = RENT0 * (1 + mkt_gap) * (1 + g_mkt) ** (m / 12)
        out = OUT0 * 1.05 ** (m // 12) + np.where(tax_shock & (m > 18), 0.076 * 0.4 / 12, 0)
        # existing tenant gets its one 5% bump at month 32 (Aug 2029); new tenants 15% every 36m
        bump_old = (~new_tenant) & (m == 32)
        bump_new = new_tenant & (m > rent_start) & ((m - rent_start) % 36 == 0)
        rent = np.where(bump_old, rent * 1.05, rent)
        rent = np.where(bump_new, rent * 1.15, rent)
        # tenant departure (only after lock-in)
        leave = occupied & (m > lockin_months) & (r.random(N) < hazard)
        occupied &= ~leave; left_ever |= leave
        vac_left = np.where(leave, vac_len, vac_left)
        income = np.where(occupied, rent, 0.0)
        # re-letting: when vacancy ends, new tenant at market, 2m rent-free, 2m brokerage
        relet = (~occupied) & (vac_left == 0) & ~leave
        cost_relet = np.where(relet, 2 * mkt, 0.0)
        rent = np.where(relet, mkt, rent); rent_start = np.where(relet, m + 2, rent_start)
        new_tenant |= relet; occupied |= relet
        income = np.where(relet, 0.0, income)
        income = np.where(occupied & new_tenant & (m < rent_start), 0.0, income)  # rent-free
        vac_left = np.where(~occupied, np.maximum(vac_left - 1, 0), vac_left)
        cfs[:, m] = income - out - cost_relet
    # --- exit at month 60: value = forward NOI / exit cap; empty unit sold at a discount ---
    fwd_rent = np.where(occupied, rent, RENT0 * (1 + mkt_gap) * (1 + g_mkt) ** 5)
    noi = fwd_rent * 12 - OUT0 * 12 * 1.05 ** 5
    value = noi / exit_cap - np.where(occupied, 0, 12 * fwd_rent)   # vacant: ~1 yr income lost
    cfs[:, M] += value * 0.99 - DEPOSIT
    return cfs, value, left_ever, exit_cap, g_mkt, mkt_gap, hazard

def irr_monthly(cfs):
    lo = np.full(len(cfs), -0.05); hi = np.full(len(cfs), 0.05)
    t = np.arange(cfs.shape[1])
    for _ in range(60):
        mid = (lo + hi) / 2
        npv = (cfs / (1 + mid)[:, None] ** t).sum(1)
        lo = np.where(npv > 0, mid, lo); hi = np.where(npv > 0, hi, mid)
    return (1 + (lo + hi) / 2) ** 12 - 1

cases = {"A. As offered: Rs50.5 Cr, no lock-in": (50.5, 0),
         "B. Rs50.5 Cr + new 3-yr lock-in": (50.5, 36),
         "C. Rs43 Cr, no lock-in": (43.0, 0),
         "D. Rs43 Cr + new 3-yr lock-in": (43.0, 36)}
res = {}
for name, (p, lk) in cases.items():
    cfs, value, left, cap, g, gap, hz = simulate(p, lk)
    irr = irr_monthly(cfs); res[name] = irr
    pct = np.percentile(irr, [5, 25, 50, 75, 95]) * 100
    print(f"\n{name}")
    print("  IRR p5/p25/p50/p75/p95: " + " / ".join(f"{x:.1f}%" for x in pct))
    print(f"  mean {irr.mean()*100:.1f}% | P(<0) {np.mean(irr<0)*100:.0f}% | P(<6.5% G-sec) {np.mean(irr<0.065)*100:.0f}%"
          f" | P(>12%) {np.mean(irr>0.12)*100:.0f}% | tenant left {left.mean()*100:.0f}%")
    print(f"  exit value median Rs{np.median(value):.1f} Cr (p5 {np.percentile(value,5):.1f}, p95 {np.percentile(value,95):.1f});"
          f" P(exit >= +35% of 50.5) {np.mean(value>=50.5*1.35)*100:.0f}%")
    if name.startswith("A"):
        rk=lambda a: np.argsort(np.argsort(a)); spearmanr=lambda a,b: (np.corrcoef(rk(a),rk(b))[0,1],)
        for lbl, x in [("exit cap rate", cap), ("market rent growth", g), ("over/under-rented today", gap),
                       ("tenant exit hazard", hz), ("tenant actually left", left.astype(float))]:
            print(f"    driver {lbl:24s} rank corr {spearmanr(x, irr)[0]:+.2f}")
        np.save("/tmp/claude-0/s/177082623890/scratchpad/irr_A.npy", irr)
for k, v in res.items():
    np.save(f"/tmp/claude-0/s/177082623890/scratchpad/irr_{k[0]}.npy", v)
