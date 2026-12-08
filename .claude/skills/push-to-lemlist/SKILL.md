---
name: push-to-lemlist
description: Use to load an approved email and/or LinkedIn sequence into lemlist as a draft campaign and add the researched leads. Creates the campaign and steps, adds leads with their custom variables, and checks readiness. Never launches or starts a campaign. Say "push this sequence to lemlist" or "create the campaign in lemlist".
---

# Push to lemlist

Turn approved copy and a lead list into a lemlist campaign that the user reviews and launches in lemlist.

## Input

- The approved sequence from `write-email-sequence` and/or `write-linkedin-sequence` (text exactly as approved).
- Leads: from the conversation, a pasted list, or a People Database search. Each lead needs an email (email steps) or a LinkedIn URL (LinkedIn steps), plus every custom variable the copy uses.
- A campaign name. Default: `<Motion> | <Audience> | Daniel`, for example `Security Context | Security Heads | Daniel`.
- The sender is Daniel unless the user names someone else.

## Steps

1. **Check the copy is approved.** If the user has not said "go" on the exact text in this conversation, show it and ask. Ask whether Daniel has approved the exact text. If he has not, the campaign can still be built as a draft, and the report in step 8 says his approval is pending. Do not change approved text while pushing; if something must change, show the change and ask again.
2. **Check the leads.** Show a table: name, company, email, LinkedIn URL, and each custom variable. Flag leads missing a field the copy needs. Leave them out or ask the user to fill them; never push a lead that would render an empty variable with no fallback. Leave out a third person from the same company (the limit is two per company in one campaign), anyone already in another campaign, and anyone on the do-not-contact rules of the business context. Mark leads in Germany and Austria: they get the LinkedIn branch only. If emails or LinkedIn URLs are missing and the user wants lemlist to find them, state the credit cost (find email 5 credits per email found, LinkedIn enrichment 1 per profile) for the whole list and wait for a yes.
3. **Show the plan** in one message: campaign name, each step (type, delay in days, first line), number of leads, enrichment options and their maximum credit cost. Ask for a yes to creating the draft campaign and, separately named, a yes to adding the leads. Without a yes for the leads, create the campaign and skip step 6.
4. **Create the campaign.** Use lemlist `create_campaign_with_sequence` with the name and the timezone of the leads, with no first step when the flow starts on LinkedIn.
   C-level leads go in their own campaign, never mixed with other seniorities. For a campaign to C-level readers, the plan in step 3 also names the sending window from `docs/c-suite.md` (Tuesday to Thursday, 7 to 9 in the morning in the lead's time zone, never Friday afternoon), and tells the user to set it in the campaign schedule, since this skill does not schedule sending.
4a. **Set Daniel as the sender.** Read `get_senders` with the campaign id, find Daniel, and make him the only sender with `replace_campaign_senders`: his LinkedIn profile and his mailboxes on outreach domains only. Never a mailbox on chainloop.dev, chainloop.com or chainloop.io. If lemlist assigned someone else, say who and that it was changed. If Daniel's account shows an error diagnostic, stop and report it.
5. **Add the remaining steps** with `add_sequence_step` (with `userConfirmed: true`, since the user approved the plan in step 3), in order, using the step ids the previous response returns:
   - Follow-up emails: type `email`, no subject so they thread as replies, unless the sequence gives them their own subject.
   - Default flow, as the live Daniel campaigns are built: `linkedinInvite` with the note in `message` (200 characters at most), then a `conditional` step with `conditionKey: linkedinInviteAccepted`, `delayType: within`, 3 days. Accepted branch: DM 1 after 1 day, DM 2 "no reply" version 3 to 5 days later, then `endSequence`. Fallback branch: `linkedinWithdrawInvitation`. The emails follow the conditional in the main sequence, so only leads who did not accept get them. The "replied" version of DM 2 is not a step, because a reply stops the lead (use it with `reply-handler`).
   - Optional touch 0 before the invite: `linkedinVisit` or `linkedinLikeLastPost`.
   - People already connected to Daniel skip the invite: start with a `conditional` on `linkedinNetworkCheck` when the list may hold his connections.
   - Leads in Germany and Austria go in a separate LinkedIn-only campaign with no email steps.
   - Use lemlist variables as written in the copy (`{{firstName}}`, `{{companyName}}`, custom ones).
6. **Add the leads** with `add_leads_to_campaign` (max 100 per call), with `companyDomain` on every lead and custom variables in `customVariables`. Turn on `deduplicate` so leads already in another campaign are skipped. Report the outcome per lead (added, skipped, failed and why).
7. **Check readiness** with `validate_campaign_readiness` after the writes come back. Report errors and what to fix. For sender errors, read `get_campaign_senders` and report its diagnostics.
8. **Stop.** Give the campaign name and id, the sender, and whether Daniel's approval of the text is pending. The campaign is launched in lemlist by a person, after Daniel has approved.

## Rules

- Never call `launch_campaign` or `set_campaign_state`, and never start, resume or schedule sending. Launching is the user's job in lemlist.
- Never spend credits without a yes on the stated maximum.
- If a step fails, stop, report what exists so far, and do not retry blindly or create a second campaign.
