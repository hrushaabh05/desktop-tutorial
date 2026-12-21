---
description: Survey the md@syselec.net inbox, triage it, and draft replies for approval (never sends).
argument-hint: "[time window, e.g. 2d or 7d]"
---
Run the Syselec inbox workflow for the window `$ARGUMENTS` (default 2d):

1. Use the **inbox-analyst** agent to check the mailbox is md@syselec.net, then triage new mail and label it.
   If the mailbox check fails, stop and report it.
2. Pass the threads that need a reply to the **reply-drafter** agent. It creates Gmail drafts and approval files only.
3. Ask the **reply-drafter** to process any approval files marked CHANGES-REQUESTED.
4. Use the **approvals-manager** agent to refresh `approvals/DIGEST.md`.
5. Reply with a short summary: emails reviewed, drafts created, escalations (with reasons), and the digest path.
Never send, forward or publish anything.
