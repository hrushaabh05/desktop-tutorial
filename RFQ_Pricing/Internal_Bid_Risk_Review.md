# Internal Bid Risk Review: Pre-Mortem on the INR 11.81 Crore Price Bid

**INTERNAL. Do not send to the client.**

| | |
|---|---|
| Subject | Price bid for 220/132 kV Substation Works (LILO Bay at SisKHEP and 132/220 kV Pooling Hub, Nepal) |
| Bid price | INR 11,81,18,237 |
| Total cost behind it | INR 10,56,70,273 |
| Lenses used | Kahneman & Tversky (heuristics and biases, prospect theory, inside vs. outside view, pre-mortem); Karl Popper (conjectures, falsifiers, severe tests) |
| Date | 02-Dec-2026 |

---

## 1. Headline numbers that should worry us

| Metric | Value | Why it matters |
|---|---|---|
| Share of bid value resting on **budgetary estimates** rather than published rates | **67.3%** | Most of the price is our guess. |
| Share resting on published utility rate schedules | 30.4% | Even these were read from search extracts, not the PDFs. |
| Cushion (profit 8% plus contingency 3%) as a share of cost | **11.3%** (INR 1.19 crore) | This is the whole buffer. Insurance is a real cost, so it is not counted. |
| **How far the budgetary items can be underestimated before the job makes a loss** | **16.8%** | Budgetary estimates are typically ±25–30% at this stage, so a loss is well within the normal error range. |
| SCADA and communication as a share of bid value | **50%** | Typical 132–220 kV AIS projects run at about 10–20%. The cost structure fails an outside-view check. |
| Part-B SCADA set, which may duplicate Part-A | INR 1.83 crore (15.5% of bid) | If the client means one SCADA system, we are overpriced by this amount. |
| Transport from border to a remote hill site | 1.8% of bid | Very likely too low for oversize loads in Sankhuwasabha. |

The headline price looks precise to the rupee. Its real uncertainty band is closer to **±25%**.

---

## 2. Kahneman & Tversky: how our own judgement may have misled us

| # | Bias or heuristic | Where it shows up in this bid | Consequence | Corrective action |
|---|---|---|---|---|
| 1 | **Anchoring** | Every price is anchored on an Indian state utility's rate schedule (MSETCL, BSPTCL, TANTRANSCO, MSEDCL). Profit went from 45% to 8%. Neither figure came from a risk model, and the 45% anchor shaped the discussion. | Prices stay close to numbers that were built for a different buyer, volume and geography. | Set margin from a risk-adjusted analysis (Section 5), not from a figure that happened to be mentioned first. |
| 2 | **WYSIATI** ("what you see is all there is") | We priced what the search extracts showed. Things not visible were treated as absent: mandatory spares (named in the schedule title), Nepal tax, liquidated damages, ECGC/LC confirmation costs, SF6 15% excess, junction and marshalling boxes, CT/PT/LA support structures. | A systematic underestimate. Omitted items always push cost up, never down. | Line-by-line scope reconciliation against the full tender (ITB, GCC/SCC, technical specs, spares schedule, data sheets). |
| 3 | **Substitution / representativeness** | We used the "closest" item as if it were identical: a 2000 A breaker for 1250 A, a **40 kA isolator for a 220 kV spec that needs 50 kA**, a 220 V DCDB for 110 V, a CVT rate for a 0.2-class metering VT, and dealer listings for diesel generators. | Some errors go high and some go low. The 50 kA gap is an underprice and a compliance risk. | Check each substitute against the tender's technical data sheet before using its rate. |
| 4 | **Inside view / planning fallacy** | Transport (1.8%), erection (4–6%) and warranty (3%) were set bottom-up, as if the project goes to plan. Nepal hydro and transmission projects (the reference class) routinely run months to years late because of monsoon, landslides, right-of-way, border clearance and client funding. | Liquidated damages, extended site establishment and storage costs are not priced. | **Outside view.** Get completion delay and overrun data for comparable NEA/IPP substation projects and price contingency from that distribution. |
| 5 | **Overconfidence and the illusion of validity** | A tidy, formula-driven spreadsheet with references makes the number feel validated. The formulas only spread the assumptions. They do not test them. | Management may treat INR 11.81 crore as known rather than as one estimate within a ±25% range. | Present the price as a range (P10/P50/P90). |
| 6 | **Base-rate neglect / winner's curse** | In a competitive tender, the lowest bidder is often the one who underestimated cost the most. With 67% budgetary content, our estimate has high variance. *If we win, it is more likely that we underpriced.* | Winning becomes the trigger for a loss-making contract. | Narrow the variance **before** bidding (firm OEM quotes). Then ask, conditional on winning, what our expected margin is. |
| 7 | **Confirmation bias** | The research looked for sources that confirmed a price, and never for disconfirming evidence such as awarded prices on recent PGCIL, NEA or Bangladesh grid tenders. | Errors in one direction go unnoticed. | Assign a "red team" to find the evidence that our prices are wrong in each direction. |
| 8 | **Availability** | Rates came from whichever utility schedules happened to be searchable. Bihar and Maharashtra were chosen for availability, not relevance to Nepal. | The sample is unrepresentative. | Add Nepal-relevant data: NEA awarded contracts, Indian Exim Bank / MEA-funded Nepal substation awards. |
| 9 | **Framing** | Mark-ups are shown as small percentages (0.3% performance bond, 0.5% type tests), which makes them feel negligible. A 10% bond held for 2+ years also uses up bank limits and exposes us to call risk. | Tail risks get framed away. | Re-frame each item as "the worst case costs INR X". |
| 10 | **Prospect theory (loss aversion and risk-seeking under loss)** | After losing bids, firms become risk-seeking and cut margin to "get back in the game". A 45%-to-8% swing is a symptom of reference-point instability. | The margin chosen may reflect emotion about the order book rather than risk. | Fix a minimum risk-adjusted margin before seeing competitor intelligence. |
| 11 | **Sunk cost / escalation of commitment** | Effort already spent on this bid creates pressure to submit regardless of the go/no-go evidence. | We submit a bid that we should qualify heavily or not submit. | A formal go/no-go gate with pre-agreed kill criteria (Section 6). |
| 12 | **Spurious precision** | "INR 11,81,18,237" and its amount in words. | The client gets precision; internally we confuse precision with accuracy. | Keep exact figures for the client form only. Discuss internally in ranges. |

### 2.1 Pre-mortem

*It is 2029. The project lost INR 2 crore and our 10% performance bond was called. What happened?*

1. Firm OEM quotes for SAS and protection panels came in 20–30% above our budgetary figures. The 11% cushion was gone before execution started.
2. The 220 kV isolator was rejected at drawing approval for not meeting 50 kA. The replacement cost 25% more, and approval took three months.
3. Mandatory spares were found in a separate tender schedule. They were not priced and could not be claimed.
4. Nepal's withholding tax on payments to a non-resident contractor, plus the cost of registering in Nepal, took about 1.5–2% of contract value.
5. The breaker and transformer convoy was stuck on the Koshi Highway during the monsoon. Site storage, double handling and a crane remobilisation cost far more than the 3.5% transport allowance.
6. Commissioning was delayed by the remote ends (USKHEP, Sitalpati) being outside our control. Liquidated damages were levied anyway, because the contract made us responsible for "end-to-end" testing.
7. The IPP's lender delayed disbursement and Nepal Rastra Bank approval for remitting INR delayed payments by 6–9 months. Interest and bank guarantee commissions ate the margin.
8. A transformer failure in year 4 needed two site visits from India. The OEM's warranty had ended at 24 months.

Every item on this list is plausible. None is priced in the current bid.

---

## 3. Popper: the bid as a set of falsifiable conjectures

The price is a theory. A good theory states clearly what would refute it, and we should try to refute it **before** the client or the market does. Do not rescue a refuted assumption with ad-hoc fixes, such as quietly cutting margin when quotes come in high.

| # | Conjecture (what the price assumes) | What would falsify it | Severe test (cheap and decisive) | If falsified |
|---|---|---|---|---|
| C1 | The client will accept a bid priced only in INR. | The ITB or BOQ requires a foreign-currency/local-currency split in USD and NRs (**the form does require this**). | Read the ITB currency clause; raise a pre-bid query. | Re-cast the price into USD and NRs columns, or the bid is non-responsive. |
| C2 | OEM prices for SAS, C&R panels, telecom and FO are within ±10% of our budgetary figures. | Two of three OEM quotes are more than 15% higher (or lower). | Float RFQs to Siemens, Hitachi Energy, GE Vernova, Schneider, Tejas and Valiant with the tender specifications. **This is the single most important test (67% of value).** | Re-price. If quotes are higher, do not absorb the difference into margin. |
| C3 | Part-A and Part-B SCADA (Item 3 of each) are separate scopes. | The client confirms Part-B is an extension of the Part-A system. | Pre-bid clarification. | Re-price Part-B SCADA as an extension only (roughly 20–30% of a full set). |
| C4 | SCADA and communication legitimately make up about 50% of value. | A reference class of comparable substations shows 10–20%. | Compare against 3–5 awarded comparable BOQs. | Our SCADA scope is overestimated, our switchyard is underestimated, or both. |
| C5 | The rate-schedule items used meet the tender's technical data sheets. | Any mismatch (e.g., 40 kA vs 50 kA, creepage, burden, CT cores). | Line-by-line comparison against the technical data sheets. | Swap in the compliant item and re-price. |
| C6 | The rate-schedule column read as "ex-works, excl. GST" really is that. | The PDF headers say otherwise, e.g., the rate includes freight or is an estimate-only rate. | Open the source PDFs (blocked in our research environment) and read the headers. | Adjust the base rates. |
| C7 | The Bihar 132 kV CT and CVT rates are matched to the right rows. | The rate belongs to the adjacent item (the extract was garbled). | Read the actual PDF row. | Re-price CT and PT, about 6% of bid value. |
| C8 | All scope is captured in these 14 schedules. | Spares schedule, structures, cabling, earthing, civil or training appear elsewhere in our scope. | Scope matrix: tender clause to BOQ line to our price. | Add the missing items. |
| C9 | No Nepal tax falls on us beyond what is excluded. | Tax advice shows withholding tax, PE/income tax, or VAT on services to be borne by us. | Written opinion from a Nepal tax advisor. | Add as a cost or as an explicit exclusion. |
| C10 | Transport from border to site at 3.5% of supply is enough. | A transporter's quote with route survey (bridge loads, ODC permits, monsoon window) exceeds it. | Two transporter quotes plus a route survey. | Re-price; schedule outside the monsoon. |
| C11 | Erection at 4–6% of supply is enough. | Nepali civil and erection subcontractor quotes exceed it. | Two subcontractor quotes. | Re-price. |
| C12 | OEMs will give back-to-back 5-year warranties for about 3%. | OEMs refuse, or charge more. | Ask for warranty-extension terms in the OEM RFQs. | Re-price, or qualify the warranty. |
| C13 | Liquidated damages and delay risk are covered by 3% contingency. | The contract has LDs of 0.5–1% per week capped at 10%, with interface risk at remote ends. | Read GCC/SCC for LDs, interface responsibility and force majeure (monsoon, landslide). | Add delay contingency, or qualify interface dependencies. |
| C14 | The client can and will pay on time in INR. | The IPP's financing or Nepal Rastra Bank approval doesn't support INR payments; no confirmed LC. | Check the project's financial closure, lender and payment-security terms. | Require a confirmed irrevocable LC / ECGC cover, priced in. |
| C15 | Indian prices hold to delivery, with no price variation. | Copper, aluminium, CRGO or steel indices rise more than 5% before ordering. | Check whether the tender has a price-variation clause; check IEEMA trends. | Price escalation into the bid, or ask for a price-variation formula. |
| C16 | "Set" = 3 single-phase units for CT/PT/LA, and "as required" quantities near our estimates. | Client clarifies otherwise. | Pre-bid clarification. | Re-price. |

**Demarcation note:** a claim such as "the price is competitive and adequate" cannot be tested as stated, so it is not useful. Each conjecture above has a clear test that could prove it wrong. Until those tests are run, the bid is **unrefuted, not proven**.

---

## 4. Failure paths: the full decision tree

```
Submit bid
├─ A. Rejected as non-responsive ................................. lose bid cost
│     A1 currency/format (INR vs required USD + NRs split)       [C1]  HIGH
│     A2 missing items, unsigned schedules, unfilled placeholders       MED
│     A3 qualifications (type tests and BGs extra at actuals) treated as deviations  MED
├─ B. Responsive but not lowest .................................. lose bid
│     B1 Part-B SCADA double-priced (INR 1.83 cr)                [C3]  MED-HIGH
│     B2 SCADA/comm structurally too high (50% of value)         [C4]  MED
│     B3 conservative substitutes (2000 A for 1250 A)            [C5]  LOW
├─ C. Win, but underpriced (winner's curse) ...................... loss-making contract
│     C1 OEM quotes > budgetary by >16.8% on 67% of value        [C2]  HIGH
│     C2 scope omissions: mandatory spares, structures, SF6, JBs [C8]  MED-HIGH
│     C3 spec non-compliance repricing (50 kA isolator, etc.)    [C5]  MED
│     C4 Nepal taxes, registration, withholding                  [C9]  MED
│     C5 transport and erection underestimated for hill site     [C10, C11] MED
├─ D. Win, priced right, execution fails ......................... margin erosion / bond call
│     D1 monsoon/logistics/border delay leads to LDs             [C13] MED-HIGH
│     D2 remote-end interface delays (USKHEP, Sitalpati, NEA)    [C13] MED
│     D3 drawing approval cycles with consultant and 12+ OEMs           MED
│     D4 client payment delay / FX remittance approval           [C14] MED
│     D5 commodity escalation with firm price                    [C15] MED
├─ E. Win, disputes after award .................................. claims, bond risk
│     E1 "as required" quantities, "Set" definition             [C16] MED
│     E2 "fresh type tests if demanded" disputed as included             LOW-MED
│     E3 5-year warranty without back-to-back OEM cover          [C12] MED
└─ F. Long tail ................................................... reputation / legal
      F1 equipment failure in years 3–5, remote attendance costs          MED
      F2 bond extensions if completion slips (bank limits tied up)        MED
      F3 makes not on client- or NEA-approved list at drawing stage       LOW-MED
```

Paths **A1**, **C1** and **D1** have the highest combined likelihood and impact. A1 can be tested at almost no cost. C1 is the test that decides the bid.

---

## 5. What this means for price and margin

- A loss is reached if the budgetary items are understated by **16.8%** or more. That alone is a normal estimating error at this stage.
- Unpriced items that are each plausible (spares, Nepal tax, LDs, transport uplift, warranty tail) could add about **3–8%** of cost on their own.
- Some items cut the other way and make us uncompetitive: possible double-counted Part-B SCADA (about 15% of value), possibly inflated SCADA overall, and conservative substitutes.
- **Conclusion:** the current number is not "right" or "wrong". It is **untested**, with errors that could run in either direction by more than the margin. That is the main finding.

---

## 6. Go / no-go gate (agree these kill criteria before seeing results)

Submit at the current structure **only if**, before the bid deadline:

1. **C1 passes:** INR pricing is allowed, or the bid has been re-cast into the required USD and NRs format.
2. **C2 passes:** at least 2 firm OEM quotes received for SAS, C&R panels and telecom, and total cost moves by less than 5%.
3. **C3 is resolved** through a pre-bid query.
4. **C5 and C8 are done:** spec-compliance and scope-reconciliation sheets signed off by engineering.
5. **C9 is answered:** written Nepal tax opinion received.
6. **C13 is checked:** LD cap and interface clauses read, and either delay contingency added or the remote-end dependencies qualified.

If 2 or more gates fail and cannot be closed, submit a **qualified bid** with explicit deviations, or **no-bid**. Do not close the gap by cutting margin.

---

## 7. Immediate actions

| Priority | Action | Owner | Tests |
|---|---|---|---|
| 1 | Read the ITB currency and BOQ format clauses; raise pre-bid queries (currency, Part-B SCADA, "Set", "as required", spares) | Bid manager | C1, C3, C16 |
| 2 | Float RFQs to OEMs for SAS, C&R panels, telecom/FO, CB, isolators and instrument transformers, with 5-year warranty terms | Procurement | C2, C12 |
| 3 | Spec-compliance check of every substitute item against the technical data sheets | Engineering | C5 |
| 4 | Scope matrix covering the full tender | Engineering and Contracts | C8 |
| 5 | Nepal tax opinion; payment-security review | Finance | C9, C14 |
| 6 | Transporter and erection subcontractor quotes with route survey | Projects | C10, C11 |
| 7 | Retrieve and read the source rate-schedule PDFs to confirm column meanings and rows | Procurement | C6, C7 |
| 8 | Reference-class check of SCADA share and cost per bay from 3–5 awarded projects | Estimation | C4 |
