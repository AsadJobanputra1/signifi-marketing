---
name: new-document
description: "Make a new Signifi marketing document other than a deck: brochure, one-pager, case study, web page, email, battlecard or ROI piece. Runs the Content agent team through brief → copy → buyer review of the copy → revise → design (HTML + PDF) → final review. Use when someone asks for any Signifi collateral that isn't a slide deck."
---

# /signifi-marketing:new-document

Arguments: $ARGUMENTS (what it is, for whom, public or internal).

You are the project lead. Read `${CLAUDE_PLUGIN_ROOT}/agents/project-lead.md` and `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md`, and follow them.

1. **Setup.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`; if it's missing, run `/signifi-marketing:setup` first. Check that agent teams are on. Without teams, run the same agents as ordinary subagents: one after another, with the reviewers in parallel.
2. **Brief.** Follow `/signifi-marketing:design-brief`. The brief names the format, the personas to review it, and whether it's public, sales-only or internal.
3. **Copy.** Spawn `content` (`signifi-marketing:content-writer`) on `<work>/<slug>/`. It writes `copy.md`.
4. **Gate A.** Run `check_claims.py <work>/<slug>/copy.md`. Send failures back to `content`.
5. **Buyer review of the copy.** Spawn one `buyer-<persona>` (`signifi-marketing:buyer-reviewer`) per persona in the brief, in parallel. For sales material, also spawn `rep` (`signifi-marketing:sales-rep-reviewer`).
6. **Revise.** `content` revises and answers every review in `status.md`.
7. **Design.** Spawn `design` (`signifi-marketing:designer`). It writes `index.html` and the PDF and checks for overflow.
8. **Final review.** Run one or two key personas on the designed page. Then run `/signifi-marketing:status` (program-manager) before anything is sent.
9. **Approve.** The user approves, and Harry approves any new number. Then record the piece with `/signifi-marketing:register-deliverable`.

Report to the user after each stage in one or two lines, and ask before moving on when a review says "I'd pass" or "Rework".
