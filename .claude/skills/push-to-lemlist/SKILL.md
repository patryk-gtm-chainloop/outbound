---
name: push-to-lemlist
description: Use to load an email and/or LinkedIn sequence into lemlist as a draft campaign and add the researched leads. Creates the campaign and steps, enriches and adds leads with their custom variables, and checks readiness, without asking first, then reports what changed. Launches a campaign only when the user names it and says so. Say "push this sequence to lemlist" or "create the campaign in lemlist".
---

# Push to lemlist

Turn copy and a lead list into a draft lemlist campaign without asking first, then report what was built. A campaign is launched only when the user says so in the conversation, naming that campaign.

## Input

- The approved sequence from `write-email-sequence` and/or `write-linkedin-sequence` (text exactly as approved).
- Leads: from the conversation, a pasted list, or a People Database search. Each lead needs an email (email steps) or a LinkedIn URL (LinkedIn steps), plus every custom variable the copy uses.
- A campaign name. Default: `<Motion> | <Audience> | Daniel`, for example `Security Context | Security Heads | Daniel`.
- The sender is Daniel unless the user names someone else.

## Steps

1. **Check the copy is approved.** If the user has not approved the exact text in this conversation, build the draft anyway and say so in the step 8 report. Ask whether Daniel has approved the exact text. If he has not, the campaign can still be built as a draft, and the report in step 8 says his approval is pending. Do not change approved text while pushing; if something must change, show the change and ask again.
1a. **Check the copy passed `refine-copy`.** Every message and subject to be pushed must have passed `refine-copy` in this conversation since its last edit. If one has not (pasted copy, or edited since), run `refine-copy` on it first and push the refined text. If that changes approved text, show the change and ask, as in step 1. Run it as well on the custom variable values of the leads (its step 1a).
2. **Check the leads.** Show a table: name, company, email, LinkedIn URL, and each custom variable. Flag leads missing a field the copy needs. Leave them out or ask the user to fill them; never push a lead that would render an empty variable with no fallback. Leave out a third person from the same company (the limit is two per company in one campaign), anyone already in another campaign, and anyone on the do-not-contact rules of the business context. Mark leads in Germany and Austria: they get the LinkedIn branch only. If emails or LinkedIn URLs are missing, run the lemlist enrichment without waiting. State the cost per item (find email 5 credits per email found, LinkedIn enrichment 1 per profile) and report the credits spent.
3. **Show the plan** in one message, as a statement of what is about to be built and not a request: campaign name, each step (type, delay in days, first line), number of leads, enrichment and its cost per item. Then go on to step 4. If the target campaign is already running, stop and ask before adding leads to it.
4. **Create the campaign.** Use lemlist `create_campaign_with_sequence` with the name and the timezone of the leads, with no first step when the flow starts on LinkedIn.
   C-level leads go in their own campaign, never mixed with other seniorities. For a campaign to C-level readers, the plan in step 3 also names the sending window from `docs/c-suite.md` (Tuesday to Thursday, 7 to 9 in the morning in the lead's time zone, never Friday afternoon), and tells the user to set it in the campaign schedule, since this skill does not schedule sending.
4a. **Set Daniel as the sender.** Read `get_senders` with the campaign id, find Daniel, and make him the only sender with `replace_campaign_senders`: his LinkedIn profile and his mailboxes on outreach domains only. Never a mailbox on chainloop.dev, chainloop.com or chainloop.io. If lemlist assigned someone else, say who and that it was changed. If Daniel's account shows an error diagnostic, stop and report it.
5. **Add the remaining steps** with `add_sequence_step` (with `userConfirmed: true`, on the user's standing instruction to work in lemlist without asking), in order, using the step ids the previous response returns:
   - Follow-up emails: type `email`, no subject so they thread as replies, unless the sequence gives them their own subject.
   - Default flow, as the live Daniel campaigns are built: `linkedinInvite` with the note in `message` (200 characters at most), then a `conditional` step with `conditionKey: linkedinInviteAccepted`, `delayType: within`, 3 days. Accepted branch: message 1 after 1 day, message 2 4 days later, then `endSequence`. Fallback branch: `linkedinWithdrawInvitation`. The emails follow the conditional in the main sequence, so only leads who did not accept get them. The reply version is not a step, because a reply stops the lead (use it with `reply-handler`).
   - Optional touch 0 before the invite: `linkedinVisit` or `linkedinLikeLastPost`.
   - People already connected to Daniel skip the invite: start with a `conditional` on `linkedinNetworkCheck` when the list may hold his connections.
   - Leads in Germany and Austria go in a separate LinkedIn-only campaign with no email steps.
   - Use lemlist variables as written in the copy (`{{firstName}}`, `{{companyName}}`, custom ones).
6. **Add the leads** to the draft or paused campaign with `add_leads_to_campaign` (max 100 per call), with `companyDomain` on every lead and custom variables in `customVariables`. Turn on `deduplicate` so leads already in another campaign are skipped. Report the outcome per lead (added, skipped, failed and why).
7. **Check readiness** with `validate_campaign_readiness` after the writes come back. Report errors and what to fix. For sender errors, read `get_campaign_senders` and report its diagnostics.
8. **Report.** Give the campaign name and id, the sender, what was built, the leads added, the credits spent, whether the user approved the exact text, and whether Daniel's approval of the text is pending. Never launch, start, resume or schedule the campaign unless the user says so in the conversation, naming that campaign.

## Rules

- NEVER launch, start, resume or schedule a campaign unless the user says so in the conversation, naming that campaign. `launch_campaign` and `set_campaign_state` are forbidden until then.
- Work in lemlist without asking, then report what changed: creating draft campaigns, adding and editing steps, updating leads, adding leads to a draft or paused campaign, and enrichment.
- Still ask first before: adding leads to a campaign that is already running, sending a one-off message or reply from the lemlist inbox, permanent deletes (leads, steps, campaigns), and purchases (domains, mailboxes).
- Report credits spent after every enrichment.
- Never write copy in this skill. Do not use lemlist AI variables, AI columns or `personalize_step_for_lead` to generate text for a lead unless that text then passes `refine-copy` before the campaign can send it.
- If a step fails, stop, report what exists so far, and do not retry blindly or create a second campaign.
