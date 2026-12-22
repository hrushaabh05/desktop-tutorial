---
id: 20261222-training-simulator
type: email-campaign
status: PAUSED   # paused by the Director, 22 Dec 2026. Do not send, publish or revise until the Director resumes it.
created_by: email-marketer
created: 2026-12-22
channel: hubspot-email
gmail_draft_id: none (files only; no Gmail or HubSpot draft created)
---

# Power System Training Simulator: request a quote

## Goal & audience
- **Product line:** Syselec's Power System Training Simulator. One CTA: request a quote via
  the RFQ form. Our free IEC 61850 virtual lab is mentioned as an entry point.
- **Segment:** opted-in contacts only. These are HoDs and lab in-charges in the electrical
  departments of engineering colleges and polytechnics, principals and training heads, and utility
  or PSU training centres and skill-development programmes that have agreed to receive Syselec emails.
- **List status: ready (430 opted-in contacts: 11 institutes + 419 BARC, of which 1 old-domain row is on hold).** Tab "Simulator" in the private sheet "Syselec Marketing Lists – Opted-in (Dec 2026)" in hm@syselec.net's Drive. Research institutes, training/testing centres and BARC (barc.gov.in, barctara.gov.in); still no colleges, so grow that part with the lead-gen ads. Consent confirmed by the Director on 22 Dec 2026. Before sending, remove every domain on the "Do-not-email domains" tab and any "Unsubscribed" rows. The data dates from 2017–2024, so send a small first batch and remove bounces. Names in the source are unreliable, so use a neutral greeting ("Dear Sir/Madam" or "Hello") rather than a name token.
- **Why now:** colleges, PSUs and government-funded institutions in India close their financial
  year on 31 March, so January to March is when lab-equipment budgets are often finalised and
  purchases raised. Mid-year is also when departments plan labs for the next academic year.
- **Success metric:** quote requests for the Power System Training Simulator via the RFQ
  form (primary). Secondary: click-through rate, and visits to the free IEC 61850 lab.
  `[[CONFIRM: target figures]]`

## Designed HTML email
- **Use this for sending:** [html/training-simulator.html](html/training-simulator.html), preview: [html/previews/training-simulator.png](html/previews/training-simulator.png).
  Syselec website colours (blue #178af0, navy #0d1272), Poppins font (Arial fallback), logo from the website,
  clickable choices (each tracked with its own UTM tag) and a mobile layout. The plain-text version below stays as the text part.
  In HubSpot, replace `{{unsubscribe_link}}` with HubSpot's unsubscribe token.

## Subject line options
1. A hands-on power-system lab for your students  (45 chars)
2. Power System Training Simulator: get a quote  (46 chars)
3. Planning your lab budget before 31 March?  (41 chars)

## Preview text
Modular, mobile, SCADA-linked. Start free with our 64-experiment IEC 61850 virtual lab.  (87 chars)

## Email body
Plain-text version:

```
Dear {{contact.firstname | default: "Sir/Madam"}},

Students and young engineers understand power systems best when they can
work on them with their own hands, not only read about them. A good lab
connects classroom theory to how a real network is run and controlled.

The Syselec Power System Training Simulator gives your students and
engineers that hands-on experience:

- A modular, mobile power-system lab
- A SCADA module, so learners see how a network is monitored and controlled
- Designed for both students and practising engineers

If your department or training centre is finalising lab budgets before the
financial year closes on 31 March, we can send you the details and a quote
for your requirement.

Request a quote on our RFQ form, and select
"Power System Training Simulator" under the solutions you need:
https://syselectechnologies.in/rfq.html

Not ready yet? Your students can start today with our free IEC 61850
Training Simulation, a virtual lab with 64 experiments covering GOOSE,
sampled values, SCL, time sync, testing, cybersecurity, DER integration and
migration:
https://www.syselectechnologies.in/iec-61850-training-simulation/

Kind regards,

Hrushaabh Mishra | Director
Syselec Technologies Pvt. Ltd. — Testing Redefined
D-7/5, MIDC Wagle Estate, Thane West, Maharashtra 400604
+91 81081 23468 | md@syselec.net | www.syselectechnologies.in
```

## Call to action
- **Primary button / link text:** Request a quote
- **Link target:** https://syselectechnologies.in/rfq.html. The RFQ form lists "Power System Training
  Simulator" as a selectable solution; the email tells readers to select it.
- **Entry-point link (secondary, text link only):** our free IEC 61850 virtual lab,
  https://www.syselectechnologies.in/iec-61850-training-simulation/. The email calls it free, as the
  profile requires. `[[CONFIRM: IEC 61850 lab page URL is correct]]`
- `[[CONFIRM: add UTM tags to both links, utm_campaign=20261222-training-simulator]]`

## Visuals
- None required (plain-text style email). If a header image is added, use **Syselec's own photos only**.
  Photo brief: students or engineers working at the Power System Training Simulator (or on the
  IEC 61850 virtual lab on a screen) at Syselec's premises or a customer's college lab, photographed by Syselec,
  with consent from anyone identifiable and no third-party logos visible. No AI-generated product images.

## Footer
```
Syselec Technologies Pvt. Ltd.
D-7/5, MIDC Wagle Estate, Indira Nagar, Off Road No.33, Thane West,
Maharashtra 400604, India

You're receiving this because you've been in touch with Syselec.
Reply UNSUBSCRIBE to stop.
```
(Use HubSpot's unsubscribe link token as well when the email is built in HubSpot.)

## Send recommendation
- **Sendable once approved**: the opted-in list exists (430 contacts; see Goal & audience). Dates below still apply; ideally send before mid-March so it lands inside the budget window. BARC is also on the FMEA list; keep the two sends at least 3 days apart.
- **Send: Monday 4 January 2027, 11:30 IST.** Moved from 28 Dec so it doesn't clash with the
  Christmas (24 Dec) and New Year (31 Dec) greetings, and avoids the late-December college break.
  The FMEA email (which also reaches BARC) follows on Thu 7 Jan, 3 days later.
- **A/B test (subject line):** Subject 1 (benefit-led) against Subject 3 (budget-timing question).
  Send to 20% of the segment, split 10%/10%. Pick the winner by click-through rate (RFQ link plus
  IEC 61850 link) after 4 hours, then send it to the other 80%. If the segment has fewer than about
  1,000 contacts, skip the split and send Subject 1 to everyone. Keep Subject 2 for a later resend.
- Never schedule automatically. A human sends it after approval.

## Seasonal context
- Indian financial-year close on 31 March, so January to March is when colleges and PSUs finalise
  budgets and raise purchases. Framing only, with no statistics claimed.

## Notes for the approver
- The IEC 61850 lab is Syselec's own free web lab, so the email calls it "our free" lab.
- No specifications are used beyond the profile's description ("modular, mobile power-system lab
  with a SCADA module, for students and engineers").
- No prices, lead times or delivery times.

## CONFIRM items
- `[[CONFIRM: target figures]]`
- `[[CONFIRM: IEC 61850 lab page URL is correct]]`
- `[[CONFIRM: add UTM tags to both links]]`
- `[[CONFIRM: personalisation token syntax for the greeting in the chosen email tool]]`

## Revision history
- **2026-12-22** (email-marketer): applied management's confidentiality decision: the Power System
  Training Simulator (confirmed as the campaign product) is presented simply as Syselec's offering;
  id and filename now `20261222-training-simulator`; subject line 2, title, UTM tag and notes rewritten;
  related status, attribution and photo-permission CONFIRM items deleted. CTA set to the RFQ form
  https://syselectechnologies.in/rfq.html with an instruction to select "Power System Training
  Simulator"; missing-URL blocker removed. Signatory set to Hrushaabh Mishra, Director. HubSpot segment
  CONFIRM replaced with a list-status note (no opted-in list yet; lists to come from lead-gen ads and
  consented website forms, so the campaign is ready but on hold). Added a Syselec-own-photo brief.
  Status reset to PENDING.

## Approver notes


- **2026-12-22** (coordinator): list status updated: 11 opted-in contacts in tab "Simulator" of the private list sheet; competitor-domain exclusion and neutral greeting noted.
- **2026-12-22** (coordinator): BARC (419 contacts) added per Director; list now 430. BARC overlaps FMEA and Simulator, so keep the sends at least 3 days apart.
- **2026-12-22** (coordinator): send date moved per Director so marketing never clashes with greetings (no marketing email within 3 days of a greeting email).
- **2026-12-22** (coordinator): demo offer removed per Director (demos are not feasible); CTA is now a quote request only.
- **2026-12-22** (coordinator): designed HTML version added (brand colours, interactive choices) at the Director's request.
- **2026-12-22** (coordinator): PAUSED at the Director's request. Nothing goes out until the Director resumes it.
