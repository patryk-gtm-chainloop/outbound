# Outbound

Skills that research people and companies and write cold email and LinkedIn sequences. The skills live in `.claude/skills/`.

## Rules for every skill

- **Business context comes from lemlist.** Before writing or scoring anything, read the team's business context with the lemlist `get_business_context` tool. It holds what we sell, the ICP, personas, value props and proof points. Do not copy that context into this repo. If it is empty, say so and ask the user for the missing facts. Do not guess them.
- **Never invent facts.** Use only proof points, customer names and numbers from the business context or the user. Mark every claim about a prospect as verified (with its source) or inferred. A claim with no source is not used.
- **Nothing goes out without approval.** Show the exact text and wait for an explicit "go" before anything sends, launches or writes to lemlist. Drafts are fine.
- **Credits cost money.** Before any lemlist call that spends credits (enrichment, find email, find phone), state the maximum cost and wait for a yes.
- **Writing style:** no em dashes or en dashes, plain words, short sentences, no emojis in outreach copy. `refine-copy` is the last pass on every message.
- **Language:** write in the prospect's language when known, otherwise in the user's language.

## Flow

`research-company` -> `research-person` -> `write-email-sequence` / `write-linkedin-sequence` (each ends with `refine-copy`) -> `push-to-lemlist`. Replies go to `reply-handler`. Each skill also works on its own.
