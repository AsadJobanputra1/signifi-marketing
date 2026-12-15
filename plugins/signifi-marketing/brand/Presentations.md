# Presentations

Sales decks are built on a **1920 × 1080** canvas, the same canvas as the brand guidelines and the HD Locker brochure. Use the `slide-*` type styles exactly. Their sizes are in px at that canvas (equal to pt in PowerPoint at 1920×1080 / 20 in × 11.25 in).

## Grid

- **Margins:** 40px (`space-6`) is the minimum edge on all sides, for page furniture (logo, page number). Headlines and body sit inside the wider content margin: about 7% of the width at the sides and 12–15% of the height top and bottom (see Layout and content principles). Section titles are the exception below.
- **Columns:** 12 columns, 40px gutters. Common splits: text on 4 columns + image on 8; or three 4-column feature columns.
- **Section title position:** top-left, as in the guidelines ("Primary Logo", "Brand Colors" titles sit at x = 40, two lines of `slide-h3`/H2).

## Logo in the slide template

Every deck carries the Signifi logo in its slide master and layouts, so it appears on every slide. Get the file as the README's Logo section says: the SVGs in Assets → Logos (on dark covers and closing pages, `signifi-logo-tagline-reversed-web.svg` from signifi.com works too), or the public files at https://media.signifi.com/app/uploads/2024/07/Creation-sans-titre-5.png and https://media.signifi.com/app/uploads/2020/06/grid-branding-setup-09-1024x1024.webp.

| Slide layout | Logo version | Position and size (1920 × 1080) |
| --- | --- | --- |
| Cover | With tag line ("Solutions Inc."), reversed or white for the ground | Top-left inside the 40px margin, about 320px wide |
| Section opener | Wordmark only, white | Bottom-right, about 120px wide |
| Content slides (all other layouts) | Wordmark only: black on white or warm white, reversed on Premium Black or dark photos | Bottom-right inside the 40px margin, about 120px wide |
| Closing | With tag line, white on Calm Red | Centred or top-left, about 400px wide |

- Put the logo in the master/layout (PowerPoint: Slide Master; Slides artifacts and HTML: the shared slide frame), not on individual slides.
- Keep 3 × "I" clear space around it. On a full-bleed photo, place it over a calm area in the version with the stronger contrast.
- Nothing else sits in the logo's corner: page numbers go bottom-left.
- **For agents building a deck from this file:** fetch the logo first, add it to every layout per this table, and check one cover, one content slide and one dark slide to confirm the right version shows on each ground.

## Slide types

| Slide | Ground | Content |
| --- | --- | --- |
| **Cover** | Premium Black, or a Calm Red gradient panel on the left third + full-bleed photo | `signifi-logo-tagline` (reversed or white), title in `slide-h1`, one-line intro in `slide-body`, year or date in DIN bottom-right. A large quarter-circle can crop the photo. |
| **Section opener** | Calm Red gradient, or Premium Black | Section number in DIN Light (very large; `ink-subtle` on Premium Black, white `on-accent` on Calm Red), title in `slide-h2`. |
| **Statement** | Pure White | One sentence in `slide-h2`, left-aligned, upper half. A people photo masked by a quarter circle on the right. A Warm White pattern patch is optional. |
| **Feature grid** | Pure White | `slide-h3` headline + 3 features (or 6 as two rows of 3): title `slide-h4`, text `slide-small` (see FeatureGrid). |
| **Stats** | White or Warm White | 2 or 3 StatBlocks across, a headline above, product render beside. |
| **Product** | Gradient Mood or a lifestyle environment | Render placed on a rule-of-thirds line; at most 3 short spec lines in DIN. |
| **Closing** | Calm Red gradient | All-white logo with tag line, a contact line in DIN, a "Learn more" CTA. |

## Rules

- One message per slide. If a slide needs more than ~40 words of body, split it.
- Footer: the template's wordmark logo bottom-right (see Logo in the slide template); page number bottom-left in `slide-small`, `ink-muted` (white `on-accent` on Calm Red slides).
- Red is the pointer: one red element per slide (a highlight, a CTA, the graphic element), apart from Calm Red section and cover slides.
- Charts: Premium Black and `gray-*` series, with Signifi Red for the one series the slide is about. Label values directly in DIN; skip legends where you can.
- Never put body text on the pattern, on Gradient Mood below its top 40%, or on busy photo areas.
- Product slides: background Gradient Mood, unit off-centre, logo on the unit near the focal point.
- **PowerPoint fonts.** In the theme fonts, map Headings to **Neue Montreal** and Body to **DIN 2014** when they're installed. In the shared sales template (opened by people without the brand fonts), use the PowerPoint-native pair instead: Headings **Aptos** and Body **Bahnschrift**.

  | Type rule | Brand face | PowerPoint alternative |
  | --- | --- | --- |
  | H1, H2 (Medium) | Neue Montreal Medium | Aptos SemiBold |
  | H3 (Regular) | Neue Montreal Regular | Aptos |
  | H4 (Demi) | DIN 2014 Demi | Bahnschrift SemiBold |
  | Body, Small | DIN 2014 Regular | Bahnschrift (Grandview if italics are needed) |
  | Stats and numbers | DIN 2014 Regular / Light | Bahnschrift / Bahnschrift Light |

  Keep the type-rule sizes and leading. Last resort is Arial for both. Decks sent outside Microsoft 365 users should go out as PDF so the fonts hold.
- Enter the six palette colors (white, warm white, premium black, signifi red, calm red, gray-600) as theme colors.
