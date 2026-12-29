"""Writes products.csv: every product-level assumption, in one reviewable place.

us_* : share of US IMPORTS of the product coming from each country.
w_*  : share of WORLD supply (exports where trade matters more than output).
grade: A = shares published by a named source; B = part published, part estimated;
       C = my estimate, no source found. Elasticities, buffers and
       pass-through are judgement for every product (coffee and oil have published anchors).
"""
import csv
C = ["BRA", "COL", "CHL", "PER", "ECU", "ARG", "VEN", "BOL", "URY", "PRY", "GUY"]
P = []
def add(id, name, retail, group, dep, us, w, fung, ed, es, buf, freight, traded, cyc, passthru, grade, src):
    r = dict(id=id, name=name, retail_item=retail, group=group, import_dep=dep, fungibility=fung,
             demand_el=ed, supply_el=es, buffer=buf, freight_share=freight, exchange_traded=traded,
             cyclical=cyc, passthrough=passthru, grade=grade, source=src)
    for c in C:
        r["us_" + c] = us.get(c, 0); r["w_" + c] = w.get(c, 0)
    P.append(r)

F, S, E, M, I = "Food and drink", "Seafood and meat", "Energy", "Metals and minerals", "Other goods"
#    id          commodity              what a shopper sees    grp dep  US import shares                       world shares                              fung  ed   es  buf  frt  tr cyc pass
add("coffee","Green coffee","Ground coffee",F,.99,dict(BRA=.30,COL=.25,PER=.04),dict(BRA=.35,COL=.09,PER=.03),.45,.25,.20,.15,.05,1,.2,.30,"B","StoneX 2025 (Brazil 30%, Colombia 28% of US arabica); USDA ERS 2023 (35%, 27% of unroasted); pass-through USDA ERS ERR-38. Peru and world shares estimated")
add("flowers","Cut flowers","Bouquets",I,.80,dict(COL=.60,ECU=.25),dict(COL=.17,ECU=.10),.15,.90,.30,0,.30,0,.5,.40,"A","farmdoc daily / USDA 2024 (Colombia 60%+, Ecuador 25%). Import dependence and world shares estimated")
add("bananas","Bananas","Bananas",F,1.0,dict(ECU=.21,COL=.12,PER=.02),dict(ECU=.28,COL=.11,PER=.01),.35,.45,.25,0,.25,0,0,.45,"B","US import data aggregators 2024-25 (Ecuador 21%, Colombia 12%). World shares estimated")
add("oj","Orange juice","Orange juice",F,.75,dict(BRA=.66),dict(BRA=.72),.40,.60,.15,.25,.05,1,0,.45,"B","Brazilian agricultural attache, H1 2025 (US$608m of US$927m = 66%). Import dependence and world share estimated")
add("blueberries","Fresh blueberries","Blueberries",F,.60,dict(PER=.56,CHL=.12),dict(PER=.35,CHL=.10),.20,.90,.30,0,.15,0,0,.50,"B","Freshfruitportal 2025 (Peru 56%). Chile share and import dependence estimated")
add("grapes","Table grapes","Grapes",F,.45,dict(CHL=.37,PER=.34),dict(CHL=.12,PER=.13),.25,.80,.35,0,.12,0,0,.50,"B","Freshfruitportal, Jan 2023-Jul 2025 (Chile 37%, Peru 34%). Import dependence estimated")
add("avocados","Avocados","Avocados",F,.90,dict(PER=.07,COL=.04),dict(PER=.17,COL=.05,CHL=.04),.35,.60,.25,0,.10,0,0,.50,"B","Freshfruitportal 2025 (Peru about 7%). Colombia and world shares estimated")
add("asparagus","Asparagus","Asparagus",F,.90,dict(PER=.33),dict(PER=.30),.20,.80,.30,0,.25,0,0,.50,"A","USDA via The Packer / producebluebook 2024 (Peru 33% by volume; 80-90% imported)")
add("cocoa","Cocoa","Chocolate",F,1.0,dict(ECU=.18,BRA=.03,PER=.04),dict(ECU=.11,BRA=.04,PER=.03),.60,.25,.12,.20,.04,1,.2,.15,"C","Estimated")
add("sugar","Raw sugar","Sugar",F,.25,dict(BRA=.12,COL=.03,ARG=.03,PRY=.04),dict(BRA=.45,COL=.01),.50,.20,.30,.20,.05,1,0,.40,"C","Estimated; US market is quota-protected")
add("wine","Imported wine","Imported wine",F,1.0,dict(CHL=.13,ARG=.05),dict(CHL=.08,ARG=.03),.30,.90,.50,.30,.05,0,.3,.40,"C","Estimated; covers imported wine only")
add("soy","Soybeans","Cooking oil and poultry",F,0,{},dict(BRA=.41,ARG=.12,PRY=.025,URY=.007,BOL=.008),.90,.25,.20,.10,.04,1,.1,.12,"C","World output shares estimated. US is a net exporter, so exposure is through world prices only")
add("beef","Imported beef","Ground beef",S,.18,dict(BRA=.195,URY=.068,ARG=.022),dict(BRA=.25,URY=.03,ARG=.06),.35,.70,.10,.05,.05,1,.3,.50,"A","Western Livestock Journal, Jan-Oct 2025 shares. Import dependence estimated")
add("salmon","Atlantic salmon","Salmon",S,.96,dict(CHL=.51),dict(CHL=.27),.35,.80,.10,.05,.10,0,.3,.55,"B","SalmonBusiness (Chile about 51%). Import dependence and world share estimated")
add("shrimp","Shrimp","Shrimp",S,.92,dict(ECU=.29,ARG=.02,VEN=.005),dict(ECU=.30,ARG=.03,VEN=.01),.45,.65,.35,.20,.05,0,.3,.55,"A","S&P Global / USDA 2025 (Ecuador 29%). Import dependence and world share estimated")
add("crude","Crude oil","Gasoline",E,.39,dict(VEN=.108,BRA=.043,GUY=.034,COL=.021,ECU=.017,ARG=.013),dict(BRA=.046,VEN=.013,GUY=.010,COL=.009,ARG=.010,ECU=.005),.85,.10,.10,.08,0,1,1,.50,"B","EIA Sep 2026 via worldoilmonitor (VEN, BRA, GUY, COL); Caldara et al. 2019 elasticities near 0.1. Ecuador, Argentina, world shares estimated")
add("copper","Refined copper","Electrical wire",M,.57,dict(CHL=.68,PER=.07),dict(CHL=.23,PER=.115,BRA=.01),.55,.17,.12,.35,.03,1,1,.60,"A","USGS MCS 2026 (Chile 68%, Peru 7%, reliance 57%; mine output Chile 23%, Peru 12%). Brazil world share estimated")
add("lithium","Lithium carbonate","EV batteries",M,.60,dict(CHL=.54,ARG=.43),dict(CHL=.19,ARG=.08,BRA=.04),.55,.35,.30,.30,.02,1,.6,.10,"A","USGS MCS 2026 (Chile 54%, Argentina 43%; world output Chile 19%, Argentina 8%, Brazil 4%). Reliance published only as above 50%")
add("niobium","Ferroniobium","High-strength steel",M,1.0,dict(BRA=.67),dict(BRA=.93),.40,.45,.25,.30,.02,0,.8,.04,"A","USGS MCS 2026 (Brazil 67%, reliance 100%; 93% of world output)")
add("rhenium","Rhenium","Jet engine parts",M,.75,dict(CHL=.31),dict(CHL=.37),.40,.35,.20,.30,.01,0,.5,.03,"A","USGS MCS 2026 (Chile 31%, reliance 75%; 37% of world output)")
add("iodine","Iodine","Contrast agents, disinfectants",M,.45,dict(CHL=.88),dict(CHL=.66),.45,.35,.25,.20,.02,0,.2,.15,"A","USGS MCS 2026 (Chile 88%; about two-thirds of world output). Reliance published only as below 50%")
add("tin","Refined tin","Solder, canned food",M,.77,dict(PER=.31,BOL=.27,BRA=.10),dict(PER=.11,BOL=.05,BRA=.10),.60,.30,.15,.25,.02,1,1,.05,"A","USGS MCS 2026 (Peru 31%, Bolivia 27%, Brazil 10%, reliance 77%; world mine output Peru 11%, Bolivia 5%, Brazil 10%)")
add("pigiron","Merchant pig iron","Steel products",M,.95,dict(BRA=.63),dict(BRA=.30),.40,.55,.35,.15,.08,0,1,.12,"A","S&P Global 2025 (3.3 of 5.3 Mt = 63%). Import dependence and world share estimated")
add("pulp","Eucalyptus pulp","Toilet paper, tissues",I,.90,dict(BRA=.82,CHL=.05,URY=.05),dict(BRA=.50,CHL=.10,URY=.12),.35,.75,.35,.15,.08,0,.4,.15,"B","Rabobank / Fastmarkets (Brazil about 82% of US imports). Other shares estimated")
with open("products.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(P[0])); w.writeheader(); w.writerows(P)
print(len(P), "products")
