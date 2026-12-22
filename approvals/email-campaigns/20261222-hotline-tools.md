---
id: 20261222-hotline-tools
type: email-campaign
status: PAUSED   # paused by the Director, 22 Dec 2026. Do not send, publish or revise until the Director resumes it.
created_by: email-marketer
created: 2026-12-22
channel: hubspot-email
gmail_draft_id: none (files only; no Gmail or HubSpot draft created)
---

# OHE maintenance hot-line tools: catalogue, then Request a Quote

## Goal & audience
- **Product line:** Syselec's OHE maintenance hot-line tools (168-item catalogue). One CTA: view the
  catalogue (and from there, Request a Quote).
- **Segment:** opted-in contacts only. These are line-maintenance engineers, O&M heads and safety
  officers at discoms and transmission utilities, and live-line maintenance contractors, who have
  agreed to receive Syselec emails.
- **List status: ready (158 opted-in contacts).** Tab "Hot-line tools" in the private sheet "Syselec Marketing Lists – Opted-in (Dec 2026)" in hm@syselec.net's Drive. Transmission and distribution utilities (state transcos, discoms, POWERGRID, private utilities). 95 use free-mail addresses. Consent confirmed by the Director on 22 Dec 2026. Before sending, remove every domain on the "Do-not-email domains" tab and any "Unsubscribed" rows. The data dates from 2017–2024, so send a small first batch and remove bounces. Names in the source are unreliable, so use a neutral greeting ("Dear Sir/Madam" or "Hello") rather than a name token.
- **Why now:** utilities and PSUs in India close their financial year on 31 March, so January to
  March is when many maintenance and safety-equipment purchases for the year are planned and
  raised. The start of the calendar year is also when O&M teams plan the year's maintenance work.
- **Success metric:** Request-a-Quote submissions for hot-line tools from this email (primary).
  Secondary: click-through rate to the catalogue. `[[CONFIRM: target figures]]`

## Designed HTML email
- **Use this for sending:** [html/hotline-tools.html](html/hotline-tools.html), preview: [html/previews/hotline-tools.png](html/previews/hotline-tools.png).
  Syselec website colours (blue #178af0, navy #0d1272), Poppins font (Arial fallback), logo from the website,
  clickable choices (each tracked with its own UTM tag) and a mobile layout. The plain-text version below stays as the text part.
  In HubSpot, replace `{{unsubscribe_link}}` with HubSpot's unsubscribe token.

## Subject line options
1. Live-line maintenance without the shutdown  (42 chars)
2. Live-line maintenance: 168 tools, one catalogue  (47 chars)
3. Plan 2027 line maintenance with the right tools  (47 chars)

## Preview text
Hot sticks, insulated tools, cover-up and grounding: 168 products in one catalogue.  (83 chars)

## Email body
Plain-text version:

```
Dear {{contact.firstname | default: "Sir/Madam"}},

Every planned shutdown for line maintenance means consumers without supply
and pressure on the crew to finish quickly. Live-line (hot-line) working lets
trained crews carry out maintenance on energised lines, so many jobs can be
done without taking the line out of service. The tools must be right for the
job and for the crew's safety.

Syselec's online catalogue of OHE maintenance hot-line tools lists 168
products across 13 categories, including:

- Hot sticks and temporary grounding
- Insulated hand tools and insulated jumper tools
- Insulating cover-up
- Insulated scaffolds and ladders
- Bare-hand equipment, compact networks and conductor support
- De-energized network equipment and load handling
- Instruments and meters, tool bags and warning spheres

Many items are designed as per IEC and ASTM codes.

If you are planning line-maintenance or safety-equipment purchases before
the financial year closes on 31 March, browse the catalogue and use
"Request a Quote" on the items you need:

https://www.syselectechnologies.in/ohe-maintenance-hot-line-tools/

Our team will reply with the details for your requirement.
[[CONFIRM: standard reply promise, e.g. "within one business day"]]

Kind regards,

Hrushaabh Mishra | Director
Syselec Technologies Pvt. Ltd. — Testing Redefined
D-7/5, MIDC Wagle Estate, Thane West, Maharashtra 400604
+91 81081 23468 | md@syselec.net | www.syselectechnologies.in
```

## Call to action
- **Button / link text:** Browse the catalogue and request a quote
- **Link target:** https://www.syselectechnologies.in/ohe-maintenance-hot-line-tools/
  (Request a Quote is on the catalogue items.) `[[CONFIRM: catalogue page URL is correct]]`
  `[[CONFIRM: add UTM tags, e.g. ?utm_source=hubspot&utm_medium=email&utm_campaign=20261222-hotline-tools]]`
- No prices, discounts, lead times or delivery dates in the email or in follow-up replies without
  approval. Quotes go through the RFQ process.

## Visuals
- None required (plain-text style email). If a header image is added, use **Syselec's own photos only**.
  Photo brief: a Syselec crew or engineer with insulated hot sticks or cover-up at a line or
  substation site, PPE worn correctly, no third-party logos or customer branding visible. Photo must
  be one Syselec took itself. No AI-generated product images.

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
- **Sendable once approved**: the opted-in list exists (158 contacts; see Goal & audience). Dates below still apply; ideally send before mid-March so it lands inside the financial-year purchase window.
- **Send: Wednesday 6 January 2027, 11:00 IST.** Moved from 29 Dec so it doesn't clash with the
  Christmas (24 Dec) and New Year (31 Dec) greetings; it is 6 days after New Year and 8 days before Makar Sankranti (14 Jan).
- **A/B test (subject line):** Subject 1 (outcome: no shutdown) against Subject 2 (range,
  168 tools). Send to 20% of the segment, split 10%/10%. Pick the winner by click-through rate to
  the catalogue after 4 hours, then send it to the other 80%. If the segment has fewer than about
  1,000 contacts, skip the split and send Subject 2 to everyone. Keep Subject 3 for a later resend.
- Never schedule automatically. A human sends it after approval.

## Seasonal context
- Indian financial year ends 31 March, so January to March is when utilities and PSUs plan and
  raise many purchases. Framing only, with no statistics claimed.

## Notes for the approver
- Category count: the profile lists 13 categories, so the email now states "13 categories" and lists
  all of them (grouped).
- "Many items are designed as per IEC and ASTM codes" follows the profile wording. It doesn't claim
  this for every item.
- Subject 1 says "without the shutdown" as a description of live-line working in general; the body
  says "many jobs", not all, so no guaranteed outcome is claimed.

## CONFIRM items
- `[[CONFIRM: target figures]]`
- `[[CONFIRM: standard reply promise]]`
- `[[CONFIRM: catalogue page URL is correct]]`
- `[[CONFIRM: add UTM tags to the CTA link]]`
- `[[CONFIRM: personalisation token syntax for the greeting in the chosen email tool]]`

## Revision history
- **2026-12-22** (email-marketer): applied management's confidentiality decision: the hot-line tools
  are presented simply as Syselec's offering; id and filename now `20261222-hotline-tools`; subject
  line 1, title, UTM tag and notes rewritten; related status, attribution and photo-permission CONFIRM
  items deleted. Signatory set to Hrushaabh Mishra, Director. HubSpot segment CONFIRM replaced with a
  list-status note (no opted-in list yet; lists to come from lead-gen ads and consented website forms,
  so the campaign is ready but on hold). Category count resolved to 13 from the profile. Added a
  Syselec-own-photo brief. Status reset to PENDING.

## Approver notes


- **2026-12-22** (coordinator): list status updated: 158 opted-in contacts in tab "Hot-line tools" of the private list sheet; competitor-domain exclusion and neutral greeting noted.
- **2026-12-22** (coordinator): send date moved per Director so marketing never clashes with greetings (no marketing email within 3 days of a greeting email).
- **2026-12-22** (coordinator): designed HTML version added (brand colours, interactive choices) at the Director's request.
- **2026-12-22** (coordinator): PAUSED at the Director's request. Nothing goes out until the Director resumes it.
