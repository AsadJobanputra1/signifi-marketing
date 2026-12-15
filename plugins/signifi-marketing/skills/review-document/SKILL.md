---
name: review-document
description: "Review an existing Signifi deck or document from the sales-rep and target-buyer points of view, plus a claims check, without rebuilding it. Use when someone asks for feedback on a Signifi deck, brochure, one-pager or case study, or wants it pressure-tested before a meeting."
---

# /signifi-marketing:review-document

Arguments: $ARGUMENTS (a folder in the work folder, or files the user points to; plus audience and stage if known).

1. **Find the piece.**
   - Look for a folder in the work folder (`work_folder` in `${CLAUDE_PLUGIN_DATA}/config.json`), or files the user names.
   - A PDF, PPTX or HTML file from elsewhere: copy it into a new `<work>/<slug>/` first, so the reviews have somewhere to go. Read PDFs with the pdf skill and PPTX with the pptx skill.
2. **Brief.** If there's no `brief.md`, write a short one: segment, audience role, sales stage, meeting goal, the personas to review, public or internal. Ask the user about anything unclear.
3. **Team.** Create an agent team (or use parallel subagents if teams are off):
   - `rep`, using `signifi-marketing:sales-rep-reviewer`;
   - one `buyer-<persona>` per persona, using `signifi-marketing:buyer-reviewer`.

   Give each the absolute folder path and the persona. Have them challenge each other's top three issues once.
4. **Claims check.** Run `check_claims.py` on the copy, slides or `index.html`.
5. **Summary.** Merge everything into `<work>/<slug>/reviews/summary.md`:
   - the verdicts;
   - the five most important fixes (section or slide id, owner, fix);
   - the claims-check findings.

   Report the summary to the user in a few lines.
