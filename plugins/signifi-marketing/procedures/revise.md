# Procedure: revise

The lead follows this when the user asks to change an existing piece, or when a piece that is approved or published needs a new version. Reviewers, rounds and approvals follow WORKFLOW.md, section Rules.

1. **Open the piece.** Read `<work>/<slug>/brief.md`, `status.md`, `outline.md`, `copy.md` and the latest `reviews/summary-r<N>.md`.
   - If the stage is `approved` or `published`, this is version N+1 in the same folder: note the new version in `status.md` and keep the delivered files until the new ones replace them.

2. **Log the change request** in `status.md`, under "Change requests": the date, what the user asked, and the affected section or slide ids. Set Stage to `revising`.

3. **Pick the re-entry stage** from what changed, and write it in the change request:

   | What changed | Re-enter at |
   |---|---|
   | The reader or the message | `brief`: update `brief.md` with `procedures/brief.md`, then outline and copy as needed |
   | Wording or proof | `copy-draft`, for the affected ids only |
   | Layout only | `designed` |
   | A new number | Stop. Run `/signifi-marketing:update-knowledge` first (Harry approves new numbers), then re-enter at `copy-draft` |

4. **Do the work.** Spawn only the teammates the re-entry stage needs: `content` (`signifi-marketing:content-writer`) for copy, `design` (`signifi-marketing:designer`) for layout. Give each the absolute folder path and the affected ids, and tell them to leave everything else untouched.

5. **Claims check.** Run `check_claims.py <work>/<slug>/copy.md`.

6. **Review only what changed.** Follow `procedures/review.md` for the affected ids, with only the reviewers who hadn't already approved those sections. A layout-only change needs no review unless the user asks. Round limits from Rules apply.

7. **Close.** When the user approves, set the stage to `approved`, record the change as done in `status.md`, and update the registry row with `procedures/register.md`.
