---
description: Draft this week's Syselec email campaign(s) and social posts for approval.
argument-hint: "[fmea | hotline-tools | simulators | sf6 | all]"
---

**⏸ Marketing is PAUSED (Director, 22 Dec 2026).** Check the pause note at the top of CLAUDE.md's marketing section. While it is there, draft only festival greetings; refuse campaign and product-post work and say marketing is paused.
Plan Syselec Technologies marketing for the coming week. Focus: `$ARGUMENTS`. Allowed: `fmea` (FMEA Executive), `hotline-tools` (OHE hot-line tools), `simulators` (Power System Training Simulator), `sf6` (SF6 gas solutions) or `all` (default: one campaign per line, posts rotating across the four). Refuse any other product or service as a marketing topic; see "Marketing scope" in CLAUDE.md.

1. Use the **email-marketer** agent to draft 1 campaign email (or more if asked) in `approvals/email-campaigns/`.
2. Use the **social-media-manager** agent to draft the weekly calendar and 3–5 posts in `approvals/social-posts/`, consistent with the email theme.
3. Use the **approvals-manager** agent to refresh `approvals/DIGEST.md`.
4. Summarise what is waiting for approval. Nothing is sent, scheduled or published.
