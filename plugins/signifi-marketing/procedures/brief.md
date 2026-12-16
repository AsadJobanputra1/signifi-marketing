# Procedure: brief

The lead follows this to write a short, high-quality design brief (under 750 words) for any Signifi marketing or sales piece: deck, brochure, one-pager, case study, web page, email. `/signifi-marketing:write-collateral` uses it for new pieces, adapted pieces and brief-only requests, and when a change request alters the reader or the message.

A good brief is short and single-minded: one reader, one message, one action. It gives a real insight about the reader (a tension or a moment), not a demographic. It states the response we want: what they should think, feel and do. Everything else is support.

1. **Work folder.** Read `work_folder` from `${CLAUDE_PLUGIN_DATA}/config.json`. If the file is missing, run `/signifi-marketing:setup` first. Pick a short slug (`one-pager-warehouse`). Create `<work>/<slug>/` and copy `${CLAUDE_PLUGIN_ROOT}/templates/status.md` there as `status.md`. If the folder already exists, ask before reusing it. When adapting an existing piece, start from its `brief.md` and change only what differs.

2. **Read** from `${CLAUDE_PLUGIN_ROOT}`:
   - `WORKFLOW.md`, section Rules;
   - `templates/design-brief.md`;
   - `knowledge/company/writing-principles.md`, including the value equation;
   - `knowledge/company/audiences.md` (segments and personas);
   - the product line's `knowledge/product-lines/<line>/messaging-guide.md` (one-minute summary, the problem in depth, who it's for, how it works, story bank, proof bank, "Communication Pillars by Role", value levers). If the line has no guide, stop: per Rules, the guide comes first, with `/signifi-marketing:messaging-guide`;
   - the reader's buying-committee row in `knowledge/sales-process/sales-process-icp.md`;
   - `knowledge/company/proof-bank.md`;
   - for decks, `brand/slides/STRUCTURES.md` and `brand/slides/STYLES.md`.

3. **Fill and ask.**
   - Fill in everything the request and the sources already answer.
   - Ask the user only for the gaps that change the work: at most four questions, each with 2–3 options, using AskUserQuestion. Typical gaps: the reader, inform vs persuade, the next action, the feeling, public vs internal, a blocker reviewer.

4. **Write `<work>/<slug>/brief.md`** from the template. Rules:
   - **Under 750 words.** Count them: `wc -w <work>/<slug>/brief.md`. Cut adjectives and background first.
   - **Objective:** one sentence. Pick **Inform** or **Persuade**, not both.
   - **Reader:** one named role in one situation, with their tension in their own words. Use the guide's "before" lines; never invent a quote.
   - **Feel:** one emotion, and the concrete image that carries it.
   - **Do:** one action, specific and easy to say yes to.
   - **Single message:** one sentence. Reasons to believe come only from the proof bank, with their caveats.
   - **Lever:** the one value-equation lever this piece pulls hardest, and how.
   - **Reviewers:** per WORKFLOW.md Rules: one buyer persona from `knowledge/personas/`; a second only for a named blocker (`finance` or `it-security`) with the reason; `rep` for sales material.
   - **Public, sales-only or internal.** This decides customer naming and whether Arc can be named.
   - **Decks: one structure and one style.** Pick the structure whose sales phase and reader match the brief, and the style that suits the reader (or the presenter's stated preference). Ask the user only if two fit equally.

5. **Self-check before handing over:**
   - Could a designer who reads only this brief make the right piece?
   - Is there exactly one reader, one message and one action?
   - Does every number have a proof-bank row?

   Fix any "no".

6. **Hand over.**
   - Set `status.md` to Stage `brief`.
   - Show the user the brief, its word count, the reviewer list and the open items, and ask for approval.
   - The approved brief is the input for the build and for every reviewer.
