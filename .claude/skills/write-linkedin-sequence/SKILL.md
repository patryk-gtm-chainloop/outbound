---
name: write-linkedin-sequence
description: Use to write LinkedIn outreach for a prospect or a campaign segment. Writes the connection note, a first message that opens on a pain-led question, and a follow-up message that shares a resource. Say "write a LinkedIn sequence for" plus a person or a segment, or "connection note for" plus a LinkedIn URL.
---

# Write LinkedIn sequence

LinkedIn is a conversation. The note gives one true reason to connect, the first message asks about a problem they have and offers something useful, and the second shares something we wrote.

This pattern was set by the user in December 2026. It mirrors `write-email-sequence`, so a lead gets the same story on either channel.

## Input

Same as `write-email-sequence`: who (a person or a segment) and the researched fact that is the reason to write. If the email for this segment exists, start from it.

## Steps

1. **Load our context.** Call lemlist `get_business_context`. Read `docs/daniel-voice.md` and write as Daniel, first person. The messages go out from his profile. Where the context or the voice file give a different rule for the opener, the length or the ask, the pattern below wins, because it is the newer decision.
2. **Write the three touches** below.
3. **Check the note length** with real values filled in.
4. **Run the self-check** and fix every miss before showing the draft.
5. **Run `refine-copy`**, and again on any message the user asks to change, before showing the new version. An opening question in message 1 passes, and so does a two-option offer.

## The touches

| Touch | When | Job | Limits |
|---|---|---|---|
| Connection note | Day 0 | One true, researched reason to connect | 200 characters once the variables are filled in. No pitch, no question, no link. |
| Message 1 | 1 day after they accept. At once for people already connected to Daniel. | The question, Chainloop with one proof, the offer | 40 to 70 words. No greeting line, never "Thanks for connecting". |
| Message 2 | 4 days later, if no reply | Share something we wrote, soft offer | 30 to 60 words. One link on its own line. Does not mention message 1. |
| Reply version | Within 24 hours of a reply | Build on what they said, offer something concrete | 40 to 80 words. Written with `reply-handler`, not a campaign step. |

Optional touch before the invite: a profile visit, or a real comment on a recent post that adds a view and no praise.

### Connection note

Shape: `{{firstName}}, <the researched fact about their company>. I work on <the problem, in plain words>. Glad to connect.`

- The fact is about the company or the pressure on it, never about the reader's own title or team. "You run security at ..." is banned.
- Count the characters for the longest real case (longest first name, company name and signal). If one lead goes over 200, shorten the template, not the lead.

```
{{firstName}}, {{companyName}} has already {{pqcStep}}. I work on showing that progress release by release. Glad to connect.

{{firstName}}, {{bankSignal}} I work on how vendors like {{companyName}} answer that. Glad to connect.
```

### Message 1

The same three parts as the first email, without the greeting and sign-off.

1. **The question.** One question about a concrete moment where the problem shows up for them. Do not repeat the fact the note already used.
2. **Chainloop.** "At Chainloop we ..." or "We've found ... Chainloop ...", in plain words, with one proof line.
3. **The offer.** Two ways to get value, ending on a short question.

```
How are you keeping track of what's still on RSA in each {{companyName}} release?

At Chainloop we check each build against your rules and show what RSA is gone and what's still open. A US Fortune 500 company uses us.

Happy to run it on one of your repos and send you what we find. Want me to?
```

```
When a {{buyerType}} customer asks {{companyName}} to prove its products are ready for post-quantum, what do you send them?

We've found that proof is hard to pull together after the fact. Chainloop checks every build against one set of rules and keeps the record, so it's ready when they ask. A US government system integrator uses us.

Happy to walk you through it on a short call, or send a use case first. What works?
```

### Message 2

```
We wrote up a real scan, in case it's useful. 3 of 6 open source projects still had RSA or elliptic-curve, down to the file and line.
https://chainloop.dev/blog/post-quantum-governance/

Glad to do the same for a {{companyName}} repo if you'd like to see it.
```

One concrete finding from the resource, the link, one soft offer. Use a different finding from the one in message 1.

## Rules shared with the email skill

- **Never tell them what they already know about themselves:** not their title, their team or who their customers are.
- **Not generic.** If the question could go unchanged to any company in the segment, add the researched fact or a more specific moment.
- **No assumptions about how they work today.** Ask, or speak from our own experience ("We've found ...").
- **No "I'm writing because", "I read", "I saw", "I noticed".**
- **Plain words,** short sentences that still flow, no jargon, no abbreviation the reader may not know.
- **One proof line,** from the business context or our own work. Never extend a customer descriptor.
- **The offer fits the segment:** run it on a repo and send what we find, a sample, a use case, or 15 minutes. Never the word "free", avoid "now". Say "show you in 15 minutes", not "a demo of the platform".
- **Short company names,** the way people say them.
- **Variables:** for each custom variable write what goes in it, the grammar it must fit and one filled example. No variable for their title or team in the copy. A lead with an empty variable is held back.

## Who gets LinkedIn

- LinkedIn invites are scarce. Only leads the user routes to LinkedIn get the invite: the larger or standout accounts, and every lead in Germany and Austria (no cold email there).
- People already connected to Daniel get messages 1 and 2 and no email.
- A lead gets one channel, so the messages and the emails may use the same question.
- The campaign flow itself is built by `push-to-lemlist`.

## Self-check before showing anything

1. The note states a fact about their company, not about them, and fits in 200 characters for the longest real case.
2. Message 1 opens on a question about their problem and does not repeat the note.
3. Nothing tells them their own title, team or customers.
4. No claim about how they work today.
5. One proof line, two-option offer, short closing question.
6. Message 2 has one finding, one link on its own line, one soft offer, and no reference to message 1.
7. No emojis, no hashtags, no bold, at most one question per message.

## Output

Show the touches filled in for one real lead first, then the templates.

```
### LinkedIn: <segment or person> | reason to write: <the researched fact>

**Connection note** (<n> characters for the longest lead): <text>
**Message 1:** <text>
**Message 2:** <text>

Variables: <name: what goes in it, grammar, example>
Open: <anything that still needs Daniel's or Miguel's confirmation>
```

Keep the notes to a few lines.

## Rules

- Never invent a mutual connection, an event, a post, a proof point or a number.
- One question per message at most.
- Daniel approves the exact text before launch. Say so in one line.
