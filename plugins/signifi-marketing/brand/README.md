# Signifi

Signifi's design system for sales presentations, brochures and the website. It turns the **Signifi Brand Guidelines v1.0 (October 2026)** into tokens, components and assets.

> **Brand vision:** A world where access to physical products and services is as intelligent and effortless as digital access.

**Start here:** read this brand book, then **Layout and content principles** (how any slide, web section or panel is composed), then the section for what you are making: **Presentations**, **Brochures** or **Web**. Colors, type and spacing come from `tokens.css`. Never type hex values or sizes by hand. Shared component styles are in `components/bundle.css`, slide layouts are in `slides/`, and logos, graphic elements and product photos are under Assets. To see all of it at once, open the brand preview (`preview.html`; see **Brand preview** below).

**Tokens.** `tokens.css` is the only place a token's value is written. Change it by hand through `/signifi-marketing:update-knowledge`, then have a reviewer check the change before it is committed: every `var(--…)` used in `components/`, `slides/` and `preview.html` still exists, light and dark values are both set, and the contrast notes in the comments still hold. Other files name tokens; they never repeat their values.

---

## 1. What the brand stands for

Signifi builds intelligent self-service hardware (lockers, kiosks, device-management units) and the software behind it (SignifiVISION™). The brand's central idea is a **connection between two needs**:

| People want **easy access** | Businesses need **greater control** |
| --- | --- |
| Convenience, speed, simplicity, independence, less waiting | Security, visibility, accountability, efficiency, integration, operational control |

Signifi sits where the two overlap, and connects them through intelligent automation. Every piece of material should show both sides: the human benefit and the business outcome.

**Personality:** modern, confident, precise, with a human side. Think engineering excellence, not gadget hype.

## 2. Voice and copy

Copy in the brochure and guidelines follows a clear pattern. Keep to it.

- **Short, declarative pairs and threes.** *"More capacity. Lower costs. Greater intelligence."* *"Simplified Access. Greater Control."* Each phrase pairs a gain with a measurable result.
- **Feature titles are 2–4 words** with a twist of benefit
- **Numbers do the talking.** Put the number big and the unit small: **96** Devices, **7** sq. ft. Floor Area.
- **Case:** sentence case for headlines and body in sales material (the brochure). Title Case is kept for the brand vision statement and campaign taglines (*"Device Management. Reimagined."*). Stat labels are the other exception: Title Case, as on the brochure (*Floor Area*). Buttons are sentence case (*Learn more*).
- **Trademarks:** Signifi™ in first use on a cover, SignifiVISION™ in each document. The company is *Signifi Solutions Inc.*
- Avoid: exclamation marks, jargon without a payoff, "revolutionary", emoji.

## 3. Logo

The logo is the most visible brand asset, so it is applied the same way everywhere. Files: **Assets → Logos**.

| Version | When |
| --- | --- |
| `signifi-logo-tagline.svg`: wordmark + "Solutions Inc." + ™ | Covers, back pages, first slide, website footer: wherever there's room for the tag to stay legible |
| `signifi-logo.svg`: wordmark only | When the tag line would be too small to read: headers, slide footers, product renders, social avatars |
| `signifi-mark-*.svg`: the red triangle from the "N" | Favicon, app icon, a tiny brand cue. Never as a substitute for the wordmark on a cover |

**Getting the logo files.** Use the first source you can reach:
1. **This system's SVGs** (vector, exact colors), under **Assets → Logos**: `signifi-logo.svg`, `signifi-logo-reversed.svg`, `signifi-logo-white.svg`, the `-tagline` versions and the marks. Prefer these for anything that scales or prints.
2. **The signifi.com website SVG**, `signifi-logo-tagline-reversed-web.svg` in Assets → Logos: the vector logo from the live site, a white wordmark with the red accent, plus "Solutions Inc." and ™ in grey (#797879). It's for **dark grounds only** (Premium Black, Gradient Mood's upper half, dark photos): web headers and footers, dark cover and closing slides. Its accent is #E22F4A, one step off the guide's #E12E4A; the difference is invisible, and either is acceptable. Paste its markup inline in HTML or place it as an image in decks.
3. **The public logo files on signifi.com**, for agents and tools that can't read this system's assets:
   - PNG: https://media.signifi.com/app/uploads/2024/07/Creation-sans-titre-5.png
   - WebP (1024 × 1024): https://media.signifi.com/app/uploads/2020/06/grid-branding-setup-09-1024x1024.webp

   Download the file and place it in the deck, document or page; don't hotlink it from a final deliverable. Before using it, look at the image to see which version it is (dark wordmark for light grounds, or white for dark grounds), and follow the color rules below. If it doesn't match the ground, use the matching SVG from Assets instead.

**The logo is part of every template.** PowerPoint decks and InDesign brochures carry the logo in the slide master and page template, not pasted slide by slide. Claude Slides and HTML decks have no master: there the footer logo is placed on every slide as `<img class="slide-logo">`, per `slides/LAYOUTS.md`. See the logo placement tables in **Presentations** and **Brochures**.

**Colors (from Primary Logo Usage on Colors):**
- On **Pure White** and **Warm White**: black wordmark with the red accent (`signifi-logo.svg`).
- On **Premium Black**: white wordmark with the red accent (`signifi-logo-reversed.svg`).
- On **Signifi Red / Calm Red gradient**: all-white (`signifi-logo-white.svg`). The red accent would vanish here.
- On photography: only over a calm area, in whichever of the above gives the stronger contrast.

**Clear space:** keep space of **3 × the width of the letter "I"** on every side. Nothing (other logos, text, graphic elements) enters it.

**Minimum size:** **25 mm wide** in print. On screen that's about **95 px** (25 mm at 96 dpi); below about 160 px use the version without the tag line.

**Don't:** recolor it (the accent is always Signifi Red or white), stretch, outline, add effects or shadows, rotate, put it on a busy part of a photo, set "Signifi" in a font to fake it, or move the red accent.

## 4. Color

The palette is mostly monochrome with one confident red. **White and black do the work; red points.**

| Role | Token | Value | Meaning |
| --- | --- | --- | --- |
| Primary background | `pure-white` | #FFFFFF | Clarity & simplicity |
| Soft background | `warm-white` | #E9E8E4 | Human warmth & approachability |
| Dark ground / text | `premium-black` | #0E1314 | Strength & precision |
| Accent | `signifi-red` | #E12E4A | Innovation & energy |
| Deeper accent | `signifi-calm-red` (+ `gradient-calm-red`) | #A71F38 · #6D0F26→#E12E4A | Warmth & confidence |
| Atmosphere | `gradient-mood` | #303235→#7F8285→#C2C7CA | Depth & intelligence |

**Tints and shades** (`warm-200`…`warm-900`, `gray-400`…`gray-900`, `red-500`…`red-900`) come from the core colors. They add depth and hierarchy **without adding new colors**. Shades give contrast and emphasis; tints give soft backgrounds and supporting graphics.

**Proportions:**
- Layouts: about **60% white or warm white, 30% black or grey, up to 10% red**. Red marks one thing per view: the key message, the action or the graphic element.
- Product renders: **70% black, 30% white**. Signifi Red is reserved **only** for the logo and the UI screen.
- A Calm Red gradient panel can take a whole cover or a third of a spread (see Brochures). That's the one place red covers a large area.

**In code use the semantic tokens**, which switch between light and dark grounds: `surface`, `surface-alt`, `surface-raised`, `ink`, `ink-muted`, `ink-subtle`, `line`, `accent`, `accent-fill`, `accent-hover`, `accent-text`, `on-accent`. Use the raw palette tokens only for brand fills (graphic elements, color blocks).

**Gradients:** use only `gradient-calm-red` and `gradient-mood`, with their approved stops and direction. No extra colors, no dramatic or steep transitions.

**Accessibility:**
- `signifi-red` text on white measures **4.48:1**, just under the 4.5:1 AA threshold. Use it for large text only: 24px+, or 18.66px+ at bold 700 (Barlow SemiBold 600 doesn't count as bold here). For red links or body emphasis use `accent-text` (Calm Red, 7.3:1).
- White on flat `signifi-red` also measures 4.48:1, so it's for large text only. Primary buttons fill with `accent-fill` (`red-600`, #D22A45), where white measures 5.05:1, and hover to `accent-hover` (7.25:1). On the Calm Red gradient, white text is fine at any size over its darker half.
- `gray-600` / `ink-subtle` (3.86:1 on white) is for large text (24px+, or 18.66px+ at bold 700) and decoration only. On Premium Black it measures 4.84:1 and works at any size.

## 5. Typography

Two families. Inter Tight speaks; Barlow explains. Both are free Google Fonts, so they are the brand faces everywhere: slides, brochures, print and the web.

| Family | Token | Weights | Use |
| --- | --- | --- | --- |
| **Inter Tight** (primary) | `--font-display` | Regular 400, Medium 500 | Headlines and key brand statements. *Modern. Confident. Precise.* |
| **Barlow** (secondary) | `--font-text` | Light 300, Regular 400, SemiBold 600 | Body copy, subheadings, numbers, product specs, labels, supporting information. *Precise. Functional. Reliable.* |

**The type styles.** Sizes, leading and weights live only in `tokens.css` (the `--text-*` variables and the matching classes). Use the style by name; don't copy its numbers.

| Style | Face | Use |
| --- | --- | --- |
| `slide-h1` | Inter Tight Medium | Cover titles and cover statements |
| `slide-h2` | Inter Tight Medium | Section openers, key brand statements |
| `slide-h3` | Inter Tight Regular | Slide headlines, brochure headlines |
| `slide-h4` | Barlow SemiBold | Subheadings, feature titles |
| `slide-body` | Barlow Regular | Body copy on slides and brochure panels |
| `slide-small` | Barlow Regular | Feature descriptions, captions, footnotes: the smallest text on a slide |
| `stat`, `stat-label` | Barlow Regular | Numbers and their labels on brochure panels |
| `--text-slide-stat`, `--text-slide-stat-sm`, `--text-slide-stat-hero` | Barlow Regular | Numbers on slides: a stat row, a stacked column, or one hero number |
| `--text-slide-number` | Barlow Light | The section number on a numbered section opener |
| `web-display` … `web-small`, `label` | as above | The screen scale, derived from the same ratios (see Web) |

- Put **40px** (`space-6`) between a headline block and its body.
- Headlines are tight (H1 leading is *less* than its size) and set left-aligned, ragged right, never justified or centred in body layouts.
- All numbers, specs and data use Barlow. That includes stats set in a headline.
- Nothing on a slide is smaller than `slide-small`.

**Loading the fonts.**
- Web and HTML: `components/bundle.css` imports both from Google Fonts; link it after `tokens.css`.
- PowerPoint and print: install Inter Tight and Barlow from Google Fonts. In PowerPoint, set the theme fonts to Headings **Inter Tight**, Body **Barlow**, and embed the fonts when saving (File → Options → Save → Embed fonts) so the deck holds on machines without them.
- Fallbacks, in the order of the token stacks: `--font-display` = Inter Tight → Aptos → Segoe UI → Helvetica Neue → Arial; `--font-text` = Barlow → Bahnschrift → Grandview → Arial. Aptos, Bahnschrift and Grandview are Microsoft 365 fonts, licensed for Office documents only, never for the website. Grandview stands in when italics are needed.
- If a fallback wraps a headline differently, refit the line breaks; don't shrink the type sizes.

## 6. The graphic element

The brand shape is a **quarter circle**. It echoes connection and movement, and it plays against the square, engineered product. Files: **Assets → Graphic elements**.

- **Single:** one quarter circle (`element-single.svg`).
- **Pair:** two quarters joined into a leaf (`element-pair.svg`), or stretched into a capsule (`element-wide.svg`).
- **Pattern:** quarters repeated and rotated on a square grid (`element-pattern.svg`).

**Rules**
- Fill with `gradient-calm-red` (dark bottom-left → bright top-right), flat `signifi-red`, or `warm-white` on white for a quiet texture (`*-warm.svg`, as on the brand vision page).
- Keep proportions: always true quarter circles. Never squash them into ellipses.
- Align to the layout grid. A shape can bleed off an edge, or crop a photo (the cover photo is masked by a large quarter curve).
- Use one gesture per layout (a single, a pair or a pattern patch). It adds movement and recognition without competing with content.
- Never put text on top of the pattern.

## 7. Imagery

**Product renders.** High-resolution (3K), realistic, premium.
- *Lighting:* even, top-to-bottom; subtle contact shadow at the base; soft shadows on the unit; integrated lighting on where the design allows.
- *Materials:* matte black with a subtle noise texture; about 70% black, 30% white; Signifi Red only for the logo and UI screen.
- *Background:* the Gradient Mood, minimal and consistent.
- *Macro shots:* close-ups of edges, finishes and mechanisms, with directional light and dramatic contrast.

**Environments.** Calm, warm, sophisticated spaces with soft warm light, and greenery wherever it fits. Organic forms balance the geometric unit. In operational settings (warehouses, retail back-rooms) show clean, orderly spaces and real use: a worker scanning in, an employee collecting a device. See `Assets → Product photography`.

**Composition.** Place the unit on a rule-of-thirds vertical, not centred. Put the logo on the unit near the golden-spiral focal point, and leave generous negative space around the product.

**People.** Authentic interactions between people and technology. Show diverse backgrounds and professional settings, plus engineering and design teams at work. Use natural expressions, soft lighting and warm tones. Balance human warmth with engineering precision. No staged stock-photo grins, no watermarked comps in final material.

## 8. Layout principles

- **Generous white space.** One idea per slide or panel.
- **Color blocks, not boxes.** Divide space with full-bleed fields of `surface-alt`, Premium Black or the Calm Red gradient. Don't use bordered cards.
- **Square corners** everywhere (`radius-none`). The only curves come from the graphic element. Web buttons and inputs may take `radius-sm`.
- **Left-aligned type** on a clear grid: a 40px minimum edge on a 1920 canvas (content sits further in), 12-column web grid.
- **Flat.** No drop shadows except the product contact shadow and web cards over imagery.

## 9. Components

The components here are HTML/CSS patterns, styled by `components/bundle.css` on top of `tokens.css`. Copy their markup into slides, landing pages or brochure layouts:

- **Button**: primary (red), dark, outline, text link.
- **SectionHeading**: eyebrow, headline, body: the type rules applied.
- **StatBlock**: big Barlow number with a small unit and label.
- **FeatureGrid**: the brochure's titled benefit grid.
- **BulletList**: short benefit bullets with the brochure's mid-dot.
- **HeroPanel**: the Calm Red cover panel with the logo, title and intro.
- **GraphicElement**: single, pair and pattern compositions.
- **ProductCard**: a product render on Gradient Mood, or an environment photo, with a name and spec line.

## 10. Checklist before anything ships

- Logo version, color and clear space are correct, and the logo is at or above its minimum size.
- Red appears in about 10% of the view or less, on one focal element (except Calm Red cover panels).
- Headlines use Inter Tight; body, numbers and specs use Barlow; sizes come from the `tokens.css` type styles.
- Only approved gradients, with no added colors.
- Product renders follow the 70/30 rule; red only on the logo and UI.
- All text meets contrast: small text is never in `signifi-red`, and never in `gray-600` on light or grey grounds.
- Copy follows the short, outcome-first pattern.

## 11. Brand preview

`preview.html` shows the whole system on one page: tokens, assets, these rulebooks, components, slide layouts, and a sample brochure and web page. Open it straight from disk (double-click it); no server is needed.

Browsers don't let a page opened from disk read other files, so the page reads a packed copy of the brand files, `preview-data.js`. That file is generated: never edit it. After any change to `brand/` or `assets/images/`, rebuild it from the plugin folder:

```
python3 bin/build_brand_preview.py
```

`python3 bin/build_brand_preview.py --check` fails when `preview-data.js` is out of date.

Every token can be edited on the page to try a change. Edits stay in that browser only. **Export tokens.css** downloads the file with just the edited values replaced (or **Copy diff**); hand that to `/signifi-marketing:update-knowledge`, which makes the change and has it reviewed (see **Tokens** above).
