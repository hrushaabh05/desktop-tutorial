"""python3 -m unittest test_simulate"""
import json, os, re, shutil, subprocess, unittest
import numpy as np
import simulate as s
import simulate_cuba as cu
import build_kids_page

N, P = 20_000, s.load()
med = lambda r, i, m="commodity": float(np.median(r[i][m]))

class Model(unittest.TestCase):
    def test_market_clearing_by_hand(self):
        # 10% supply loss, elasticity 0.5: (1/0.9)**2 - 1 = 23.46%
        self.assertAlmostEqual(float(np.expm1(s.clear_market(np.array(.1), 0, .5))), .2346, places=4)
        self.assertAlmostEqual(float(s.clear_market(np.array(0.), 0, .5)), 0)
    def test_same_seed_same_answer(self):
        a, b = (s.run(P, "andean", "m3", N, 7) for _ in range(2))
        np.testing.assert_array_equal(a["coffee"]["commodity"], b["coffee"]["commodity"])
    def test_shares_are_valid(self):
        for p in P:
            for k in ("us_", "w_"):
                self.assertLessEqual(sum(p[k + c] for c in s.C), 1, p["id"])
    def test_wider_war_costs_more(self):
        r = [s.run(P, x, "m3", N, 1) for x in ("two", "andean", "continent")]
        for p in P:
            self.assertLess(med(r[0], p["id"]), med(r[2], p["id"]), p["id"])
    def test_prices_ease_over_a_year(self):
        a, b = s.run(P, "continent", "m3", N, 1), s.run(P, "continent", "m12", N, 1)
        for p in P: self.assertGreater(med(a, p["id"]), med(b, p["id"]), p["id"])
    def test_medians_stable_across_seeds(self):
        a, b = s.run(P, "continent", "m3", 100_000, 1), s.run(P, "continent", "m3", 100_000, 2)
        for p in P: self.assertAlmostEqual(med(a, p["id"]), med(b, p["id"]), delta=.03)

class Cuba(unittest.TestCase):
    m = staticmethod(lambda sc, i, **k: float(np.median(cu.run(sc, "m3", N, 3, **k)[i])))
    def test_open_lanes_mean_small_changes(self):
        for i, *_ in cu.ITEMS:
            if i != "cigars": self.assertLess(abs(self.m("open", i)), .05, i)
    def test_goods_stuck_at_home_get_cheaper_there(self):
        self.assertLess(self.m("shut", "natgas"), 0); self.assertGreater(self.m("shut", "lng"), 0)
    def test_no_stuck_oil_means_gasoline_follows_world_price(self):
        self.assertGreater(self.m("shut", "gasoline", trapped=0), 0)
        self.assertLess(self.m("shut", "gasoline", trapped=1), 0)
    def test_every_item_is_simulated(self):
        r = cu.run("open", "m12", 100, 1)
        self.assertEqual(set(r) - {"_D"}, {i[0] for i in cu.ITEMS})

class KidsPage(unittest.TestCase):
    html = open(os.path.join(s.HERE, "kids.html")).read()
    def test_page_data_is_current(self):
        raw = re.search(r"/\*DATA\*/(\{.*?\})/\*END\*/", self.html, re.S).group(1)
        self.assertEqual(json.loads(raw), json.loads(json.dumps(build_kids_page.data())), "run build_kids_page.py")
    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_browser_model_matches_python(self):
        js = re.search(r'<script id="engine">(.*?)</script>', self.html, re.S).group(1) + """
        const D=JSON.parse(require('fs').readFileSync(0,'utf8')),o={};
        for(const s in D.scen)for(const h in D.hor){const c={};for(let i=0;i<20000;i++){const r=roll(D,700021+i,s,h);
          for(const p in r)for(const m of['commodity','retail'])((c[m]??={})[p]??=[]).push(r[p][m])}
          for(const m in c)for(const p in c[m]){const v=c[m][p].sort((a,b)=>a-b);o[[s,h,m,p]]=[.05,.5,.95].map(q=>v[Math.floor(q*v.length)])}}
        console.log(JSON.stringify(o))"""
        d = build_kids_page.data()
        got = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(d), capture_output=True, text=True, check=True).stdout)
        for k, v in got.items():
            sc, h, m, p = k.split(",")
            for a, b, tol in zip(v, d["R"][sc][h][m][p], (.04, .04, .09)):
                self.assertLess(abs((1 + a) / (1 + b) - 1), tol, k)

if __name__ == "__main__":
    unittest.main()
