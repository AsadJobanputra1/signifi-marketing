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
     you ─────────► │ lead (main session)  │  brief · outline · status · gates · publish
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
| `project-lead` | The lead's charter: one piece end to end; brief, outline, status, gates. The main session follows it when running a command |
| `content-writer` | Copy from the brief, the messaging guide and the proof bank only |
| `designer` | On-brand layout: Claude Slides / PPTX decks, HTML + PDF documents; checks overflow |
| `messaging-strategist` | Writes, condenses and reviews messaging guides and sales processes |
| `buyer-reviewer` | Reads the piece in character as one persona; candid, scored review |
| `sales-rep-reviewer` | Reviews as the rep who must present it: stage fit, objections, next step |
| `program-manager` | Status of everything in the work folder; claims audit before anything ships |

## Commands

| Command | What it does |
|---|---|
| `/signifi-marketing:home` | Start here. Routes any request to the right command |
| `/signifi-marketing:status` | The board: stages, blockers, claim problems, decisions for you. Also run by `home` |
| `/signifi-marketing:write-collateral <what, for whom \| path or piece>` | Any deck or collateral. New, revise, adapt ("like X but for Y"), resume, review, or just a brief. The mode comes from what already exists |
| `/signifi-marketing:messaging-guide <line> new\|condense\|review\|sales-process` | Write, condense or review a messaging guide, or review a sales process and its content gaps |
| `/signifi-marketing:update-knowledge <what changed>` | Settle a fact, approve a name, add a source or product line, change the brand |
| `/signifi-marketing:setup` | Choose the work folder, turn on agent teams, check Python and Chrome |

The `write-copy` and `design-slide` skills are used by the agents and don't appear in the `/` menu. The steps shared by the commands (brief, review, revise, register) are in `procedures/`.

### Old command → new

| Old command | Now |
|---|---|
| `/signifi-marketing:new-deck` | `/signifi-marketing:write-collateral` |
| `/signifi-marketing:new-document` | `/signifi-marketing:write-collateral` |
| `/signifi-marketing:review-document` | `/signifi-marketing:write-collateral review <piece>` |
| `/signifi-marketing:design-brief` | `/signifi-marketing:write-collateral just a brief for <what>` |
| `/signifi-marketing:register-deliverable` | `/signifi-marketing:home register <piece>` |
| `/signifi-marketing:write-messaging-guide` | `/signifi-marketing:messaging-guide <line> new\|condense` |
| `/signifi-marketing:review-messaging-guide` | `/signifi-marketing:messaging-guide <line> review` |
| `/signifi-marketing:review-sales-process` | `/signifi-marketing:messaging-guide <line> sales-process` |

The operating procedure (stages, file owners, gates, hand-offs) and the review and approval rules are in [WORKFLOW.md](WORKFLOW.md).

## What's inside

| Path | What |
|---|---|
| `agents/`, `skills/` | The team and the commands |
| `procedures/` | Brief, review, revise and register steps that the lead reads during a command |
| `knowledge/` | Proof bank, messaging, audiences, customers and competition, product, personas, sales process, product-line guides, sources and PDFs (see [knowledge/README.md](knowledge/README.md)) |
| `brand/` | Signifi design system: guides, `tokens.css`, components, slide layouts, logos, photos, graphic elements, and `preview.html` to browse it. Always the current version |
| `assets/images/` | Product and lifestyle images (check `PROVENANCE.md`) |
| `templates/` | Brief, status, content spec, messaging-guide and sales-process formats, review rubrics |
| `bin/check_claims.py` | Banned words, risky claims, stale figures, unsourced numbers. It's on PATH while the plugin is enabled |

## Requirements

- **Agent teams** (experimental): `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the `env` block of `~/.claude/settings.json`. `/signifi-marketing:setup` offers to add it. Without it, the commands run the same agents as ordinary subagents.
- **Python 3**, for `check_claims.py`. Optional; without it the check is done by reading.
- **Google Chrome**, for PDF export. Optional.
- **The `hormozi-skills` and `marketing` plugins.** Optional. The content writer uses their skills when they're installed.

Optional: to stop being asked each time the team writes to the work folder, allow it in `~/.claude/settings.json`:

```json
{ "permissions": { "allow": ["Edit(<work folder>/**)", "Write(<work folder>/**)", "Bash(check_claims.py *)"] } }
```
