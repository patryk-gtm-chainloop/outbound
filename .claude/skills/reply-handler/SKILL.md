---
name: reply-handler
description: Use when a prospect replies to outreach. Classifies the reply (interested, soft interest, objection, not now, wrong person, question, hard no, out of office), reads what they really mean, and drafts 2-3 short responses plus the next step. Reads the thread from the lemlist inbox or from pasted text. Say "handle this reply" or "what do I answer" plus the name.
---

# Reply handler

Every reply is a relationship. Even a "no" should leave them thinking the sender was helpful.

## Input

A pasted reply, or a prospect name. With a name, find the contact in lemlist (`search_contacts`), then read the thread with `get_inbox_conversation` (leave `markAsRead` off). Read the whole thread, not just the last message.

## Steps

1. **Load our context.** Call lemlist `get_business_context` for answers to product questions and proof points. Read `docs/daniel-voice.md`: the reply arrived in Daniel's inbox or LinkedIn and the answer goes out as him, with his calendar link from that file. Never invent pricing, features or customers; if the answer is not in the context, say what is missing and leave a placeholder.
2. **Classify:**

   | Type | Example | Response strategy |
   |---|---|---|
   | Interested | "Sure, let's talk" | Make booking effortless: 2 specific times or the scheduling link. Say in one line what they get from the call. |
   | Soft interest | "Maybe later, send info" | Send one useful thing now, propose a specific date to reconnect. |
   | Objection | "We use X", "no budget", "tried it" | Acknowledge, ask one question about their situation, or exit gracefully with value. Do not argue. |
   | Not now / timing | "Revisit in Q2" | Agree, offer something useful for later, ask permission for a dated check-in. |
   | Wrong person | "Talk to Sam" | Thank them, ask for the intro or permission to mention their name. |
   | Question | "How is this different from X?" | Answer it directly first, then offer to go deeper. |
   | Hard no / unsubscribe | "Not interested, remove me" | Thank them, confirm removal, no pitch. |
   | Out of office | Auto-reply | No reply. Note the return date and any named alternate contact. |

3. **Read the subtext:** tone (formal or casual), urgency (1-5), buying role, and whether "not now" is real interest or a polite no.
4. **Draft 2-3 responses** with different styles (for example direct, value-first, ultra-short). Each is 3-5 sentences max, one question max, in their language and matching their tone. Run `refine-copy` on them (message type: reply) and show only the refined drafts. When the user edits an option or asks for a change, run `refine-copy` again on the new text before showing it.
5. **Next steps.** Do the lemlist action (mark interested, pause or stop the lead in its campaign, add a dated task) and report what was done.

## Output

```
**Type:** <type> | **Tone:** <...> | **Urgency:** <1-5> | **Role:** <...>
**What they mean:** <one line>

**Option 1 (<style>):** <draft>
**Option 2 (<style>):** <draft>
**Option 3 (<style>):** <draft>

**Do not say:** <1-2 things to avoid here>
**Done in lemlist:** <action taken, follow-up date>
```

## Rules

- Drafts follow "Write like a person" in `docs/daniel-voice.md`, and no draft is shown or handed over for sending before it has passed `refine-copy` since its last edit. This holds for email and LinkedIn replies alike.
- Nothing is sent from this skill. Daniel approves the exact text, and it is sent from his account in lemlist or his mail client.
- A hard no or unsubscribe gets no further outreach. Add them to the lemlist unsubscribe list right away and report it.
