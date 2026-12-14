---
name: refine-copy
description: Use to audit and fix any outreach copy, such as cold emails, follow-ups, LinkedIn notes and DMs, whole sequences. Runs a pass/fail checklist (length, opener, ask, subject, jargon, flattery, fake personalization, assumptions, AI tells, staging, dashes), quotes what fails, and rewrites only the failing parts. The writing skills, reply-handler and push-to-lemlist run it as their last step, and it runs again after every edit. Say "refine this", "audit this email", or "unslop this".
---

# Refine copy

Audit first, then rewrite. Do not ask for context before the audit; infer it from the copy.

## Steps

0. **Read `docs/daniel-voice.md`.** The copy goes out as Daniel unless the user says otherwise. The checks for length, opener, ask and subject follow the pattern in `write-email-sequence` and `write-linkedin-sequence`, set by the user in December 2026.
1. **Identify each message type:** email 1, follow-up (email 2), email 3, breakup, connection note, LinkedIn message 1, LinkedIn message 2, reply.
1a. **Fill the variables.** When the copy uses custom variables and lead values exist, audit the message with the values filled in, for each lead or, with many leads, the longest and the shortest. A value is copy too: checks 1, 6 and 8 to 12c apply to it. Fix a failing value in the lead table, or hold the lead back.
2. **Run the checklist** on each message. Mark pass or fail; for each fail, quote the exact words.

   | # | Check | Rule |
   |---|---|---|
   | 1 | Length | Email 1 and the follow-up are 50 to 100 words each; email 3 max 110; breakup under 50. Connection note max 200 characters with the longest real values filled in. LinkedIn message 1 is 40 to 70 words, message 2 is 30 to 60, a reply 40 to 80. Body only. For a C-level reader the breakup is 50 to 70 words, per `docs/c-suite.md`. |
   | 2 | Opener | Email 1 and LinkedIn message 1: the first line is a question about a concrete moment where their problem shows up, tied to a researched fact about their company. It could not go unchanged to another company in the segment. The follow-up opens on a new question about a different side of the problem, and one sentence of setup before it is fine. The connection note states a fact about their company and asks nothing. LinkedIn message 2 opens on the resource or a finding from it. No "I'm writing because", "I read", "I saw", "I noticed", "Hope you're well", "My name is", "Thanks for connecting". |
   | 3 | Ask | One ask per message. In email 1, the follow-up and LinkedIn message 1 the ask is an offer of two ways to get value that ends on a short question ("Want me to?", "Which is easier?", "What works?"), and it counts as one ask. One of the two options may be 15 minutes. LinkedIn message 2 has one soft offer. Email 3 may ask for 15 minutes directly. Never the word "free", no "now", and "show you in 15 minutes" in place of "a demo". The ask can be answered in one line. |
   | 4 | Subject (email) | Names the company and the topic, in plain lowercase apart from names ("{{companyName}} post-quantum progress"). No "quick question", "following up", product name, or exclamation. The follow-up goes in the same thread and has no subject. |
   | 5 | Flattery | No praise without a named, checkable fact ("love what you're building" fails, "saw you hired 3 SREs" passes). |
   | 6 | Fake personalization | No guessed facts dressed as research ("as a VP you must..."). Nothing tells the reader their own title, team or customers ("You run security at ..." fails). No variable for their title or team. No fallback that makes a line generic: a lead with an empty variable is held back. Company names are the short ones people say. |
   | 6a | Assumptions | No claim about how they work today: never that their process is slow, manual or missing. A question passes, and so does our own experience ("We've found ..."). |
   | 7 | Proof | Every number, customer name and outcome comes from the lemlist business context or the user. Anything else is removed. One proof line per message at most, and a customer descriptor is never extended beyond what the context says ("uses us" does not become "uses us for this"). |
   | 8 | Jargon | None of: leverage, synergy, cutting-edge, seamless(ly), robust, game-changer, revolutionary, holistic, best-in-class, world-class, empower, unlock, streamline, next-level, transform(ative), supercharge. |
   | 9 | AI tells | None of: delve, crucial, pivotal, landscape, tapestry, testament, underscore, foster, showcase, contrast frames ("it's not X, it's Y", "this isn't just A, it's B", "not just X but Y", "not only X but also Y"), a question the next sentence answers ("The result?"), forced lists of three, "In today's fast-paced world", "I hope this helps", "-ing" filler phrases ("ensuring...", "highlighting..."). |
   | 9a | Staging | The point comes first, without a run-up or a show around it. Fails: an announcement of the next sentence ("Here's the thing", "Let's dive in", "Honestly?", "The part nobody tells you"); a saying that sounds deep ("at its core", "what really matters", "the deeper issue"); an objection nobody raised ("I'm not saying", "don't get me wrong", "some might say"); a closing line that repeats the message ("That's the real win", "Let that sink in", "This matters because"); "serves as", "stands as", "boasts", "features" where "is" or "has" says it; stacked hedges ("could potentially", "might arguably"); a small fact blown up into a milestone or a trend. |
   | 10 | Punctuation | No em dashes, en dashes or double dashes ("--"). No colons used as connectors mid-sentence. No emojis. At most one exclamation mark per message, only on a thanks or greeting line. Straight quotes. |
   | 11 | Weak phrases | None of: just checking in, following up, circling back, bumping this, touching base, I believe, I think, I wanted to reach out. |
   | 12 | Read aloud | Sounds natural spoken, like one person talking to another. Sentence lengths vary. No run of three or more short sentences in a row; join thoughts with a comma or "and", "but", "so" where a person would. Consecutive sentences do not start with the same word ("We ... We ... We"). |
   | 12a | Simple words | The word a person would say: "use" not "utilize", "help" not "facilitate", "about" not "regarding". No elegant word where a plain one is more natural. |
   | 12b | Abbreviations | Every abbreviation is one the whole audience uses daily, or it is spelled out. No "w/", "e.g.", "i.e.", no internal names of motions or angles. |
   | 12c | Capitals | Only sentence starts, real names and real abbreviations. No title case, no capitalized concepts, no all-capitals emphasis. Project and bug names as their community writes them (Java4shell or openjdk, never "Java4Shell"). |
   | 13 | Sequence (if several) | Each message takes a different side of the problem. No message repeats or recaps an earlier one, and LinkedIn message 1 does not repeat the fact the connection note used. |
   | 14 | Daniel test | First person, founder to peer. Greeting and sign-off match the voice file. No sales-rep phrases ("I'd love to", "reaching out", "touch base", "quick call"). No tagline or feature list. Does not criticize the reader's own product. Would Daniel say it aloud to an engineer he respects? |

   Checks 8, 9, 11 and 12 to 12c do not apply inside an approved customer quote from the business context. Quotes stay word for word. The greeting and sign-off do not count toward length.

3. **Rewrite.** Fix only what failed. Keep the angle, pain and CTA unless they were the problem. A fix must not make the message longer; cut elsewhere if needed. If the copy has no usable angle, say so and ask for one instead of polishing it. If nothing failed, return the copy unchanged.
4. **Compare with the original before showing it.** Names, numbers, customer descriptors, quotes, links, variables and the offer are all still there and unchanged, and no claim got stronger or weaker than the original. Never add a fact to make a line concrete: if a line needs a detail the research does not have, flag it. Then run the checklist once more on the rewrite itself, because a fix can bring in a new tell, such as a string of short sentences.

## Output

```
### Audit: <message type>
Score: <passed>/<total>
Fails:
- #<n> <check>: "<quoted words>" -> <fix>

### Refined
<full corrected message>
```

When another skill calls this as its last step, show only the refined messages and a one-line note of what changed.

End with one line on Daniel's approval: approved, or pending until he approves the exact text.

Checks 9a and 12 adapt patterns from the humanizer skill by Siqi Chen (github.com/blader/humanizer, MIT license), cut down to what applies to short outreach copy.
