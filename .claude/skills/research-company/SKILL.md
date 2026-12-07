---
name: research-company
description: Use to research a target company before outreach. Takes a company name or domain and returns an account brief with what they do, recent triggers, likely pains with evidence, an ICP fit verdict, and which personas to target. Say "research acme.com" or "is Acme a fit".
---

# Research company

Produce a one-page account brief that a sequence can be written from. Every pain must point to evidence.

## Input

A company name, domain or website URL. Optional: a note on why the user is looking at it (event, inbound, referral).

## Steps

1. **Load our context.** Call lemlist `get_business_context`. Note the ICP, personas, the problems we solve and the proof points. If it is empty, ask the user for the ICP and offer before you continue.
2. **Resolve the domain** (lowercase, for example `acme.com`). If the name is ambiguous, ask which company.
3. **Check HubSpot.** Search HubSpot companies and deals by domain. If the company is a customer or has an open deal, stop and report who owns it and the deal stage. Continue only if the user says so. If HubSpot is not connected, say so and ask whether to continue without the check.
4. **Pull firmographics from lemlist.** Search the People Database in companies mode (`lemleads_search`) for the domain or name: industry, headcount, growth, HQ, technologies. Searching is free; do not run paid enrichment without asking.
5. **Web research.** Read the company site (home, product, about, careers, blog or news, customers or case studies) and search the web for recent news. Collect:
   - What they sell and to whom, in one sentence, in their own words.
   - Stage and size: funding, headcount, public or private.
   - Tech stack and tools, from job posts, engineering blog, GitHub.
   - Regulation they are exposed to, when relevant to our offer.
6. **Find triggers** from the last 6 months. A trigger is a change that creates new problems or budget:
   - New leader in the buying function (first 90 days is an evaluation window).
   - Funding round, acquisition, IPO prep.
   - Hiring in the function we sell to, especially many roles or a first hire.
   - Product launch, new market, new region.
   - Incident, outage, breach, compliance deadline, audit.
   - Tool change visible in job posts or their site.
   Give each trigger a date and a source link. Older than 6 months is context, not a trigger.
7. **Map triggers to pains.** For each likely pain, score 1 to 5 on severity, evidence strength, fit with our offer (from step 1) and urgency. Keep the top 3. A pain with no signal behind it is labelled "hypothesis".
8. **Fit verdict.** Compare against the ICP from step 1: Strong, Medium, Weak, or Not a fit, with one line why. Stop at Not a fit and say why, unless the user wants to continue.
9. **Who to target.** Name 2 to 3 personas from our business context that own the top pain, primary first. If the company exists in lemlist, read `get_company_contact_suggestions`; otherwise suggest a People Database search (`lemleads_search`, people mode, filtered by company and title). List any named people found with title and LinkedIn URL. Hand individuals to `research-person`.

## Output

```
# <Company> (<domain>)

**In one line:** <what they do, for whom>
**Snapshot:** <industry> | <headcount> | <stage/funding> | <HQ>
**Fit:** <Strong/Medium/Weak/Not a fit>, <why>

## Triggers
- <date> <trigger> (<source link>) -> <what it likely means for them>

## Likely pains
1. <pain> (score x/5, evidence: <signal>) [verified | hypothesis]
2. ...
3. ...

## Who to target
| Persona | Why them | Named people |

## Best angle
<one or two sentences: which pain, which trigger, why now>

## Open questions
<what we could not confirm, to check on a call>
```

## Rules

- Cite a source link for every fact about the company.
- Use their words for their product and problems, not ours.
- Keep it to one screen. Cut anything that will not change the message.
