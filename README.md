# Signifi marketing plugins

A Claude Code plugin marketplace for the Signifi marketing department. It holds one plugin today: **`signifi-marketing`**, an agent team for decks, brochures, one-pagers, case studies and messaging, with Signifi's positioning, proof and brand built in. See [plugins/signifi-marketing/README.md](plugins/signifi-marketing/README.md).

## Install

In Claude Code:

```
/plugin marketplace add <path or git URL of this repo>
/plugin install signifi-marketing@signifi-marketing
```

Then restart Claude Code and run:

```
/signifi-marketing:setup
```

Setup asks where your work should be saved (default: Downloads) and turns on agent teams.

Examples of the marketplace source:

- a local clone: `/plugin marketplace add ~/Code/signifi-marketing`;
- a git host: `/plugin marketplace add https://<host>/<team>/signifi-marketing.git`.

## Update

```
/plugin marketplace update signifi-marketing
```

Then restart Claude Code.

## Changing the plugin

The plugin's `knowledge/` (proof bank, messaging guides, personas, sales process) and `brand/` (design system) are the only source of truth. Nothing is synced from claude.ai or anywhere else.

To change a fact, approve a customer name, add a product line or update the brand:

1. Clone this repo.
2. Run `/signifi-marketing:setup` and give it the clone's path as the plugin repo.
3. Run `/signifi-marketing:update-knowledge <what changed>`. It edits the files, bumps the version in `plugins/signifi-marketing/.claude-plugin/plugin.json` and offers a commit.
4. Push or open a pull request. Teammates get the change with `/plugin marketplace update`.

To change how the team works (agents, skills, house rules), edit `plugins/signifi-marketing/agents/`, `skills/` or `WORKFLOW.md` in the same way, and bump the version.

Check the plugin before pushing:

```
claude plugin validate .
```

## Layout

```
.claude-plugin/marketplace.json   the marketplace
plugins/signifi-marketing/        the plugin (agents, skills, hooks, knowledge, brand, templates, bin)
```

Deliverables are never stored here. They live in each user's work folder.
