# Outbound

A small set of Claude skills to research prospects and write outbound emails and LinkedIn sequences. Business context (offer, ICP, proof points) is read from lemlist at run time, so it is not stored here.

## Skills

| Skill | Use it to |
|---|---|
| `research-company` | Turn a company name or domain into an account brief: triggers, likely pains, fit, who to target |
| `research-person` | Turn a LinkedIn profile or name into the best outreach angle plus two backups |
| `write-email-sequence` | Write a 4-email cold sequence tuned to IC, manager or VP buyers |
| `write-linkedin-sequence` | Write a connection note and the DMs that follow acceptance |
| `refine-copy` | Audit any email or DM against a checklist and rewrite what fails |
| `reply-handler` | Classify a prospect reply and draft the answer |
| `push-to-lemlist` | Create an approved sequence in lemlist as a draft campaign and add the leads |

Typical flow: research the company, research the person, write the sequence, refine, push to lemlist.

## Setup

1. Open this repo in Claude Code. The skills in `.claude/skills/` load automatically.
2. Connect the lemlist MCP connector and make sure the team's business context is filled in lemlist (Settings > Business context).
3. Ask in plain words, for example "research acme.com", "write a VP email sequence for Jane at Acme", or "push this sequence to lemlist".

Rules shared by every skill are in `CLAUDE.md`.

## Credits

Some skills adapt ideas from [GTM Club skills](https://github.com/vicfromthegtmclub/gtmskills) (by lemlist) and from Chainloop's internal brain skills. They are rewritten, not copied.
