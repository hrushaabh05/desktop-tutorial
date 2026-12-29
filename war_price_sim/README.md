# War price shock simulation

Monte Carlo model of how US prices might react if the US declared war on South American countries.
It is a hypothetical scenario tool, not a forecast.

```
python3 simulate.py                      # 100,000 draws, about 4 seconds; needs only numpy
python3 simulate.py --draws 20000 --seed 1
python3 simulate_cuba.py                 # war on Cuba instead
python3 build_kids_page.py               # refresh kids.html after changing inputs or results
python3 -m unittest test_simulate
```

| File | What it holds |
|---|---|
| `build_inputs.py` | Every product assumption with its source. Edit here, then rerun it to rewrite `products.csv` |
| `simulate.py` | The model. War scenarios and time horizons are at the top |
| `simulate_cuba.py` | The Cuba model, with its inputs and sources at the top |
| `kids.html` | Interactive explainer for 12-year-olds. Open it in a browser; it runs the same model live |
| `build_kids_page.py` | Copies the inputs and saved results into `kids.html` |
| `results/cuba_*.csv` | Cuba results, and how they change with the assumptions |
| `results/summary.csv` | Medians, ranges and probabilities by scenario, horizon, product and price type |
| `results/sensitivity.csv` | Median results when one assumption changes |
| `results/backtest.csv` | The model against the 1990 and 2026 oil shocks |

## Scenarios

`two`: Colombia and Venezuela. `andean`: those plus Ecuador, Peru and Bolivia. `continent`: all 11 countries modelled.
There is no probability attached to any of them.

## How far to trust it

- **Trade shares** are graded in `products.csv`: A, US import shares from a named source; B, partly estimated; C, estimated.
  Mineral shares were checked against the USGS Mineral Commodity Summaries 2026. The rest were read from search
  results and secondary reports, not the original datasets.
- **Elasticities, stock buffers, rerouting and most pass-through rates are judgement.** Oil elasticities and coffee
  pass-through have published anchors. Halving all elasticities roughly triples the coffee result.
- **Backtest:** the range covers the 2026 Hormuz oil shock. The 1990 Gulf War price rise sits at the model's
  98th percentile, so fear-driven spikes can exceed these ranges.
- **Venezuela:** the model treats it as an ordinary supplier cut off by war, although its oil has flowed heavily to the
  US since the January 2026 intervention.
- **Left out:** retaliation, third-party sanctions, price controls, deep recession, exchange rates, harvest seasons, and
  any product without a clear South American supply link.

## Cuba

Cuba needs a different model. The US embargo means almost no Cuban goods reach the US, and Cuba's main nickel and
cobalt operation (Moa) halted in June 2026. The exposure is US Gulf trade passing through the Straits of Florida and
the Yucatan Channel. `simulate_cuba.py` runs three assumed outcomes: lanes stay open, ships harassed, lanes mostly shut.

- Goods stuck in the Gulf get dearer abroad and cheaper at home, so several US prices fall.
- The sign of the US average gasoline result depends on how cut off the US market becomes. That is an assumption.
- How much shipping is lost in each outcome is assumed, not estimated from data.
- Left out: Cuban strikes on US ports or refineries, closed airspace, cruises, travel and refugee costs.
