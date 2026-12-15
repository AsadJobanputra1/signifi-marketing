# Procedure: review

The lead follows this to review an existing piece without rebuilding it: a deck or document (from `/signifi-marketing:write-collateral`, in review mode or at stage 4 of a build), a messaging guide or a sales process (from `/signifi-marketing:messaging-guide`). Reviewers, rounds and file names follow WORKFLOW.md, section Rules; read it first.

## 1. Find the piece and its review folder

| Artifact | Where it is | Where the reviews go |
|---|---|---|
| Document | A folder in the work folder (`work_folder` in `${CLAUDE_PLUGIN_DATA}/config.json`), or files the user names. A PDF, PPTX or HTML file from elsewhere is copied into a new `<work>/<slug>/` first. Read PDFs with the pdf skill and PPTX with the pptx skill. | `<work>/<slug>/reviews/` |
| Messaging guide | A draft in a work-folder project, or `${CLAUDE_PLUGIN_ROOT}/knowledge/product-lines/<line>/messaging-guide.md`. | The project's `reviews/`, or `<work>/<line>-messaging-review/reviews/` when reviewing the plugin's copy |
| Sales process | `${CLAUDE_PLUGIN_ROOT}/knowledge/product-lines/<line>/sales-process.md` if it exists, else `${CLAUDE_PLUGIN_ROOT}/knowledge/sales-process/sales-process-icp.md`, or a draft the user points to | `<work>/sales-process-<line>-review/reviews/` |

Reviews never go inside the plugin.

## 2. Brief

A document with no `brief.md` gets a short one: segment, audience role, sales stage, meeting goal, the reviewers (per Rules), public or internal. Ask the user about anything unclear. Show the reviewer list before spawning anyone.

## 3. Team

Create an agent team (or use parallel subagents if teams are off). Give each reviewer the absolute folder path, the round number N, and its persona or lens. In round 2, list the changed section ids and spawn only the reviewers who didn't approve in round 1.

| Artifact | Reviewers | Rubric |
|---|---|---|
| Document | one `buyer-<persona>` (`signifi-marketing:buyer-reviewer`), a second only for a named blocker; `rep` (`signifi-marketing:sales-rep-reviewer`) for sales material | `templates/review-rubric-customer.md`, `templates/review-rubric-sales.md` |
| Messaging guide | `strategist` (`signifi-marketing:messaging-strategist`): craft, the template's sections (optional ones scored only when present), scannability, no placeholders, the ladder, the value levers, and contradictions with other lines and with the proof bank. `rep`: can a rep qualify the account, run a first meeting and a leadership pitch from this page alone? `buyer-<persona>` with the line's primary buyer: do I recognise my problem, and do I believe the claims? | `templates/review-rubric-messaging.md` |
| Sales process | `strategist`: structure, gaps, and consistency with the line's messaging guide and the proof bank. `rep`: is each stage workable, are the exit criteria checkable, is the offer ladder sellable? | `templates/review-rubric-sales-process.md` |

Have reviewers challenge each other's top three issues once. Each writes `reviews/<who>-r<N>.md`.

## 4. Claims check

Run `check_claims.py` on the copy, slides, `index.html` or guide. Skip it for a sales process unless it states numbers.

## 5. Content gaps (sales process only)

Map every stage and committee role to existing work in `<work>/registry/deliverables.csv`. List the stages or roles with no supporting content, and suggest the deliverable to make for each.

## 6. Summary

Merge the round into `reviews/summary-r<N>.md`:

- every artifact: the verdicts, and the claims-check findings;
- document: the five most important fixes (section or slide id, owner, fix);
- messaging guide: a contradictions table, a cut list, and the top five fixes, each with its section and suggested wording;
- sales process: the top five fixes and the content gaps.

Report the summary to the user in a few lines.

Don't edit a guide or sales process from a review. Changes go through `/signifi-marketing:messaging-guide` (a new draft), then `/signifi-marketing:update-knowledge` once approved. Document fixes go through `procedures/revise.md`.
