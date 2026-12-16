# Presentations

Sales decks are built on a **1920 × 1080** canvas, the same canvas as the brand guidelines and the HD Locker brochure. Use the `slide-*` type styles exactly. Their sizes are in px at that canvas (equal to pt in PowerPoint at 1920×1080 / 20 in × 11.25 in).

**Slide layouts live in `slides/`:**
- `slides/LAYOUTS.md`: every slide layout and its variants, by ID (`stat-trio`, `section-opener/red`), with its slots and type styles, plus the heading blocks. Briefs, outlines and slides use these IDs.
- `slides/STYLES.md`: presenter styles (`standard`, `photo-led`, `data-led`, `minimal`) that pick a variant per layout and set density limits.
- `slides/STRUCTURES.md`: the default slide order for each deck type (`intro`, `solution`, `pilot-proposal`, …).
- `slides/deck.css`: the shared stylesheet (canvas, grounds, footer, one class per layout), loaded after `tokens.css` and `components/bundle.css`. `slides/layouts/` holds a sample of every layout variant.

A brief picks one structure and one style.

## Grid

- **Margins:** headlines and body sit inside a **128px** content margin on all sides, and above y 920 (`deck.css` pads the slide 128 / 128 / 160). Page furniture (logo, page number) may sit closer to the edge, but never inside the **40px** (`space-6`) minimum. Only photos and color blocks bleed.
- **Columns:** 12 columns across the 1664px content width, 40px gutters. Common splits: text on 4 columns + image on 8; three 4-column feature columns; or an 820px full-bleed photo beside an 844px text column (`photo-split`).
- **Headline position:** top-left at the content margin (x = 128, y = 128).

## Logo on every slide

Every deck carries the Signifi logo on every slide. Get the file and choose its color as README §3 Logo says.

- **PowerPoint and InDesign:** put the logo in the slide master and its layouts (PowerPoint: Slide Master), not on individual slides.
- **Claude Slides and HTML decks:** these have no master, so the logo goes on every slide as markup: `<img class="slide-logo">` on content slides and section openers, the tag-line logo on the cover and closing, as `slides/LAYOUTS.md` (Furniture) sets out.

Logo widths are set in `slides/deck.css` (`.slide-logo`, `.cover-logo`, `.cl-logo`) and nowhere else; PowerPoint masters use the same widths.

| Slide layout | Logo version | Position |
| --- | --- | --- |
| Cover | With tag line ("Solutions Inc."), reversed or white for the ground | Top-left at the content margin (`.cover-logo`) |
| Section opener | Wordmark only: white on Calm Red, reversed on Premium Black, black on white | Bottom-right (`.slide-logo`) |
| Content slides (all other layouts) | Wordmark only: black on white, warm white or the light foot of Gradient Mood; reversed on Premium Black or dark photos | Bottom-right at the content margin (`.slide-logo`) |
| Closing | With tag line, white on Calm Red, reversed on Premium Black | Top-left, or centred on `closing/dark` (`.cl-logo`) |

- Keep 3 × "I" clear space around it. On a full-bleed photo, place it over a calm area in the version with the stronger contrast.
- Nothing else sits in the logo's corner: page numbers go bottom-left.
- **For agents building a deck from this file:** fetch the logo first, place it per this table (in the master, or on every slide where there is none), and check one cover, one content slide and one dark slide to confirm the right version shows on each ground.

## Rules

- One message per slide. If a slide needs more than ~40 words of body, split it.
- Footer: the wordmark logo bottom-right (see Logo on every slide); page number bottom-left in `slide-small`, `ink-muted` (white `on-accent` on Calm Red slides). `deck.css` gives both as `slide-logo` and `slide-pageno`.
- Red is the pointer: one red element per slide (a highlight, a CTA, the graphic element), apart from Calm Red section and cover slides.
- Charts: Premium Black and `gray-*` series, with one highlighted series: the one the slide is about, in Signifi Red, or, when that series is a saving, in green (`--green-700` for bars and fills, `--green-800` for its labels and other text). One highlight colour per chart: never red and green together. Label values directly in Barlow; skip legends where you can.
- Never put body text on the pattern, on Gradient Mood below its top 40%, or on busy photo areas.
- **PowerPoint fonts.** Set the theme fonts to Headings **Inter Tight** and Body **Barlow**, using the weights in the README's Typography section, and embed the fonts when saving. Fallbacks follow the token stacks (Aptos for headings, Bahnschrift for body; Arial last). Decks sent to people outside Microsoft 365 go out as PDF so the fonts hold.
- Enter the six palette colors (white, warm white, premium black, signifi red, calm red, gray-600) as theme colors.
