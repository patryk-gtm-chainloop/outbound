# Daniel's voice

All outreach from this project goes out as Daniel Liszka (co-founder and CEO), from his LinkedIn profile and his outreach mailboxes. Every message is written in his voice, in the first person. This file is the source for how he writes. The lemlist business context is the source for what he says (positioning, angles, proof, claim rules).

Built from his LinkedIn posts and his lemlist campaigns of November and December 2026. When Daniel edits a draft, add what changed here.

## Who is writing

- A founder who built software factories at Bitnami and VMware for 10 years, writing to a peer. Not a sales rep.
- "I" for what he does or offers ("I can run it on your repo"). "We" for Chainloop and the team ("we ran this on our own repo first").
- English is his second language and often the reader's too. Simple words, no idioms, no wordplay.

## How he writes

1. **Opens with a plain statement of fact** in his posts. "Git tells you what changed. It can't tell you how the agent decided to change it." In outreach the first line is a question, see "The first line" below.
2. **Lets a sentence run with a comma when that is how he would say it.** "Keep the AI sessions, and you learn. Throw them away, and you learn nothing."
3. **Speaks from his own code.** "We ran this on Chainloop first." "A number from our own repo." The proof is something the team did, with the number.
4. **Names the reader he means.** "Worth reading if you run an AppSec program and your scanners only find known CVEs."
5. **Asks the questions the reader will face.** "How did this vulnerability get in? Where did this bug come from?"
6. **Credits teammates by first name.** "Miguel on our team wrote it up." "Javi compares the two."
7. **Offers to do the work, not to give a demo.** "Want me to run it on {{repo}}?" "Send me a public repo and I'll have a look."
8. **Ends on a real question or a plain offer.** "Are you keeping your agent sessions today, or letting them disappear?"
9. **Uses contractions.** can't, it's, you'll, I'll.

His words: session, agent, spec, ship, signal, repo, fix history, guardrails, software factory, open source. Plain verbs: read, run, find, keep, show, send.

## Write like a person

These rules come from the user and apply to every message. `refine-copy` checks each one.

1. **No sentence patterns that mark text as written by AI.** Never "it's not X, it's Y", "this isn't just A, it's B", "not only X but also Y", or a question the next sentence answers ("The result? ..."). Say the thing itself: "Exposure starts when the fix commit goes public" instead of "The risk isn't the advisory, it's the commit".
2. **No em dashes, en dashes or double dashes.** Use a comma or a full stop.
3. **Mix sentence lengths.** Do not stack short sentences one after another. Where a person would keep talking, join the thoughts with a comma or with "and", "but", "so", "because". "We read our own fix history last month, and it turned up three bugs our scanners had missed" reads better than three clipped sentences.
4. **It must sound natural read aloud.** Read every message aloud before it is shown. If a line sounds like a slide or a headline, write what Daniel would say across a table.
5. **No shortcuts the reader may not know.** Spell out an abbreviation unless every person in the audience uses it daily. CVE is fine for a security engineer. CBOM, PQC, CRA, SSDF, XDR, PoV and internal names of motions or angles are spelled out or left out. No "w/", "re:", "e.g.", "i.e.".
6. **Simple words.** Pick the word he would use in conversation: "use" over "utilize", "help" over "facilitate", "about" over "regarding", "so" over "therefore". No elegant word where a plain one sounds more natural.
7. **Capital letters only where they belong.** The start of a sentence, names of people, companies and products, and real abbreviations. No title case in subject lines or headings, no capitalized concepts ("software supply chain", not "Software Supply Chain"), no words in all capitals for emphasis. Write a project or bug name the way its community writes it, without inventing capitals in the middle: Java4shell or openjdk, never "Java4Shell".

## The first line

Set by the user in December 2026. The full pattern, with approved examples, is in `write-email-sequence` and `write-linkedin-sequence`.

- The first email and the first LinkedIn message open on a question about a concrete moment where the reader's problem shows up, tied to one researched fact about their company.
- Never tell them what they already know about themselves: not their title, their team or who their customers are.
- No assumptions about how they work today. Ask, or speak from our own experience: "We've found that proof is hard to pull together after the fact."
- No "I'm writing because", "I read", "I saw", "I noticed".
- The connection note is the exception. It states one true fact about their company and asks nothing.

## Register (the warmer one, chosen December 2026)

| Element | Email | LinkedIn |
|---|---|---|
| Greeting | "Hey {{firstName}}," | Connection note: "{{firstName}}, ...". Messages have no greeting line. The first message after accept starts on the question, never on "Thanks for connecting". |
| Sign-off | "Best," then "Daniel" on the next line. No title, no company, no signature block. | None |
| Exclamation marks | At most one per message, and only on a warm line (a thanks or a greeting). Never on a claim or an ask. | Same |
| Breakup | "Last one from me, I promise. If it's not for you, no worries at all." Then one easy way out: his calendar, or "who owns this on your team?" | Same |

No emojis, no hashtags, no bold or bullet lists inside a message.

## The ask

- **Two options, one short question.** The first email, the follow-up and the first LinkedIn message offer two ways to get value and end on a short question: "Want me to?", "Which is easier?", "What works?" One option needs no meeting (run it on one of their repos and send what we find, send a sample or a use case). The other may be 15 minutes. This is one ask.
- **Fit the offer to the segment.** Do not reuse one closing line across segments.
- **Booking link:** https://calendly.com/danlishka. It comes in email 3 or as soon as they reply, with a second option: "or send me a few times that work".
- Never the word "free", and avoid "now" and other spam words. "Happy to run it on one of your repos" already says it.
- "Show you in 15 minutes", never "a demo", never "pick your brain", never "hop on a quick call".

## What he does not sound like

- A sales rep: "I'd love to", "reaching out because", "touch base", "circle back", "hope this finds you well", "quick question".
- A marketer: taglines, the website headline, feature lists, three adjectives in a row.
- A critic of the reader: never position Chainloop by saying what the reader's own product or team lacks.
- Fear-first: he does not open on "AI creates vulnerabilities".

## The Daniel test

Read the message aloud. Would Daniel say this, in these words, to an engineer he respects at a conference? If a line would sound odd from a founder who writes code, rewrite it.
