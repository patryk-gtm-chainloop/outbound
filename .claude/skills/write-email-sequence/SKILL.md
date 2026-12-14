---
name: write-email-sequence
description: Use to write cold emails for a prospect or a campaign segment. Writes a first email that opens on a pain-led question, a follow-up that shares a resource, and later emails on request, as lemlist templates with variables. Say "write an email sequence for" plus a person or a segment, or "write a follow-up for" plus a campaign.
---

# Write email sequence

One short email to one person. It asks about a problem they have, says what Chainloop does about it with one proof, and offers an easy next step. Nothing else.

This pattern was set by the user in December 2026 after many rounds of edits. Follow it as written so the first draft is the one that ships.

## Input

- **Who:** one person (use the `research-person` output if present) or a segment of a campaign.
- **Reason to write:** one researched fact about their company, from `research-person`, `research-company` or the lead table. If there is none, say so and ask for research. Do not write a generic email.
- **Optional:** number of emails (default 2), the resource to share in the follow-up.

The sender is Daniel unless the user names someone else. Do not ask. Ask only for what is missing, in one message.

## Steps

1. **Load our context.** Call lemlist `get_business_context`. Positioning, proof points, customer descriptors and claim rules come only from there or from the user. Read `docs/daniel-voice.md` for his voice and the "Write like a person" rules. Where the context, the voice file or `docs/c-suite.md` give a different rule for the opener, the length, the subject or the ask, the pattern below wins, because it is the newer decision.
2. **Write email 1** with the pattern below.
3. **Write the follow-up** (email 2). Write emails 3 and 4 only when the user asks for a longer sequence.
4. **Define the variables** (see Variables).
5. **Run the self-check** below and fix every miss before anyone sees the draft.
6. **Run `refine-copy`**, and again on any email the user asks to change, before showing the new version. Two of its checks are older than this pattern: an opener that is a question passes, and a two-option offer in email 1 passes.

## The pattern for email 1

50 to 100 words in the body, fewer when possible. Three short paragraphs.

| Part | What it does | How to write it |
|---|---|---|
| 1. The question | Shows why this person, through a problem | One question about a concrete moment where the problem shows up for them: a customer, a bank or an auditor asks for something, or a release ships. Tie it to the researched fact about their company. One more sentence of context is allowed (a sourced fact, a deadline). |
| 2. Chainloop | What we do and why trust us | "At Chainloop we ..." or "We've found ... Chainloop ...". One or two plain sentences on what it does for that problem, then one proof line. |
| 3. Next step | One easy yes | Offer two ways to get value and end on a short question: "Want me to?", "Which is easier?", "What works?" |

**Greeting and sign-off:** "Hey {{firstName}}," and "Best," then "Daniel". They do not count toward the length.

**Subject:** names the company and the topic, in plain lowercase apart from names. "{{companyName}} post-quantum progress", "rsa in {{companyName}} builds". Never "quick question" or the product name.

### Rules for the question

- **Never tell them what they already know about themselves.** Not their title, not their team, not who their customers are. "You run security at Forcepoint" to a CISO loses him in the first line. Use what we know to choose the question, do not recite it.
- **Not generic.** Test: could this line go to any company in the segment unchanged? If yes, add the researched fact or a more specific moment. "How sure are you about where RSA sits in your builds?" failed this test. "When a customer asks whether the passwords and secrets they keep in BeyondTrust will still be safe once quantum computers can break RSA, what do you tell them?" passed.
- **No assumptions about how they work today.** Never say their process is slow, manual or missing. Ask, or speak from our own experience: "We've found that proof is hard to pull together after the fact."
- **No "I'm writing because", "I read", "I saw", "I noticed".** Start on the question itself.
- When something is not required of them yet, say so plainly: "Nothing is required of vendors yet, but the questions will likely land with you."

### Rules for the Chainloop part

- Say what it does in words a 12 year old could follow: "checks each build against your rules", "finds it down to the file and line", "keeps the record".
- Sell it with confidence. The value ladder is find out, educate (developers and coding agents see the rules), enforce (block, with exceptions that have an owner and an end date).
- One proof line only: an approved customer descriptor ("A US Fortune 500 company uses us.") or a number from our own work ("We ran it on six open source projects and three still had RSA or elliptic-curve."). Never extend a descriptor ("uses us for this") beyond what the context says.

### Rules for the next step

- Offer value they can take without a meeting next to one that needs 15 minutes: run it on one of their repos and send what we find, send a sample or a use case, show it in 15 minutes.
- Fit the offer to the segment. Do not reuse one closing line across segments.
- Never the word "free". "Happy to run it on one of your repos" already says it. Avoid "now" and other spam words.
- Say "show you in 15 minutes", not "a demo of the platform".

### Worked examples (approved December 2026)

```
Subject: {{companyName}} post-quantum progress

Hey {{firstName}},

Since {{companyName}} {{pqcStep}}, how are you keeping track of what's still on RSA in each release?

At Chainloop we check each build against your rules and show what RSA is gone and what's still open. A US Fortune 500 company uses us.

Happy to run it on one of your repos and send you what we find. Want me to?

Best,
Daniel
```

```
Subject: {{companyName}} and post-quantum

Hey {{firstName}},

When a {{buyerType}} customer asks {{companyName}} to prove its products are ready for post-quantum, what do you send them? {{buyerSignal}}

We've found that proof is hard to pull together after the fact. Chainloop checks every build against one set of rules and keeps the record, so it's ready when they ask. A US government system integrator uses us.

Happy to walk you through it on a short call, or send a use case first. What works?

Best,
Daniel
```

## The follow-up (email 2)

Three days after email 1, in the same thread (no subject). 50 to 100 words.

1. A new question on a different side of the same problem. Never "following up", "checking in" or a recap of email 1.
2. One resource we wrote, described by what is in it, with the link on its own line. One link only.
3. Two options, one of them 15 minutes: "I can show you in 15 minutes, or run it on one of your repos first. Which do you prefer?"

```
Hey {{firstName}},

Some of {{companyName}}'s RSA will have to stay for a while. Who owns each of those cases, and when does each one end?

We wrote up how Chainloop handles it. Every exception gets an owner, a reason and an end date, and each release is checked against them.
https://chainloop.dev/blog/post-quantum-governance/

I can show you in 15 minutes, or run it on one of your repos first. Which do you prefer?

Best,
Daniel
```

## Longer sequences (only when asked)

| # | Day | Job | Ask |
|---|---|---|---|
| 3 | +7 | New entry point: another stakeholder's pressure, timing, or the cost of waiting | Direct 15 minutes, with https://calendly.com/danlishka "or send me a few times that work" |
| 4 | +12 | Short breakup in Daniel's words, under 50 words | "Who owns this on your team?" or the calendar link |

Each email has one pain and one ask, and none repeats an earlier one.

## Variables

- Use lemlist variables: `{{firstName}}`, `{{companyName}}`, plus custom ones. `{{companyName}}` holds the short name people say ("Ping", not "Ping Identity").
- For every custom variable, write down three things: what goes in it, the grammar it must fit, and one filled example. "`{{pqcStep}}`: what the company shipped or finished, as a past-tense phrase that reads right after the company name, no full stop. Example: finished its first crypto inventory." A signal variable is a full sentence with its own full stop and its source.
- Read each template aloud with the longest and the shortest real value filled in.
- Do not use a variable for their title or team in the copy.
- A lead with an empty variable is held back. Never ship a fallback that makes the line generic.

## Self-check before showing anything

Every line must pass. These are the edits the user has asked for more than once.

1. The first line after the greeting is a question about their problem, tied to a fact about their company.
2. Nothing tells them their own title, team or customers.
3. The question could not be sent unchanged to another company in the segment.
4. No claim about how they work today.
5. No "I'm writing because", "I read", "I saw".
6. Body is 50 to 100 words, plain words, no jargon, no abbreviation the reader may not know.
7. One proof line, from the business context or our own work.
8. The close offers two options and ends on a short question. No "free", no "now".
9. Company and customer names are written the short way people say them.
10. It reads like a note Daniel typed to one person, not like a campaign.

## Output

Show one email filled in for a real lead of each segment first, because the user judges the filled version. Then the template.

```
### <segment or person> | reason to write: <the researched fact>

**Email 1, as <first name> at <company> would get it**
Subject: <...>
<body>

**Email 2 (day +3, same thread)**
<body>

Variables: <name: what goes in it, grammar, example>
Open: <claims or offers that still need Daniel's or Miguel's confirmation>
```

Keep the notes to a few lines. The user wants the copy, not an essay about it.

## Rules

- One angle and one ask per email.
- Never invent a proof point, a customer or a number. Follow the claim rules in the business context.
- Do not criticise the reader's product or team.
- Daniel approves the exact text before launch. Say so in one line.
- To load the result into lemlist, hand it to `push-to-lemlist`.
