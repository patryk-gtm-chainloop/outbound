---
name: push-to-lemlist
description: Use to load an approved email and/or LinkedIn sequence into lemlist as a draft campaign and add the researched leads. Creates the campaign and steps, adds leads with their custom variables, and checks readiness. Never launches or starts a campaign. Say "push this sequence to lemlist" or "create the campaign in lemlist".
---

# Push to lemlist

Turn approved copy and a lead list into a lemlist campaign that the user reviews and launches in lemlist.

## Input

- The approved sequence from `write-email-sequence` and/or `write-linkedin-sequence` (text exactly as approved).
- Leads: from the conversation, a pasted list, or a People Database search. Each lead needs an email (email steps) or a LinkedIn URL (LinkedIn steps), plus every custom variable the copy uses.
- A campaign name. Default: `<persona or company> | <angle> | <YYYY-MM>`.

## Steps

1. **Check the copy is approved.** If the user has not said "go" on the exact text in this conversation, show it and ask. Do not change approved text while pushing; if something must change, show the change and ask again.
2. **Check the leads.** Show a table: name, company, email, LinkedIn URL, and each custom variable. Flag leads missing a field the copy needs. Leave them out or ask the user to fill them; never push a lead that would render an empty variable. If emails or LinkedIn URLs are missing and the user wants lemlist to find them, state the credit cost (find email 5 credits per email found, LinkedIn enrichment 1 per profile) for the whole list and wait for a yes.
3. **Show the plan** in one message: campaign name, each step (type, delay in days, first line), number of leads, enrichment options and their maximum credit cost. Ask for a yes to creating the draft campaign and, separately named, a yes to adding the leads. Without a yes for the leads, create the campaign and skip step 6.
4. **Create the campaign.** Use lemlist `create_campaign_with_sequence` with the name, timezone of the leads, and email 1's subject and body. Tell the user which sender lemlist assigned (`assignedSenderUserId`).
5. **Add the remaining steps** with `add_sequence_step` (with `userConfirmed: true`, since the user approved the plan in step 3), in order, using the step ids the previous response returns:
   - Follow-up emails: type `email`, no subject so they thread as replies, unless the sequence gives them their own subject.
   - LinkedIn: `linkedinVisit` or `linkedinLikeLastPost` for touch 0, then `linkedinInvite` with the note in `message`. Every LinkedIn DM after an invite goes inside a `conditional` step with `conditionKey: linkedinInviteAccepted`, as lemlist requires. DM 2 "no reply" version is the step after DM 1; the "replied" version is not a sequence step, because a reply stops the lead (use it with `reply-handler`).
   - Use lemlist variables as written in the copy (`{{firstName}}`, `{{companyName}}`, custom ones).
6. **Add the leads** with `add_leads_to_campaign` (max 100 per call), with `companyDomain` on every lead and custom variables in `customVariables`. Turn on `deduplicate` so leads already in another campaign are skipped. Report the outcome per lead (added, skipped, failed and why).
7. **Check readiness** with `validate_campaign_readiness` after the writes come back. Report errors and what to fix. For sender errors, read `get_campaign_senders` and report its diagnostics.
8. **Stop.** Give the campaign name and id and tell the user to review and launch it in lemlist.

## Rules

- Never call `launch_campaign` or `set_campaign_state`, and never start, resume or schedule sending. Launching is the user's job in lemlist.
- Never spend credits without a yes on the stated maximum.
- If a step fails, stop, report what exists so far, and do not retry blindly or create a second campaign.
