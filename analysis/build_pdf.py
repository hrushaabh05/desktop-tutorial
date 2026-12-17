"""Writes the Monte Carlo report as HTML (then render to PDF with render_pdf.js)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
s = json.load(open(os.path.join(OUT, "summary.json")))
import importlib.util
spec = importlib.util.spec_from_file_location("mc", os.path.join(HERE, "cdcp_monte_carlo.py"))
mc = importlib.util.module_from_spec(spec); spec.loader.exec_module(mc)
A = mc.ASSUMPTIONS


def L(x): return f"₹{x:.1f} L"
def pc(x): return f"{x * 100:.0f}%"
def rs(x): return f"₹{x:,.0f}"


seats = s["avg_seats_per_batch_run_P10_P50_P90"]
dele = s["delegates_y1_P10_P50_P90"]
y1 = s["y1_operating_profit_L_P5_P50_P95"]
y1n = s["y1_net_after_setup_L_P5_P50_P95"]
n3 = s["net_3y_L_P5_P50_P95"]
roi = s["roi_3y_P5_P50_P95"]
pb = s["payback_months_P10_P50_P90"]
seg = s["y1_mean_delegates_by_segment"]
tot = sum(v["self_funded"] + v["sponsored"] for v in seg.values())
spon = sum(v["sponsored"] for v in seg.values())
sweep = {x["price"]: x for x in s["price_sweep"]}
best = max(s["price_sweep"], key=lambda x: x["y1_op_P50"])
grid = s["grid_median_3y_net_L"]; gseats = s["grid_avg_seats"]

seg_rows = "".join(
    f"<tr><td>{n}</td><td class=n>{pc(A['edu_mix_mean'][i])}</td><td class=n>{pc(A['intent'][i])}</td>"
    f"<td class=n>{pc(A['sponsored_share'][i])}</td><td class=n>{rs(A['wtp_self_median'][i])}</td>"
    f"<td class=n>{pc(A['pass_rate'][i])}</td></tr>"
    for i, n in enumerate(A["segments"]))

sweep_rows = "".join(
    f"<tr{' class=hl' if p == best['price'] else ''}><td>{rs(p)}</td><td class=n>{x['seats_med']:.0f}</td>"
    f"<td class=n>{L(x['y1_op_P10'])}</td><td class=n>{L(x['y1_op_P50'])}</td><td class=n>{L(x['net3_P50'])}</td>"
    f"<td class=n>{pc(x['prob_3y_loss'])}</td></tr>"
    for p, x in sweep.items() if p in (40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000))

seg_tab = "".join(
    f"<tr><td>{n}</td><td class=n>{v['sponsored']:.0f}</td><td class=n>{v['self_funded']:.0f}</td>"
    f"<td class=n>{v['sponsored'] + v['self_funded']:.0f}</td><td class=n>{pc((v['sponsored'] + v['self_funded']) / tot)}</td></tr>"
    for n, v in seg.items())

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>CDCP Monte Carlo Risk Analysis</title>
<style>
@page {{ size:A4; margin:15mm 14mm 17mm 14mm; }}
* {{ box-sizing:border-box; }}
body {{ font-family:"Segoe UI","Helvetica Neue",Arial,sans-serif; color:#1f2933; font-size:10pt; line-height:1.45; margin:0; }}
h1 {{ font-size:22pt; color:#0b3a5b; margin:0 0 6px; }}
h2 {{ font-size:13.5pt; color:#0b3a5b; border-bottom:2px solid #0b3a5b; padding-bottom:3px; margin:16px 0 8px; page-break-after:avoid; }}
p {{ margin:5px 0 7px; }}
.cover {{ height:240mm; display:flex; flex-direction:column; justify-content:center; padding:0 10mm; border-left:10px solid #0b3a5b; }}
.cover .tag {{ text-transform:uppercase; letter-spacing:2px; color:#5b7083; font-size:10pt; margin-bottom:16px; }}
.cover .sub {{ font-size:12.5pt; color:#3e5266; margin:6px 0 36px; }}
.cover td {{ padding:3px 14px 3px 0; }} .cover td:first-child {{ color:#5b7083; }}
.page {{ page-break-before:always; }}
table.t {{ width:100%; border-collapse:collapse; margin:6px 0 10px; font-size:9.3pt; page-break-inside:avoid; }}
table.t th {{ background:#0b3a5b; color:#fff; text-align:left; padding:5px 7px; font-weight:600; }}
table.t td {{ padding:4px 7px; border-bottom:1px solid #dde3e9; }}
table.t tr:nth-child(even) td {{ background:#f5f8fa; }}
table.t .n {{ text-align:right; font-variant-numeric:tabular-nums; }}
table.t tr.hl td {{ background:#e3edf5 !important; font-weight:700; }}
.kpis {{ display:flex; gap:8px; margin:10px 0; }}
.kpi {{ flex:1; border:1px solid #cfdbe5; border-top:4px solid #0b3a5b; border-radius:4px; padding:8px 10px; }}
.kpi .v {{ font-size:16pt; font-weight:700; color:#0b3a5b; }} .kpi .l {{ font-size:8.5pt; color:#5b7083; }}
.rec {{ background:#eaf5ee; border-left:4px solid #2e8b57; padding:8px 12px; margin:10px 0; page-break-inside:avoid; }}
.note {{ background:#fff8e6; border-left:4px solid #e0a800; padding:7px 11px; font-size:9pt; margin:8px 0; }}
img {{ width:100%; display:block; margin:4px 0 2px; }}
.cap {{ font-size:8.8pt; color:#3e5266; margin:2px 0 10px; }}
.fig {{ page-break-inside:avoid; }}
ul, ol {{ margin:4px 0 8px 18px; padding:0; }} li {{ margin:2px 0; }}
</style></head><body>

<section class="cover">
  <div class="tag">Internal analysis · Confidential</div>
  <h1>CDCP® Training Programme: Monte Carlo Risk Analysis</h1>
  <div class="sub">20,000 simulated markets for the CDCP programme at Syselec House, Thane, covering seats sold, purchasing power and education level of neighbouring professionals</div>
  <table>
    <tr><td>Prepared for</td><td>Managing Director</td></tr>
    <tr><td>Prepared by</td><td>Chief Executive Officer, Syselec Technologies</td></tr>
    <tr><td>Companion to</td><td>CDCP Partnership Proposal (base-case ROI)</td></tr>
    <tr><td>Date</td><td>17 December 2026</td></tr>
  </table>
</section>

<section class="page">
<h2>1. Summary</h2>
<p>The earlier proposal used one fixed set of numbers (12 delegates per batch at ₹55,000). This analysis instead lets the market vary. In each of <b>{s['runs']:,}</b> simulated three-year runs, it draws at random how many local professionals enquire, how much they can afford, their education mix, EPI's fee and our own costs. It then plays out 36 monthly batches, seat by seat.</p>
<div class="kpis">
  <div class="kpi"><div class="v">{pc(1 - s['prob_3y_net_loss'])}</div><div class="l">Chance of a 3-year net gain after all investment</div></div>
  <div class="kpi"><div class="v">{L(n3[1])}</div><div class="l">Median 3-year net gain (P5 {L(n3[0])} to P95 {L(n3[2])})</div></div>
  <div class="kpi"><div class="v">{pb[1]:.0f} months</div><div class="l">Median time to earn back setup cost ({pc(s['prob_payback_within_12m'])} within a year)</div></div>
  <div class="kpi"><div class="v">{seats[1]:.1f}</div><div class="l">Median delegates per batch (P10 {seats[0]:.1f}, P90 {seats[2]:.1f})</div></div>
</div>
<ul>
<li><b>Year 1 almost always covers its running costs.</b> Only {pc(s['prob_y1_operating_loss'])} of runs make an operating loss. The median Year 1 operating profit is {L(y1[1])}, against {L(26.0)} in the fixed base case.</li>
<li><b>The setup cost is not always recovered within Year 1.</b> In {pc(s['prob_y1_net_loss'])} of runs, Year 1 ends below the ₹17.5 L setup cost. By month 24, {pc(s['prob_payback_within_24m'])} of runs have earned it back.</li>
<li><b>Demand matters most, then purchasing power.</b> Education level matters mainly through who can pay. Graduates and post-graduates fill {pc((seg['Graduate engineer']['sponsored'] + seg['Graduate engineer']['self_funded'] + seg['Post-grad / manager']['sponsored'] + seg['Post-grad / manager']['self_funded']) / tot)} of seats, and employers pay for {pc(spon / tot)}.</li>
<li><b>The planned ₹55,000 fee is close to the best price.</b> Median profit peaks at about <b>{rs(best['price'])}</b>. Below ₹45,000 the risk of a 3-year loss rises sharply, because each seat earns too little over EPI's fee.</li>
</ul>
<div class="rec"><b>Recommendation:</b> Go ahead. Plan cash for a payback of up to 24 months, not 8. Price at ₹55,000–60,000. Put marketing effort into employer-sponsored graduate engineers and managers at nearby data centres. Their volume and budgets decide the outcome.</div>
<div class="note">All inputs are planning assumptions (Section 2), not EPI's figures or measured market data. The model and its inputs are in <code>analysis/cdcp_monte_carlo.py</code>, so the results can be re-run once EPI's terms and real enquiry numbers are known.</div>

<div class="page"></div><h2>2. How the simulation works</h2>
<p>Each run draws a market and then fills 36 monthly batches:</p>
<ol>
<li><b>Enquiries:</b> about {A['base_enquiries_per_month']} qualified enquiries a month, scaled by a random <b>demand index</b> (90% of runs fall between 0.6× and 1.6×). Demand grows {pc(A['growth_mean'])} ± {pc(A['growth_sd'])} a year.</li>
<li><b>Education mix:</b> each run draws its own split of diploma, graduate and post-graduate enquirers around the averages below.</li>
<li><b>Purchasing power:</b> each person's willingness to pay varies around a median that depends on their education and on whether their employer pays. A random <b>purchasing-power index</b> (90% of runs fall between 0.8× and 1.3×) moves the whole market up or down. A person registers only if they intend to act on it <i>and</i> can pay the fee.</li>
<li><b>Seats:</b> at most {A['capacity']} per batch, and overflow waits for the next batch. A batch below {A['min_batch']} is postponed, and {pc(A['postpone_drop'])} of its delegates drop out. {pc(A['no_show_rate'])} of delegates don't show up.</li>
<li><b>Exam results:</b> pass rates depend on education. A pass rate above 85% lifts next year's demand by word of mouth, and a lower one reduces it.</li>
<li><b>Costs</b> vary within ranges: EPI fee per delegate {rs(A['epi_fee'][0])}–{rs(A['epi_fee'][2])}, setup cost ₹15–21 L, annual overhead ₹6–8.5 L, and ₹70k–1.05 L for each batch run.</li>
</ol>
<table class="t">
<tr><th>Education segment</th><th class=n>Share of enquiries</th><th class=n>Act on enquiry</th><th class=n>Employer pays</th><th class=n>Self-funded can pay (median)</th><th class=n>Exam pass rate</th></tr>
{seg_rows}
</table>
<p class="cap">Employer-sponsored delegates are assumed able to pay a median of {rs(A['wtp_sponsored_median'])}. The course fee is {rs(A['price'])} excluding GST.</p>
</section>

<section class="page">
<h2>3. Range of outcomes</h2>
<div class="fig"><img src="c1_net3y.png">
<p class="cap">Each bar counts simulated runs. The orange line is break-even after the full ₹19.5 L investment (setup plus the Year 3 refresh). The {pc(s['prob_3y_net_loss'])} of runs to its left lose money over 3 years. The median run gains {L(n3[1])}, a return of about {roi[1]:.1f}× the investment.</p></div>
<div class="fig"><img src="c2_y1.png">
<p class="cap">Left: Year 1 running profit is positive in {pc(1 - s['prob_y1_operating_loss'])} of runs. Right: after taking out the setup cost, about {pc(1 - s['prob_y1_net_loss'])} of runs end Year 1 ahead (median {L(y1n[1])}). The business is sound, but Year 1 alone may not repay the setup cost.</p></div>
<div class="page"></div><div class="fig"><img src="c4_payback.png">
<p class="cap">Share of runs that have earned back the setup cost by each month. Median {pb[1]:.0f} months, with 90% of runs within {pb[2]:.0f} months. {pc(s['prob_no_payback_in_36m'])} of runs do not recover it within 3 years.</p></div>

<h2>4. Seats sold per batch</h2>
<div class="fig"><img src="c3_seats.png">
<p class="cap">Average delegates per batch in Year 1. The median is {seats[1]:.1f}, a little below the 12 assumed in the proposal. Almost every run stays above the 5 delegates needed to cover running costs. The bump at 20 is runs where demand exceeds the classroom's capacity; only {pc(s['share_batches_full_y1'])} of batches are full. Year 1 total: {dele[1]:.0f} delegates (P10 {dele[0]:.0f}, P90 {dele[2]:.0f}).</p></div>

<div class="page"></div><h2>5. Effect of demand and purchasing power together</h2>
<div class="fig"><img src="c6_grid.png">
<p class="cap">The runs are split into fifths by enquiry volume and by purchasing power. Each cell shows the median 3-year net gain and the average seats per batch. Only the worst corner, where both are in the bottom fifth, is negative on median ({L(grid[0][0])}, {gseats[0][0]} seats). Strong demand makes up for weak purchasing power better than the reverse: top-fifth demand with bottom-fifth purchasing power still gives {L(grid[4][0])}, while the opposite corner gives {L(grid[0][4])}.</p></div>
</section>

<section class="page">
<h2>6. Education level and who pays</h2>
<div class="fig"><img src="c8_segments.png"></div>
<table class="t">
<tr><th>Segment (Year 1, average)</th><th class=n>Employer-sponsored</th><th class=n>Self-funded</th><th class=n>Total</th><th class=n>Share of seats</th></tr>
{seg_tab}
</table>
<p class="cap">Diploma and ITI technicians make up about 45% of enquiries but only {pc((seg['Diploma / ITI']['sponsored'] + seg['Diploma / ITI']['self_funded']) / tot)} of seats, because few of them can pay ₹55,000 themselves. To reach them, offer an employer-nomination scheme, instalment payments or a group rate. Graduate engineers are the core market. Higher-educated delegates also pass more often (median Year 1 pass rate {pc(s['y1_pass_rate_median'])}), which brings in more delegates by word of mouth.</p>

<h2>7. What drives the result</h2>
<div class="fig"><img src="c7_sens.png">
<p class="cap">Rank correlation between each input and the 3-year net gain. Enquiry volume and purchasing power drive the result. Cost inputs, including the setup cost, matter far less. Money spent on generating enquiries does more than squeezing costs.</p></div>
</section>

<section class="page">
<h2>8. Choosing the fee</h2>
<div class="fig"><img src="c5_price.png"></div>
<table class="t">
<tr><th>Fee per delegate</th><th class=n>Median Year 1 delegates</th><th class=n>Year 1 profit, bad year (P10)</th><th class=n>Year 1 profit, median</th><th class=n>3-year net, median</th><th class=n>Chance of 3-year loss</th></tr>
{sweep_rows}
</table>
<p class="cap">Each fee was simulated with 8,000 runs. A lower fee sells more seats, but each seat earns little after EPI's fee, so profit and resilience fall. Above about ₹65,000 the local market's purchasing power cuts registrations faster than the higher fee adds. ₹55,000–60,000 gives the best balance of median profit and downside protection.</p>

<h2>9. Actions</h2>
<ol>
<li><b>Approve the investment</b>, but plan cash for a payback of up to 24 months.</li>
<li><b>Set the fee at ₹55,000–60,000</b> and confirm EPI's per-delegate fee. EPI's fee is the cost input with the biggest effect on profit.</li>
<li><b>Build enquiry volume early:</b> sign employer-nomination agreements with data centre operators in Airoli, Mahape, Rabale and Thane-Belapur. Demand is the biggest single factor.</li>
<li><b>Widen access for diploma technicians</b> with instalments, group rates or employer co-funding.</li>
<li><b>Track real numbers</b> (enquiries, conversion, seats per batch) from the first 3 batches, and re-run this model with them.</li>
</ol>
<div class="note"><b>Limitations:</b> the market sizes, willingness to pay and pass rates are assumptions, not survey data. The model does not include competitor courses or online alternatives beyond what the purchasing-power spread captures. GST is excluded throughout.</div>
</section>
</body></html>"""
open(os.path.join(OUT, "report.html"), "w").write(html)
print("report.html written")
