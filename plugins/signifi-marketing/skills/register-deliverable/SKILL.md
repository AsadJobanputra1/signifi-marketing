---
name: register-deliverable
description: "Record a finished Signifi marketing deliverable (deck, brochure, one-pager, case study, web page, etc.) in the work folder's registry/deliverables.csv with where its final file lives, the product line and the design-system version it was built with. Use when work is approved or published, or when the user shares where a final file lives."
---

# /signifi-marketing:register-deliverable

Arguments: $ARGUMENTS (title, location, or project folder).

1. Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. Open `<work>/registry/deliverables.csv` and `<work>/registry/README.md`, which lists the allowed types and statuses. If either is missing, run `/signifi-marketing:setup`.
2. If the item is already listed (same title, location or local path), update that row. Otherwise add a row with the next `DLV-###` id.
3. Fill in the row:
   - title, type, product_line, segment, audience, status, version, owner, notes;
   - date: today;
   - `final_location`: where the final file lives;
   - `local_path`: the project folder;
   - `design_system_version`: the `version` of SRC-003 in `${CLAUDE_PLUGIN_ROOT}/knowledge/registry/sources.csv`.

   Take what you can from the project's `brief.md` and `status.md`. Ask the user only for the final location and anything else missing. Never guess a link: write `[add location]` instead.
4. Copy the final location into the project's `status.md` too. Confirm the row back to the user.
