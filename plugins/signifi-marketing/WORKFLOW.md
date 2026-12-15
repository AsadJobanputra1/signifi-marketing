# Marketing workflow

This is how every Signifi marketing piece is made: decks, brochures, one-pagers, case studies, web pages, emails and battlecards, plus the messaging guides and sales processes they're built on. The plugin holds the rules and knowledge. Every piece of work lives in the user's **work folder**, which is set by `/signifi-marketing:setup` and stored in `${CLAUDE_PLUGIN_DATA}/config.json`.

## Work folder

```
<work>/
  STATUS.md                  portfolio board (program-manager)
  registry/deliverables.csv  every finished piece: type, product line, where the final file lives
  <slug>/                    one folder per piece
    brief.md                 design brief, ≤750 words (templates/design-brief.md)
    status.md                stage, tasks, claims, verdicts (templates/status.md)
    outline.md               narrative + slide/panel list mapped to pillars and proof
    copy.md                  every section's copy, proof and visual note; speaker notes for decks
    deck/project/            decks: deck.json, deck.css, slides/<id>.html (Claude Slides format)
    index.html, <slug>.pdf   print and web pieces
    assets/                  local images for this piece
    reviews/                 <persona>.md, sales-rep-r1.md, strategist-r1.md, summary.md
```

## Teams and file owners

| Role | Agent | Subteam | Owns (only this role edits) |
|---|---|---|---|
| Project lead | `signifi-marketing:project-lead` (or the main session running a skill) | lead | `brief.md`, `status.md`, `outline.md`, `deck/project/deck.json`, the final publish |
| Content writer | `signifi-marketing:content-writer` | Content | `copy.md` |
| Designer | `signifi-marketing:designer` | Content | `deck/project/deck.css`, `deck/project/slides/*`, `index.html`, the PDF, `assets/` |
| Messaging strategist | `signifi-marketing:messaging-strategist` | Messaging | `messaging-guide.draft.md`, `sales-process.draft.md`, appendices |
| Buyer reviewer | `signifi-marketing:buyer-reviewer` (one per persona) | Review | `reviews/<persona>.md` |
| Sales-rep reviewer | `signifi-marketing:sales-rep-reviewer` | Review | `reviews/sales-rep-rN.md` |
| Program manager | `signifi-marketing:program-manager` | runs alone | `<work>/STATUS.md` |

The team runs as an **agent team**, so `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` must be set (`/signifi-marketing:setup` checks this). Teammate names are predictable: `content`, `design`, `strategist`, `rep`, `buyer-<persona>`. Teammates don't see the lead's conversation. Every spawn prompt gives the absolute path of `<work>/<slug>/` and a summary of the brief.

## Stages (document)

`brief` → `copy-draft` → `reviewed` → `copy-revised` → `designed` → `final-review` → `approved` → `published`

**0. Brief (lead).** Run `/signifi-marketing:design-brief`.
- Keep it under 750 words.
- Fill in: the objective, and whether the piece informs or persuades; one reader (role, segment, sales stage, their tension); think / feel / do; one message with up to three proofs; the personas to review; public, sales-only or internal; format; mandatories; approver.
- Nothing is drafted until the brief passes its self-check.

**1. Outline (lead, writer).** For decks and anything over two pages, the lead drafts `outline.md` from the reference deck's narrative (problem → solution → proof → decision → appendix), trimmed to the stage:

| Sales phase (stages) | Deck job | Typical length |
| --- | --- | --- |
| Get in (1–2) | Problem + one peer proof + ask for a meeting | 5–7 slides |
| Get belief (3–6) | Full story; IT/security slides for stage 6 | 10–14 + appendix |
| Get proof (7–8) | Proof station offer, scorecard, pilot terms | 8–10 |
| Get signed (9–10) | Pilot readout, business case, ROI with the account's numbers | 8–12 |
| Grow (11) | Rollout plan, expansion to keys, tools, parts | 6–10 |

The writer checks it against the messaging guide: the lead pillars for the audience and the scenario rules. The lead then freezes it.

**2. Draft (writer, designer in parallel).** The writer writes `copy.md` and messages `design` section by section. The designer sets up the layout from the design system and the reference patterns and builds each section as its copy lands.

**3. Gate A: claims check (lead).** Run `check_claims.py <work>/<slug>/copy.md`. Every number must be in `knowledge/company/proof-bank.md` with its caveat, or be an `[add: …]` placeholder. Fix before review.

**4. Review (parallel).**
- Spawn one `buyer-<persona>` per persona in the brief, plus `rep` for sales material.
- Each writes its review file.
- Each reviewer challenges the others once on the top three issues. The rep wants it to sell; the buyer wants it believable.
- Each sends the lead a verdict.

**5. Revise (writer, designer).** The lead turns reviews into owned tasks. The writer answers every finding in `status.md`. Two rounds at most; after that, open items go to the user as decisions.

**6. Gate B: final QA (lead).**
- Run the claims check again, and list the placeholders for the user.
- Brand:
  - logo per `brand/Presentations.md` or `Brochures.md`;
  - one red element per slide;
  - the type scale;
  - nothing past the bottom margin (y 920 on 1920×1080);
  - every slide has speaker notes.
- Run `/signifi-marketing:status` before anything is sent or published.

**7. Approve and register.** The user approves, and Harry approves any new number. Deliver the format the brief asked for. Then run `/signifi-marketing:register-deliverable` and ask the user where the final file lives.

## Messaging guides and sales processes

These are the foundation every deliverable is built on, so they get their own loop with the Messaging team:

| Job | Command | Team |
| --- | --- | --- |
| New product-line guide, or condense a long one | `/signifi-marketing:write-messaging-guide <line> new\|condense` | strategist drafts → rep + buyer review → user approves |
| Review a guide | `/signifi-marketing:review-messaging-guide <line>` | strategist + rep + buyer, `templates/review-rubric-messaging.md` |
| Review a sales process | `/signifi-marketing:review-sales-process <line>` | strategist + rep, `templates/review-rubric-sales-process.md`, plus a content-gap map |

Format rule: the main guide is short and dense (~900 words, `templates/messaging-guide.md`), and detail lives in an appendix. Approved drafts go into the plugin with `/signifi-marketing:update-knowledge`.

## Changing what the plugin knows

The plugin's `knowledge/` and `brand/` are the only source of truth; nothing is synced from anywhere else. When the user settles a fact, approves a guide, supplies a new source or changes the brand, run `/signifi-marketing:update-knowledge`. It edits the plugin repo, records the change, bumps the version, and lists the deliverables in the work folder that the change affects. The knowledge is updated first, then the documents.

## Hand-off messages (keep this shape)

```
[to: design] slide 04 copy ready in copy.md#04 · layout: stat-trio · proof: proof-bank "0.75%" row · notes done
[to: lead] task 7 done · built slides 01-06 · blocked: no photo for healthcare cart, used placeholder
[to: lead] review r1 · buyer-finance · verdict: I'd need X first · one change: ...
```
