---
name: review-sales-process
description: "Review the sales process and ICP for a Signifi product line (or the shared default): stage exit criteria, buying committee, qualification, offer ladder, numbers to confirm, and which content supports each stage. Use when a sales process is drafted or changed, or to find content gaps."
---

# /signifi-marketing:review-sales-process

Arguments: $ARGUMENTS (product line, or "shared").

1. **Locate the doc.**
   - Use `${CLAUDE_PLUGIN_ROOT}/knowledge/product-lines/<line>/sales-process.md` if it exists.
   - Otherwise use the shared `${CLAUDE_PLUGIN_ROOT}/knowledge/sales-process/sales-process-icp.md`, or a draft the user points to.
   - Make `<work>/sales-process-<line>-review/` for the output.
2. **Team.** Create an agent team:
   - `strategist` (`signifi-marketing:messaging-strategist`): structure, gaps, and consistency with the line's messaging guide and the proof bank.
   - `rep` (`signifi-marketing:sales-rep-reviewer`): is each stage workable, are the exit criteria checkable, is the offer ladder sellable?

   Both score `templates/review-rubric-sales-process.md`.
3. **Content gaps.** Map every stage and committee role to existing work in `<work>/registry/deliverables.csv`. List the stages or roles with no supporting content, and suggest the deliverable to make for each.
4. **Summary.** Write `reviews/sales-process-<line>-summary.md` and report: verdict, top five fixes, content gaps. Don't edit the source doc; approved changes go in with `/signifi-marketing:update-knowledge`.
