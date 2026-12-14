# Chainloop outbound

This project is for Chainloop outbound: account research, sequence writing and lemlist campaigns. The skills live in `.claude/skills/`.

## Business context first

Before any research or copy, call lemlist `get_business_context`. It is the only source for positioning, ICPs, motions, angles, copy rules and claim rules. Read it fresh in every conversation; do not work from memory of it, and do not copy it into this repo. Where it conflicts with a rule in a skill, the business context wins. If it is empty, stop and ask for the missing facts.

## Sender: Daniel

All campaigns go out as Daniel Liszka, from his LinkedIn profile and his outreach mailboxes. Miguel or anyone else is the sender only when the user says so for that campaign.

- Write every message in Daniel's voice, first person. Read `docs/daniel-voice.md` before writing or refining any copy. It is the source for register, greeting, sign-off and when the meeting ask may come. On those points it wins over the business context; on positioning, angles, proof and claim rules the business context wins.
- **Daniel has the final approval.** A draft campaign can be built in lemlist before he has approved. Nothing is launched and no reply is sent until Daniel has approved the exact text. Ask whether he has, and say in the output that his approval is pending when he has not.
- Daniel's one LinkedIn account and his mailboxes are shared by every campaign. Keep lead batches small and never add the same person to two campaigns.

- **C-level readers** (CEO, CTO, CISO, CIO): read `docs/c-suite.md` before researching or writing. It sets the opening, the subject line, the number of follow-ups and the send time for that reader.

## Which skill to use

| When the request is about | Use | Notes |
|---|---|---|
| A company: "research X", "is X a fit", a domain or company name | `research-company` | Check HubSpot first. Stop if the company is a customer or has an open deal, and say so. |
| A person: a LinkedIn URL, a name plus company, "find an angle for" | `research-person` | Run `research-company` first if there is no brief for their company yet. |
| Cold emails: a sequence, a first touch, a follow-up | `write-email-sequence` | Needs an angle. If there is no research in the conversation, research first. |
| LinkedIn: connection note, messages, a LinkedIn sequence | `write-linkedin-sequence` | Same as above. |
| Any outreach text, written here or pasted: "refine", "audit", "unslop" | `refine-copy` | Always the last pass before copy is shown, including copy written outside the writing skills. |
| A prospect replied | `reply-handler` | Drafts the reply and never sends it. Does the lemlist follow-up action and reports it. |
| Putting a sequence or leads into lemlist | `push-to-lemlist` | Builds without asking, launches only when told to. See lemlist rules below. |

A request that spans several rows runs them in order: `research-company` -> `research-person` -> `write-linkedin-sequence` and `write-email-sequence` -> `refine-copy` -> `push-to-lemlist`. The default campaign is one flow with both channels: a LinkedIn invite, messages if it is accepted, emails if it is not. Use the skill even when the request does not name it. Do not write research briefs or outreach copy freehand.

In the claude.ai plugin these skills are named `outbound:<name>`, and a bare name such as `refine-copy` means that skill. For this work use only them, even when another skill or tool looks close: not `br:sales-outreach`, `br:sales-research`, `br:mkt-unslop` or `br:mkt-content`, and not the copy writers of Apollo or lemlist (Apollo sequence drafting, lemlist AI variables or step personalization). Inbound demo requests stay with `br:sales-inbound`, and its draft reply goes through `refine-copy` like any other copy.

## Rules for every skill

- **Humanize before anything is shown, pushed or sent.** Every text a prospect will read passes `refine-copy` first, whichever skill or tool wrote it: emails and subjects, LinkedIn notes and messages, replies, and the custom variable values that fill them. After any change, by the user or by you, run `refine-copy` again on the changed message. Never show copy as final, push it to lemlist or hand it over for sending until it has passed since its last edit.
- **One angle per message.** Never stack two pains or two asks.
- **Never invent facts.** Proof points, customer names and numbers come only from the business context or the user. Mark each claim about a prospect as verified (with its source) or inferred.
- **lemlist:** work without asking and report what changed afterwards. This covers building campaigns, editing steps, updating and adding leads, and enrichment. NEVER launch a campaign without my explicit say. Still ask before: adding leads to a campaign that is already running, sending a one-off message or reply from the inbox, permanent deletes, and purchases.
- **Credits:** enrichment (find email, find phone, LinkedIn) runs without asking. Report the credits spent afterwards.
- **Writing style:** Daniel's voice per `docs/daniel-voice.md`. It must read as written by a person: no em, en or double dashes, no "it's not X, it's Y" frames, simple words, sentences of mixed length joined with commas where natural, no abbreviation the reader may not know, capitals only where they belong, no emojis.
- **Language:** write in the prospect's language when known, otherwise in the user's language.
