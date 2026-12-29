"""Copies the model's inputs and saved results into kids.html. Run after simulate.py if anything changed."""
import csv, json, os, re
import simulate as s

def data():
    def rd(name):
        with open(os.path.join(s.HERE, "results", name + ".csv")) as f: return list(csv.DictReader(f))
    prods = sorted(s.load(), key=lambda p: p["id"] != "crude")
    P = [dict(id=p["id"], grade=p["grade"], dep=p["import_dep"], fung=p["fungibility"], el=round(p["demand_el"] + p["supply_el"], 4),
              buf=p["buffer"], frt=p["freight_share"], traded=p["exchange_traded"], cyc=p["cyclical"], **{"pass": p["passthrough"]},
              us=[p["us_" + c] for c in s.C], w=[p["w_" + c] for c in s.C]) for p in prods]
    R = {}
    for r in rd("summary"):
        R.setdefault(r["scenario"], {}).setdefault(r["horizon"], {}).setdefault(r["measure"], {})[r["id"]] = \
            [float(r[k]) for k in ("p5", "p50", "p95")]
    sens = {r["case"]: float(r["retail_p50"]) for r in rd("sensitivity") if r["id"] == "coffee"}
    return dict(C=s.C, P=P, R=R, scen=s.SCENARIOS, hor=s.HORIZONS, embargo=s.WAR_EMBARGO, outage=s.WAR_OUTAGE, max=s.MAX_MULT,
                bt=[[float(r[k]) for k in ("p5", "p50", "p95", "actual")] for r in rd("backtest")],
                sens=[sens["Base case"], sens["Elasticities halved"]])

if __name__ == "__main__":
    path = os.path.join(s.HERE, "kids.html"); html = open(path).read()
    new = json.dumps(data(), separators=(",", ":"))
    html, n = re.subn(r"/\*DATA\*/.*?/\*END\*/(?=</script>)", lambda m: f"/*DATA*/{new}/*END*/", html, flags=re.S)
    assert n == 1; open(path, "w").write(html); print("kids.html updated")
