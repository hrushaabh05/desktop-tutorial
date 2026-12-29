"""python3 -m unittest test_simulate"""
import unittest
import numpy as np
import simulate as s
import simulate_cuba as cu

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

if __name__ == "__main__":
    unittest.main()
