---
name: write-messaging-guide
description: "Create a new messaging guide for a Signifi product line, or condense an existing one into the short, dense one-guide format, with the Messaging agent team. Use when someone starts a new product line, asks to write or rewrite positioning or messaging, or says a guide is too long."
---

# /signifi-marketing:write-messaging-guide

Arguments: $ARGUMENTS (product line, and "new" or "condense", plus any source material).

1. **Project folder.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. Make `<work>/<line>-messaging-v<n>/` with:
   - `brief.md`: product line, owner, audience segments, sources, deadline;
   - `status.md`, copied from `${CLAUDE_PLUGIN_ROOT}/templates/status.md`.
2. **Gather** from `${CLAUDE_PLUGIN_ROOT}/knowledge/`:
   - the current guide, `product-lines/<line>/messaging-guide.md`;
   - the shared and line sales process;
   - the other lines' guides;
   - `company/proof-bank.md`;
   - `sources/`.

   Add any files the user supplies, and copy them into the project folder. For a new line with thin material, ask the user 3–5 questions first: who buys, the moment the pain shows up, what changes after, the proof we have, and what they use today.
3. **Draft.** Create an agent team and spawn `strategist` (`signifi-marketing:messaging-strategist`). It drafts `messaging-guide.draft.md` (and an appendix) from `templates/messaging-guide.md`, following `knowledge/company/writing-principles.md`.
4. **Review.** Run `/signifi-marketing:review-messaging-guide` on the draft: the strategist's self-check plus `rep` and `buyer-<persona>`. Do one revision round; open questions then go to the user.
5. **Hand over.** Give the user the draft with:
   - the word count;
   - what changed or was cut;
   - the open `[add: …]` items;
   - the decisions needed.

   When they approve, run `/signifi-marketing:update-knowledge` to save it as `knowledge/product-lines/<line>/messaging-guide.md` in the plugin repo. For a new line, that also creates its folder from `_TEMPLATE/` and adds its `sources.csv` row.
