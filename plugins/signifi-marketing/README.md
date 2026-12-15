# signifi-marketing

A Claude Code plugin that gives the Signifi marketing team a working agent team. The agents write, design and review sales decks, brochures, one-pagers, case studies, web pages, emails and messaging guides. Signifi's positioning, proof bank, buyer personas, sales process and brand design system are built in.

The plugin holds the rules and the knowledge. **Everything you make goes to your work folder**, which you choose in `/signifi-marketing:setup` (default: your Downloads folder).

Install it from the `signifi-marketing` marketplace (see the repo README):

```
Teammates you add to the repo can install the plugin with /plugin marketplace add AsadJobanputra1/signifi-marketing.
```

## The team

```
                    ┌──────────────────────┐
     you ─────────► │ project-lead (lead)  │  brief · outline · status · gates · publish
                    └──────────┬───────────┘
              tasks + messages │
     ┌───────────────── Content team ─────────────────┐     ┌── Messaging team ──┐
     content-writer ───────► designer                  │     messaging-strategist
     copy.md      section by   deck/ or index.html+PDF │     guide / sales-process drafts
                  section hand-off                     │
     └─────────────────────────────────────────────────┘     └────────────────────┘
                    Review (joins either team, after the build)
           buyer-reviewer × personas  ◄──►  sales-rep-reviewer
                    program-manager: portfolio STATUS.md and claims audit
```

| Agent | Job |
|---|---|
| `project-lead` | Leads one piece end to end; owns brief, outline, status, gates |
| `content-writer` | Copy from the brief, the messaging guide and the proof bank only |
| `designer` | On-brand layout: Claude Slides / PPTX decks, HTML + PDF documents; checks overflow |
| `messaging-strategist` | Writes, condenses and reviews messaging guides and sales processes |
| `buyer-reviewer` | Reads the piece in character as one persona; candid, scored review |
| `sales-rep-reviewer` | Reviews as the rep who must present it: stage fit, objections, next step |
| `program-manager` | Status of everything in the work folder; claims audit before anything ships |

## Commands

| Command | What it does |
|---|---|
| `/signifi-marketing:setup` | Choose the work folder, turn on agent teams, check Python and Chrome |
| `/signifi-marketing:design-brief <what, for whom>` | ≤750-word brief: one reader, one message, one action |
| `/signifi-marketing:new-deck <segment, audience, stage, length>` | Full deck build with the Content team |
| `/signifi-marketing:new-document <what, for whom>` | Brochure, one-pager, case study, web page, email |
| `/signifi-marketing:review-document <folder or file>` | Buyer + sales-rep review and claims check of an existing piece |
| `/signifi-marketing:write-messaging-guide <line> new\|condense` | New or condensed messaging guide with the Messaging team |
| `/signifi-marketing:review-messaging-guide <line>` | Strategist + rep + buyer review of a guide |
| `/signifi-marketing:review-sales-process <line>` | Stage, committee and content-gap review |
| `/signifi-marketing:update-knowledge <what changed>` | Settle a fact, approve a name, add a source or product line, change the brand |
| `/signifi-marketing:register-deliverable <title, location>` | Record a finished piece in the work folder's register |
| `/signifi-marketing:status` | Refresh the board: stages, blockers, claim problems, decisions for you |

The operating procedure (stages, file owners, gates, hand-offs) is in [WORKFLOW.md](WORKFLOW.md).

## What's inside

| Path | What |
|---|---|
| `agents/`, `skills/` | The team and the commands |
| `knowledge/` | Proof bank, messaging, audiences, customers and competition, product, personas, sales process, product-line guides, sources and PDFs (see [knowledge/README.md](knowledge/README.md)) |
| `brand/` | Signifi design system: guides, `tokens.css` / `tokens.json`, components, logos, photos, graphic elements. Always the current version |
| `assets/images/` | Product and lifestyle images (check `PROVENANCE.md`) |
| `templates/` | Brief, status, content spec, messaging-guide and sales-process formats, review rubrics |
| `bin/check_claims.py` | Banned words, risky claims, stale figures, unsourced numbers. It's on PATH while the plugin is enabled |

## Requirements

- **Agent teams** (experimental): `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the `env` block of `~/.claude/settings.json`. `/signifi-marketing:setup` offers to add it. Without it, the skills run the same agents as ordinary subagents.
- **Python 3**, for `check_claims.py`. Optional; without it the check is done by reading.
- **Google Chrome**, for PDF export. Optional.
- **The `hormozi-skills` and `marketing` plugins.** Optional. The content writer uses their skills when they're installed.

Optional: to stop being asked each time the team writes to the work folder, allow it in `~/.claude/settings.json`:

```json
{ "permissions": { "allow": ["Edit(<work folder>/**)", "Write(<work folder>/**)", "Bash(check_claims.py *)"] } }
```
