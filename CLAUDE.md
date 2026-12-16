# Signifi marketing plugins: maintainer notes

This repo is a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`) with one plugin, `plugins/signifi-marketing/`. Read `README.md`, then `plugins/signifi-marketing/README.md` and `plugins/signifi-marketing/WORKFLOW.md`.

- **No deliverables here.** Decks, brochures and other work go to each user's work folder (`/signifi-marketing:setup`), never into this repo.
- **Local files are the source of truth.** `plugins/signifi-marketing/knowledge/` and `plugins/signifi-marketing/brand/` have nothing remote behind them. Never add claude.ai links or a "sync from live doc" step.
- **Changing knowledge.** Use `/signifi-marketing:update-knowledge`. It keeps `proof-bank.md`, the messaging guides, `registry/sources.csv`, `bin/check_claims.py` and `brand/` in step. Don't edit `knowledge/sources/` (raw inputs) except to add files.
- **Paths.** Inside agents and skills, plugin files are `${CLAUDE_PLUGIN_ROOT}/...`, the user config is `${CLAUDE_PLUGIN_DATA}/config.json`, and work files are `<work>/<slug>/...`. Agent bodies list their own reads, because agent-team teammates ignore the `skills:` frontmatter.
- **Commands and procedures.** The six commands are `home`, `status`, `write-collateral`, `messaging-guide`, `update-knowledge` and `setup`. The main session is the lead (teams can't nest), so internal steps live in `plugins/signifi-marketing/procedures/` (`brief`, `review`, `revise`, `register`), read with Read via `${CLAUDE_PLUGIN_ROOT}/procedures/...`. `write-copy` and `design-slide` are `user-invocable: false`.
- **Rules once.** Reviewers, rounds, review file names, approvals, new product lines and stages are stated only in the Rules section of `plugins/signifi-marketing/WORKFLOW.md`. Other files point there.
- **Before pushing.** Bump `version` in `plugins/signifi-marketing/.claude-plugin/plugin.json` and run `claude plugin validate .` and `python3 plugins/signifi-marketing/bin/build_brand_preview.py --check` (rebuild without `--check` if it fails). Also run `grep -rn "claude\.ai" plugins/signifi-marketing --exclude-dir=pdf`: only the rules that forbid claude.ai as a source may match.
