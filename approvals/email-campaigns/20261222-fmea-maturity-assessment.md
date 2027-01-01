---
id: 20261222-fmea-maturity-assessment
type: email-campaign
status: APPROVED   # approved by the Director, 1 Jan 2027 (FMEA list only, via n8n from md@syselec.net). Other campaigns stay PAUSED.
created_by: email-marketer
created: 2026-12-22
channel: hubspot-email
gmail_draft_id: none (files only; no Gmail or HubSpot draft created)
---

# FMEA Executive: free 25-point FMEA Maturity & Hidden-Risk Assessment

## Goal & audience
- **Product line:** FMEA Executive (Syselec's own software). One CTA: the free assessment.
- **Segment:** opted-in contacts only. These are heads of quality, engineering/R&D, reliability and
  plant leadership, and APQP/DFMEA/PFMEA team members in manufacturing (automotive, heavy engineering,
  electronics, pharma and medical devices, defence, power) who have agreed to receive Syselec emails.
- **List status: ready (570 opted-in contacts: 151 manufacturing + 419 BARC, of which 1 old-domain row is on hold).** Tab "FMEA" in the private sheet "Syselec Marketing Lists – Opted-in (Dec 2026)" in hm@syselec.net's Drive. Mostly manufacturing customers (cement, steel, chemicals, fertiliser, electrical manufacturers); assigned by industry, so check the list before sending. Consent confirmed by the Director on 22 Dec 2026. Before sending, remove every domain on the "Do-not-email domains" tab and any "Unsubscribed" rows. The data dates from 2017–2024, so send a small first batch and remove bounces. Names in the source are unreliable, so use a neutral greeting ("Dear Sir/Madam" or "Hello") rather than a name token.
- **Why now:** quality teams set their plans and improvement goals for the new calendar year at the
  start of January. A short self-check fits that planning work and costs the reader nothing but
  about 10 minutes.
- **Success metric:** assessment completions from this email (primary). Secondary: click-through
  rate on the CTA link, then requests for the 60-Minute FMEA Hidden-Risk Review.
  `[[CONFIRM: target figures, e.g. CTR and number of completions]]`

## Designed HTML email
- **Use this for sending:** [html/fmea-maturity-assessment.html](html/fmea-maturity-assessment.html), preview: [html/previews/fmea-maturity-assessment.png](html/previews/fmea-maturity-assessment.png).
  Syselec website colours (blue #178af0, navy #0d1272), Poppins font (Arial fallback), logo from the website,
  clickable choices (each tracked with its own UTM tag) and a mobile layout. The plain-text version below stays as the text part.
  In HubSpot, replace `{{unsubscribe_link}}` with HubSpot's unsubscribe token.

## Subject line options
1. How mature is your FMEA? A free 10-minute check  (47 chars)
2. Completed FMEA or effective FMEA?  (33 chars)
3. Start 2027 with a 25-point FMEA risk check  (42 chars)

## Preview text
25 questions, about 10 minutes, max score 50. See where hidden risks sit in your FMEAs.  (88 chars)

## Email body
Plain-text version:

```
Dear {{contact.firstname | default: "Sir/Madam"}},

Most plants have FMEAs on file for every product and process. Fewer can say
those FMEAs are still finding risks before they reach the line or the customer.
A completed FMEA and an effective FMEA are not always the same thing.

As you set quality goals for the new year, here is a quick way to check where
your FMEA practice stands.

The FMEA Maturity & Hidden-Risk Assessment is free:
- 25 questions, about 10 minutes
- A score out of 50 that shows where your FMEA process is strong and where
  risks may be hiding
- Useful for heads of quality, engineering, reliability and plant
  leadership, and for APQP, DFMEA and PFMEA teams

Take the free assessment:
https://syselectechnologies.in/FMEA-lead-management/

After you finish, you can book a 60-Minute FMEA Hidden-Risk Review with our
team to go through the results.

The assessment comes from the team behind FMEA Executive, our Design and
Process FMEA software. It is based on the AIAG FMEA manual (4th edition) and
supports AIAG–VDA Action Priority.

Kind regards,

Hrushaabh Mishra | Director
Syselec Technologies Pvt. Ltd. — Testing Redefined
D-7/5, MIDC Wagle Estate, Thane West, Maharashtra 400604
+91 81081 23468 | md@syselec.net | www.syselectechnologies.in
```

## Call to action
- **Button / link text:** Take the free assessment
- **Link target:** https://syselectechnologies.in/FMEA-lead-management/
  `[[CONFIRM: add UTM tags, e.g. ?utm_source=hubspot&utm_medium=email&utm_campaign=20261222-fmea-maturity-assessment]]`
- Follow-on offer, mentioned in the body but not a second CTA: the 60-Minute FMEA Hidden-Risk Review.

## Visuals
- None required (plain-text style email). If a header image is added, use **Syselec's own photos only**.
  Photo brief: a Syselec team member reviewing an FMEA worksheet or the FMEA Executive screen on a
  laptop, in the Thane office; no customer names or logos visible. No AI-generated product images.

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
- **Sendable once approved**: the opted-in list exists (570 contacts; see Goal & audience).
- **Send: Thursday 7 January 2027, 10:30 IST.** Chosen so marketing never clashes with greetings:
  it is 7 days after the New Year greeting (31 Dec) and 7 days before the Makar Sankranti greeting (14 Jan),
  and 3 days after the simulator email (4 Jan), which also reaches the BARC contacts. New-year planning has started by then.
- **A/B test (subject line):** Subject 1 (a question with a clear benefit) against Subject 3 (a
  new-year framing). Send to 20% of the segment, split 10%/10%. Pick the winner by click-through
  rate on the assessment link (not open rate, because Apple Mail Privacy Protection inflates opens)
  after 4 hours, then send the winner to the other 80%. If the segment has fewer than about 1,000
  contacts, skip the split and send Subject 1 to everyone. Keep Subject 2 for a later resend to
  non-openers.
- Never schedule automatically. A human sends it after approval.

## Seasonal context
- Start of the new calendar year: teams set quality and improvement goals. This is a general
  planning-season framing, with no statistics claimed.

## CONFIRM items
- `[[CONFIRM: target figures, e.g. CTR and number of completions]]`
- `[[CONFIRM: add UTM tags to the CTA link]]`
- `[[CONFIRM: personalisation token syntax for the greeting in the chosen email tool]]`

## Revision history
- **2026-12-22** (email-marketer): signatory set to Hrushaabh Mishra, Director; HubSpot segment CONFIRM
  replaced with a list-status note (no opted-in list yet; lists to come from lead-gen ads and consented
  website forms, so the campaign is ready but on hold); added a Syselec-own-photo brief; status reset to PENDING.

## Approver notes


- **2026-12-22** (coordinator): list status updated: 151 opted-in contacts in tab "FMEA" of the private list sheet; competitor-domain exclusion and neutral greeting noted.
- **2026-12-22** (coordinator): BARC (419 contacts) added per Director; list now 570. BARC overlaps FMEA and Simulator, so keep the sends at least 3 days apart.
- **2026-12-22** (coordinator): send date moved per Director so marketing never clashes with greetings (no marketing email within 3 days of a greeting email).
- **2026-12-22** (coordinator): designed HTML version added (brand colours, interactive choices) at the Director's request.
- **2026-12-22** (coordinator): PAUSED at the Director's request. Nothing goes out until the Director resumes it.
- **2027-01-01** (coordinator): at the Director's request, built n8n workflows "Syselec FMEA emailer (md@syselec.net)" and "Syselec unsubscribe" (unpublished, nothing sent). Manual start, test mode on, sends only from md@syselec.net (stops otherwise), reads the opted-in tabs read-only, skips unsubscribed/already-sent/blocked, 100 per run. Campaign status here is still PAUSED until the Director approves.
- **2027-01-01** (Director): APPROVED. Send to the FMEA tab only (570), from md@syselec.net via the n8n workflow, on 4–10 Jan (clear of the Makar Sankranti greeting window, 11–17 Jan). Unsubscribe workflow published. Test email received at md@syselec.net.
- **2027-01-01** (Director): scheduled in n8n: daily at 10:30 IST, 4–10 Jan only, skips 11–17 Jan; 100 on 4 Jan, then up to 250 a day (about 3 days for 570). To stop it, unpublish the workflow.
