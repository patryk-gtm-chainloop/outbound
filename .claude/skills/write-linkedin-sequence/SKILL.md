---
name: write-linkedin-sequence
description: Use to write a LinkedIn outreach sequence for a prospect or persona -- the connection request note, the first DM after they accept, and the follow-up DM in two versions (they replied, or no reply). Optional engagement touch before the invite. Say "write a LinkedIn sequence for <person>" or "connection note for <LinkedIn URL>".
---

# Write LinkedIn sequence

LinkedIn is a conversation, not an inbox. Someone who accepted a request is open to a chat, not to a pitch.

## Input

Same as `write-email-sequence`: who (person or persona), angle, seniority. Also: does an email sequence run in parallel?

## Steps

1. **Load our context.** Call lemlist `get_business_context`.
2. **Pick the signal.** Use a post, role change, event or company trigger from `research-person` or `research-company`. With no signal, use a tension common to the role and say so.
3. **Write the touches.**

   | Touch | When | Job | Limits |
   |---|---|---|---|
   | 0. Engagement (optional) | 1-3 days before invite | Visit the profile, or a real comment on a recent post | Comment adds a view, not praise |
   | 1. Connection note | Day 0 | Give a reason to accept | Max 200 characters (300 only for Premium senders). No pitch, no product, no question about a call. Sending with no note is fine and often works; say which you recommend. |
   | 2. DM 1 | When accepted | Start a conversation | 40-70 words. No company or product name, no meeting ask. Opens with an observation, ends with one genuine question. |
   | 3a. DM 2 (they replied) | Within 24h of reply | Build on what they said, offer something concrete | 40-80 words. A soft call suggestion with a scheduling link is fine. |
   | 3b. DM 2 (no reply) | 3-5 days after DM 1 | Fresh angle, give value with no strings | 40-80 words. Do not mention DM 1. Softest possible CTA. |

4. **Tone by seniority.** VP: peer to peer, brief, a strategic observation. Manager: name a friction they live with. IC: casual and specific to their day.
5. **Multichannel.** If an email sequence runs too, DM 1 uses a different pain from email 1, and a reply on either channel stops the other. Note this in the output.
6. **Run `refine-copy`** on every message and fix what fails.

## Output

```
### LinkedIn sequence: <person or persona> | <seniority> | signal: <signal or "none, tension-based">

**Touch 0 (optional):** <what to engage with, draft comment if any>
**Connection note** (<n> chars): <text>  | Recommend: <note / no note>, because <...>
**DM 1:** <text>
**DM 2a (replied):** <text>
**DM 2b (no reply):** <text>

Notes: <angle of each touch; one thing to A/B test>
```

## Rules

- Never "Thanks for connecting!", "I saw your profile and thought...", or "I wanted to reach out because...".
- One question per message at most.
- No emojis, no links in the connection note.
- Never invent a mutual connection, event or post.
