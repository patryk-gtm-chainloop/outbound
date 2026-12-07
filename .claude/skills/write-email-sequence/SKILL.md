---
name: write-email-sequence
description: Use to write a cold email sequence for a prospect or a persona. Writes a 4-email sequence (first touch, two follow-ups with new angles, a short breakup), tuned to IC, manager or VP buyers, with lemlist variables. Also writes a single first-touch email or one follow-up on request. Say "write an email sequence for <person>" or "write a VP sequence for <persona>".
---

# Write email sequence

Each email earns the next one. Email 1 starts a conversation; it does not pitch.

## Input

- **Who:** one person (use the `research-person` output if present) or a persona for a campaign.
- **Angle:** from `research-person` or `research-company` if present, otherwise ask for or infer one.
- **Optional:** number of emails (default 4), whether it runs alongside a LinkedIn sequence, the sender's name.

Ask only for what is missing, in one message.

## Steps

1. **Load our context.** Call lemlist `get_business_context`. Take the problem, proof points and customer names only from there or from the user.
2. **Set the seniority level** and use it for every email:

   | Seniority | Talk about | Opening move | Ask |
   |---|---|---|---|
   | VP / C-level | Business outcome, risk, accountability | Strategic tension or trigger | A short exchange of views, never "a demo" |
   | Manager | Team execution, recurring friction | A problem their team lives with weekly | Low-risk look at whether it applies |
   | IC | Daily work, tools, wasted hours | A specific moment in their day | Curiosity, or something they can share upward |

3. **Plan the arc.** One pain per email, and each email uses a different angle and a different CTA type:

   | # | Day | Job | CTA type |
   |---|---|---|---|
   | 1 | 0 | Name the tension or trigger. No product. | Insight or diagnostic question (no meeting ask) |
   | 2 | +3 | Go one layer deeper: the root cause of email 1's pain. Mention what we do in one line with one real proof point. | Resource or benchmark |
   | 3 | +7 | New entry point: another stakeholder's pressure, timing, or the cost of waiting. | Direct, specific 15-minute ask with a scheduling link |
   | 4 | +12 | Short breakup. Make "not now" or "wrong person" easy to say. | Ask who owns this, or permission to close the loop |

4. **Write each email.**
   - Subject: 2 to 4 words, lowercase, reads like an internal email. Different subject on every email, or `Re:` thread for email 2 if the user prefers threading.
   - Opening line: 10 to 20 words, about them, not a question, does not start with "I", no compliment.
   - Body: short lines that read on a phone. Each sentence does one job.
   - Length: email 1 max 90 words; emails 2 and 3 max 110; email 4 max 50.
   - Personalization uses lemlist variables: `{{firstName}}`, `{{companyName}}`, plus custom variables such as `{{trigger}}` or `{{icebreaker}}`. List every custom variable used and what goes in it. Never fake personalization for a field that will be empty.
   - Sign off with the sender's first name only.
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
- To load the result into lemlist, hand it to `push-to-lemlist`.
