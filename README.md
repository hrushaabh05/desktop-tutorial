# Syselec Technologies — AI Communications Team

A team of Claude agents acting as Syselec staff for the mailbox **md@syselec.net**:

| Agent | Persona | Job |
|---|---|---|
| inbox-analyst | Asha, Inbox Analyst | Reads and triages incoming mail, labels it, flags urgent and escalation items |
| reply-drafter | Rohan, Correspondence Officer | Drafts replies as **Gmail drafts** |
| email-marketer | Meera, Email Marketing | Writes campaigns as drafts: FMEA software, OHE hot-line tools and the Power System Training Simulator only |
| social-media-manager | Kabir, Social Media | Content calendar + LinkedIn/X/Facebook/Instagram posts, with Canva visuals |
| approvals-manager | Nisha, Approvals | Builds `approvals/DIGEST.md` for the human approver |

**Nothing is ever sent or published by an agent.** `.claude/settings.json` blocks the Gmail
send, reply and forward tools, and every agent is told to draft only. A human sends each email
from Gmail and publishes each post.

## Use
- `/inbox-run` (or `/inbox-run 7d`): triage the inbox and draft replies
- `/marketing-plan [fmea | hotline-tools | simulators | sf6 | all]`: draft this week's campaigns and social posts
- `/approvals`: see what's waiting, and process requested changes

## Setup checklist
1. Connect the Gmail connector to the **md@syselec.net** account. This needs syselec.net mail to
   be hosted on Google Workspace. The agents refuse to run against any other mailbox.
2. Fill in `company/profile.md` and adjust `company/brand-voice.md`.
3. Optional: HubSpot with social and marketing-email permissions, and Canva for visuals.
4. Optional: a scheduled task that runs `/inbox-run` each weekday morning.

Rules for the agents live in `CLAUDE.md`.
