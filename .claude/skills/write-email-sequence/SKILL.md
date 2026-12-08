---
name: write-email-sequence
description: Use to write a cold email sequence for a prospect or a persona. Writes a 4-email sequence (first touch, two follow-ups with new angles, a short breakup), tuned to IC, manager or VP buyers, with lemlist variables. Also writes a single first-touch email or one follow-up on request. Say "write an email sequence for" plus a person or "write a VP sequence for" plus a persona.
---

# Write email sequence

Each email earns the next one. Email 1 starts a conversation; it does not pitch.

## Input

- **Who:** one person (use the `research-person` output if present) or a persona for a campaign.
- **Angle:** from `research-person` or `research-company` if present, otherwise ask for or infer one.
- **Optional:** number of emails (default 4), whether it is the email branch of a LinkedIn-first flow (the default) or email only.

The sender is Daniel unless the user names someone else. Do not ask.

Ask only for what is missing, in one message.

## Steps

1. **Load our context.** Call lemlist `get_business_context`. Take the problem, proof points and customer names only from there or from the user. Read `docs/daniel-voice.md` and write as Daniel, first person.
2. **Set the seniority level** and use it for every email:

   | Seniority | Talk about | Opening move | Ask |
   |---|---|---|---|
   | VP / C-level | Business outcome, risk, accountability | Strategic tension or trigger | A short exchange of views, never "a demo" |
   | Manager | Team execution, recurring friction | A problem their team lives with weekly | Low-risk look at whether it applies |
   | IC | Daily work, tools, wasted hours | A specific moment in their day | Curiosity, or something they can share upward |

   When the reader is C-level (CEO, CTO, CISO, CIO), read `docs/c-suite.md` first. It changes the length, the opening, the subject line and the send time for that reader.

3. **Plan the arc.** One pain per email, and each email uses a different angle and a different CTA type:

   | # | Day | Job | CTA type |
   |---|---|---|---|
   | 1 | 0 | Name the tension or trigger. No product. | Insight, diagnostic question, or an offer to run something on their public code (no meeting ask) |
   | 2 | +3 | Go one layer deeper: the root cause of email 1's pain. Mention what we do in one line with one real proof point, from our own repo where possible. | Resource or benchmark. In the security context motion, the offer may name 15 minutes here. |
   | 3 | +7 | New entry point: another stakeholder's pressure, timing, or the cost of waiting. | Direct 15-minute ask |
   | 4 | +12 | Short breakup in Daniel's words. Make "not now" or "wrong person" easy to say. | His calendar link with "or send me a few times that work", or ask who owns this |

4. **Write each email.**
   - Follow "Write like a person" in `docs/daniel-voice.md`: no "it's not X, it's Y" frames, no dashes, mixed sentence lengths joined with commas where natural, simple words, no abbreviation the reader may not know, capitals only where they belong.
   - Subject: 2 to 4 words, lowercase, reads like an internal email. Different subject on every email, or `Re:` thread for email 2 if the user prefers threading.
   - Opening line: 10 to 20 words, about them, not a question, does not start with "I", no compliment.
   - Body: short paragraphs that read on a phone, in sentences of mixed length.
   - Length: email 1 max 90 words; emails 2 and 3 max 110; email 4 max 50. For a C-level reader: email 1 is 100 to 150 words, no email is under 50 and none is over 150.
   - Personalization uses lemlist variables: `{{firstName}}`, `{{companyName}}`, plus custom variables such as `{{trigger}}` or `{{icebreaker}}`. List every custom variable used and what goes in it. Never fake personalization for a field that will be empty.
   - Greeting "Hey {{firstName}}," and sign-off "Best," then "Daniel", per the voice file. Neither counts toward the length.
   - When a line depends on a custom variable such as `{{repo}}`, write it with a Liquid fallback so it reads well when the variable is empty: `{% if repo and repo != "" %}Want me to run it on {{repo}}?{% else %}Want me to run it on one of your public repos?{% endif %}`
5. **Run `refine-copy`** on every email and fix what fails before showing the result.

## Output

```
### Sequence: <persona or person> | <seniority> | angle: <one line>
Variables: {{firstName}}, {{companyName}}, <custom: meaning>

**Email 1 (day 0)**
Subject: <...>
<body>

**Email 2 (day +3)**
...

### Notes
- Arc: <one line per email: which pain, which CTA type>
- A/B idea: <one element worth testing>
- With LinkedIn: <which touch goes on LinkedIn and when, if it runs alongside>
```

## Rules

- Never "just checking in", "following up", "circling back", "bumping this", or "did you see my last email".
- Never stack two pains or two asks in one email.
- No features list. One proof point per email at most, and only real ones.
- If the user wants a meeting ask in email 1, do it, and say it usually lowers replies.
- Daniel approves the exact text before launch. Say so when you present the sequence.
- To load the result into lemlist, hand it to `push-to-lemlist`.
