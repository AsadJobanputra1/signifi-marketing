---
name: design-brief
description: "Write a short, high-quality design brief (under 750 words) for any Signifi marketing or sales piece: deck, brochure, one-pager, case study, web page, email. Sets one objective (inform or persuade), one target reader and their tension, what they should think, feel and do, the single message and its proof, the personas to review it, and whether it's public or internal. Use before any new piece, or when someone asks for a brief."
---

# /signifi-marketing:design-brief

Arguments: $ARGUMENTS (what's being made, for whom, and any context).

A good brief is short and single-minded: one reader, one message, one action. It gives a real insight about the reader (a tension or a moment), not a demographic. It states the response we want: what they should think, feel and do. Everything else is support.

1. **Work folder.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. If the file is missing, run `/signifi-marketing:setup` first. Pick a short slug (`one-pager-warehouse`). Create `<work>/<slug>/` and copy `${CLAUDE_PLUGIN_ROOT}/templates/status.md` there as `status.md`. If the folder already exists, ask before reusing it.

2. **Read** from `${CLAUDE_PLUGIN_ROOT}`:
   - `templates/design-brief.md`;
   - `knowledge/company/writing-principles.md`;
   - `knowledge/company/audiences.md` (segments and personas);
   - the product line's `knowledge/product-lines/<line>/messaging-guide.md` (story bank, proof bank, "Message by audience");
   - the reader's buying-committee row in `knowledge/sales-process/sales-process-icp.md`;
   - `knowledge/company/proof-bank.md`.

3. **Fill and ask.**
   - Fill in everything the request and the sources already answer.
   - Ask the user only for the gaps that change the work: at most four questions, each with 2–3 options, using AskUserQuestion. Typical gaps: the reader, inform vs persuade, the next action, the feeling, public vs internal.

4. **Write `<work>/<slug>/brief.md`** from the template. Rules:
   - **Under 750 words.** Count them: `wc -w <work>/<slug>/brief.md`. Cut adjectives and background first.
   - **Objective:** one sentence. Pick **Inform** or **Persuade**, not both.
   - **Reader:** one named role in one situation, with their tension in their own words. Use the guide's "before" lines; never invent a quote.
   - **Feel:** one emotion, and the concrete image that carries it.
   - **Do:** one action, specific and easy to say yes to.
   - **Single message:** one sentence. Reasons to believe come only from the proof bank, with their caveats.
   - **Personas to review:** 1–3 file names from `knowledge/personas/`.
   - **Public, sales-only or internal.** This decides customer naming and whether Arc can be named.

5. **Self-check before handing over:**
   - Could a designer who reads only this brief make the right piece?
   - Is there exactly one reader, one message and one action?
   - Does every number have a proof-bank row?

   Fix any "no".

6. **Hand over.**
   - Set `status.md` to Stage `brief`.
   - Show the user the brief, its word count and the open items.
   - The brief is the input for `/signifi-marketing:new-deck`, `/signifi-marketing:new-document` and every reviewer.
