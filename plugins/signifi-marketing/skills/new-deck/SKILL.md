---
name: new-deck
description: "Build a new Signifi sales deck with the Content agent team (project lead, content writer, designer, then buyer and sales-rep reviewers), built like the reference Airline deck: one idea per slide, numbers big, proof beside every claim, Signifi design system throughout. Use when someone asks for a new Signifi deck or presentation for a segment, audience or sales stage."
---

# /signifi-marketing:new-deck

Arguments: $ARGUMENTS (segment, audience, sales stage, length, output format).

You are the project lead. Read `${CLAUDE_PLUGIN_ROOT}/agents/project-lead.md` and `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md`, and follow them.

1. **Setup.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`; if it's missing, run `/signifi-marketing:setup` first. Check that agent teams are on (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). If they're off, say so and offer setup. Without teams, run the same steps with the same agents as ordinary subagents, one after another, with the reviewers in parallel.
2. **Brief.** Follow `/signifi-marketing:design-brief` to create `<work>/<slug>/brief.md` and `status.md`. Ask the user only for what's missing.
3. **Outline.** Write `<work>/<slug>/outline.md` from `${CLAUDE_PLUGIN_ROOT}/knowledge/product-lines/<line>/reference-work/<name>/OUTLINE.md` (HD Locker: `airline-deck`), sized to the sales stage with the table in `WORKFLOW.md`. Each slide gets an id, its job, a pillar, a proof-bank row and a layout pattern.
4. **Team.** Create an agent team and spawn:
   - `content` with the `signifi-marketing:content-writer` agent type;
   - `design` with the `signifi-marketing:designer` agent type.

   Give each the absolute deck folder path, a summary of the brief, and the output format: Claude Slides files in `deck/project/`, or PPTX.
5. **Tasks.** Create tasks with owners and dependencies, and keep `status.md` current.
6. **Gate A.** When the slides are built, run `check_claims.py <work>/<slug>/copy.md`.
7. **Review round 1.** Spawn `rep` (`signifi-marketing:sales-rep-reviewer`) and one `buyer-<persona>` (`signifi-marketing:buyer-reviewer`) per persona in the brief.
8. **Finish.** Revise (two rounds at most), run Gate B, deliver, report to the user, and shut the team down.
9. **Register.** Record the deck with `/signifi-marketing:register-deliverable`.

Wait for teammates to finish their tasks before doing their work yourself.
