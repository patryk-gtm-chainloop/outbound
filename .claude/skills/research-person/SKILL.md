---
name: research-person
description: Use to research one prospect before writing to them. Takes a LinkedIn URL, pasted profile, or name plus company and returns their role, priorities, public signals, and the strongest outreach angle with two backups. Say "research this person", "find an angle for" plus a LinkedIn URL.
---

# Research person

Find the one angle most likely to get this person to reply.

## Input

Any of: a LinkedIn URL, pasted profile text, a screenshot or PDF of the profile, or name plus company. Optional: channel (email or LinkedIn) and any prior touch (event, post they liked, inbound).

## Steps

1. **Load our context.** Call lemlist `get_business_context` for personas, pains and proof points. Reuse it for the rest of the conversation.
2. **Get the profile.**
   - Check lemlist first: `search_contacts` or `search_campaign_leads` by name, email or LinkedIn URL. A People Database search (`lemleads_search`, people mode) by name and company returns title, seniority, department and location for free.
   - LinkedIn pages are mostly behind a login. If the profile text is not available, ask the user to paste the profile, or the About and Activity sections.
   - Paid LinkedIn enrichment in lemlist costs credits (1 per profile). Run it when the profile is needed and report the credits spent.
3. **Company context.** If a `research-company` brief exists in this conversation, use it. Otherwise do a quick pass: what the company does and one recent trigger.
4. **Read the signals**, strongest first:
   - Recent posts, comments and shares: topics, frustrations, tools they evaluate, hiring.
   - Time in role: under 6 months means a new mandate and an evaluation window.
   - Headline and About: what they chose to say about themselves, their words.
   - Career path: moves, promotions, past employers that are our customers or competitors' customers.
   - Talks, podcasts, articles, GitHub, conference appearances.
   - Shared ground with Daniel, the sender: Bitnami or VMware in their past, open source projects, events he attends (KubeCon, RSAC, Black Hat, Open Source in Finance Forum), mutual connections the user names.
   - For a C-level person, look hardest for two things, in this order: a person they and Daniel both know, and recent news about their company (an acquisition, quarterly results, a public initiative). See `docs/c-suite.md`. Their university does not count as a signal.
4a. **Check history with Daniel.** Look in lemlist (`search_contacts`, then `get_inbox_conversation`) and HubSpot for an earlier thread, an existing LinkedIn connection, or a campaign they are already in. If there is one, say so at the top: a second cold touch from the same person reads badly.
5. **Place them.** Seniority (IC, manager, VP or C-level), function, and buying role (decision maker, champion, influencer, user). Map them to one persona from our business context.
6. **Pick angles.** Cross the signals with the pains we solve for that persona. Give a primary angle and 2 backups. Each angle names the signal it uses, the pain it points to, and why now.

## Output

```
# <Name>, <title> at <company>

**Seniority / role:** <IC|Manager|VP|C-level>, <buying role>, persona: <persona>
**In role since:** <date or "unknown">
**Likely top of mind:** <2-3 bullets, each with its source>

## Signals
- <signal> (<source>) [verified | inferred]

## Angles
1. **Primary:** <angle>. Signal: <...>. Pain: <...>. Why now: <...>.
   Opening question idea: "<one question about a concrete moment where the problem shows up for them, tied to a fact about their company>"
2. **Backup:** ...
3. **Backup:** ...

## Avoid
<topics or claims that would land badly with this person>
```

## Rules

- Never make up a post, talk or quote. If there are no public signals, say so and use a role-based tension angle.
- Do not reference personal life (family, health, location history). Stay on work.
- Hand the result to `write-email-sequence` or `write-linkedin-sequence`.
