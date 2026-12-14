# Outbound

A small set of Claude skills to research prospects and write outbound emails and LinkedIn sequences. Business context (offer, ICP, proof points) is read from lemlist at run time, so it is not stored here.

## Skills

| Skill | Use it to |
|---|---|
| `research-company` | Turn a company name or domain into an account brief: triggers, likely pains, fit, who to target |
| `research-person` | Turn a LinkedIn profile or name into the best outreach angle plus two backups |
| `write-email-sequence` | Write a first email that opens on a pain-led question and a follow-up that shares a resource, with later emails on request |
| `write-linkedin-sequence` | Write a connection note, a first message that opens on a pain-led question and a follow-up that shares a resource |
| `refine-copy` | Audit any email or DM against a checklist and rewrite what fails |
| `reply-handler` | Classify a prospect reply and draft the answer |
| `push-to-lemlist` | A draft lemlist campaign from approved copy. Launches only when told to. |

Typical flow: research the company, research the person, write the sequence, refine, push to lemlist.

## Setup

1. Open this repo in Claude Code. The skills in `.claude/skills/` load automatically.
2. Connect the lemlist MCP connector and make sure the team's business context is filled in lemlist (Settings > Business context).
3. Ask in plain words, for example "research acme.com", "write a VP email sequence for Jane at Acme", or "push this sequence to lemlist".

4. To use the skills on claude.ai, build the plugin and upload the zip it prints:

   ```bash
   python3 scripts/build_plugin.py
   ```

   The zip lands in `dist/`. Bump `version` in `.claude-plugin/plugin.json` before each rebuild. The source stays in `.claude/skills/` and `docs/`; never edit the zip.

Rules shared by every skill are in `CLAUDE.md`; the plugin build ships them in every skill as `references/outbound-rules.md`. Every message is written as Daniel Liszka; how he writes is in `docs/daniel-voice.md`. What changes when the reader is C-level is in `docs/c-suite.md`.

## Credits

Some skills adapt ideas from [GTM Club skills](https://github.com/vicfromthegtmclub/gtmskills) (by lemlist) and from Chainloop's internal brain skills. They are rewritten, not copied.

## Glossary

Moved here from the lemlist business context to stay under its 40,000 character limit.

- **Attestation:** a signed statement about what happened in a build. The unit of evidence.
- **SBOM:** the parts list of a piece of software.
- **CBOM:** Cryptography Bill of Materials. Every algorithm, key length and location in a build.
- **PQC:** post-quantum cryptography. Algorithms that resist quantum attacks (ML-KEM, ML-DSA, SLH-DSA), replacing RSA and elliptic-curve.
- **Policy as code:** rules written as code (Rego), versioned and enforced automatically.
- **AI coding agent / MCP server:** tools such as Copilot, Cursor or Claude Code that write code, and the connectors that give them access to systems.
- **Security context:** a map of a repository's past security fixes, used to find where the next bug is likely.
- **CRA:** EU Cyber Resilience Act. Security rules for products with digital elements sold in the EU.
- **DORA:** EU Digital Operational Resilience Act. ICT risk rules for financial entities.
