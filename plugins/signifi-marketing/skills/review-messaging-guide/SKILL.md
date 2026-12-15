---
name: review-messaging-guide
description: "Review a Signifi product line's messaging guide for density, ladder completeness, proof, consistency with the proof bank, the sales process and other product lines, and whether reps can sell with it and buyers believe it. Use when a guide is drafted or changed, or before a big piece of content is built on it."
---

# /signifi-marketing:review-messaging-guide

Arguments: $ARGUMENTS (product line, or a path to a draft).

1. **Locate the guide.** Look for a draft in a work-folder project, or the plugin's `${CLAUDE_PLUGIN_ROOT}/knowledge/product-lines/<line>/messaging-guide.md`. Note its word count.
2. **Review folder.** If you're reviewing the plugin's copy, make `<work>/<line>-messaging-review/`, so the reviews live outside the plugin.
3. **Team.** Create an agent team of three reviewers. Each scores `templates/review-rubric-messaging.md` from its own lens:
   - `strategist` (`signifi-marketing:messaging-strategist`): craft, density, the ladder, and contradictions with other lines and with the proof bank.
   - `rep` (`signifi-marketing:sales-rep-reviewer`): can a rep run a first meeting and a leadership pitch from this page alone?
   - `buyer-<persona>` (`signifi-marketing:buyer-reviewer`, with the line's primary buyer): do I recognise my problem, and do I believe the claims?

   Have them challenge each other's top issues once.
4. **Claims check.** Run `check_claims.py <guide>`.
5. **Summary.** Merge everything into `reviews/messaging-<line>-summary.md`:
   - the verdicts;
   - a contradictions table;
   - a cut list;
   - the top five fixes, each with its section and suggested wording.

   Report it in a few lines. Don't edit the guide itself: changes go through `/signifi-marketing:write-messaging-guide`, then `/signifi-marketing:update-knowledge`.
