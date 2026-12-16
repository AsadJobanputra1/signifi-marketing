---
name: "design-slide"
description: "Design rules, imagery and speaker notes for any slides, deck, presentation or HTML slide page: one idea per slide, groups of 1/2/3/5, generous whitespace, vivid visuals, the user's brand. Use for pitch decks, report-to-slides and restyles."
user-invocable: false
---

# Minimalist Slide Design

Use this skill when you create or restyle slides, a deck, an HTML page used as slides, or any slide-like visual. It comes from studying a minimalist presentation template (25 frames). The skill keeps that template's **information architecture and visual balance** and swaps in the user's **brand, fonts and content**.

The core idea: **each slide makes one point, says it in few words, shows it with one strong visual, and leaves plenty of empty space.** The detail that doesn't fit on the slide goes into the **speaker notes** (section 8), so the deck stays minimal without losing substance.

Every deck you produce has three parts: slides in the user's brand, a strong visual on every slide (section 6), and speaker notes for every slide.

**Signifi decks.** The brand is already supplied: don't ask for it. Use `${CLAUDE_PLUGIN_ROOT}/brand/` instead of sections 1, 4 and 5 of this skill: tokens and fonts from `brand/tokens.css`, layouts by ID from `brand/slides/LAYOUTS.md` (not the pattern library in section 5), variants from the brief's style in `brand/slides/STYLES.md`, and the slide order from `brand/slides/STRUCTURES.md`. Signifi headlines are sentence case, and six items work as two rows of 3 (`feature-6`). Signifi images come only from the brand assets (`brand/assets/`), `${CLAUDE_PLUGIN_ROOT}/assets/images/` (check its `PROVENANCE.md` for what each file shows and where it came from) or files the user supplies: no generated or stock images, which overrides sources 2 and 3 in section 6.2. Simple flat SVG drawings (section 6.2, source 4) remain allowed; where no image fits, use a labelled placeholder. Sections 2, 3 and 6–8 still apply wherever the brand files say nothing.

---

## 1. Brand and images first: the user supplies them

The user is expected to provide their brand. The template look exists to carry *their* identity, so a deck in the neutral defaults isn't finished. The defaults are only a fallback.

**Before building**, check for brand input in this order:
1. Brand details in the request or conversation (colours, fonts, logo, a screenshot or an existing deck).
2. A design system or brand file in the session (a Design System artifact, brand guide, CSS, Figma styles).
3. Values already filled in the **Brand value** column below.

If brand or images are missing, **ask before building**, in one short message:
> "What are your brand colours (hex if you have them), heading and body fonts, and logo? And do you have images to use, such as product, team, office or customer photos, or a brand photo library?"

- At minimum you need **one primary brand colour**. Derive the rest from it as described under "Deriving a palette" below. Don't ask for every token.
- If the user has no brand but wants a look, offer the theme-factory skill's themes if it's available.
- If the user can't answer or isn't there to ask, build with the neutral defaults and the image fallbacks in section 6. Say clearly at the top of your reply that defaults were used and what to send to brand the deck. Keep every colour and font in variables or theme styles so swapping them in later is a one-line change.
- If the user gives a brand once, reuse it for the rest of the conversation without asking again.

**Deriving a palette from one or two brand colours:**
- `--accent`: the brand primary as given.
- `--bg`: a very light tint of the primary (about 4–8% saturation, 93–96% lightness), or the warm off-white default if the primary is very saturated.
- `--bg-alt`: a near-white (97–98% lightness) from the same hue family.
- `--bg-tint`: a light tint of the secondary colour, or the primary at about 12–18% strength.
- `--ink`: the brand's dark colour if it has one, otherwise a near-black slightly warmed or cooled toward the primary hue.
- Check contrast after deriving the palette (body text ≥ 4.5:1).

### Brand tokens (the user provides them; defaults are a fallback)

| Token | Role | Template default (neutral) | Brand value |
|---|---|---|---|
| `--bg` | Main slide background | warm off-white `#EEEAE4` | |
| `--bg-alt` | Second background, used to alternate slides | cream `#FBF9F4` | |
| `--bg-tint` | Tinted panel or section background | soft sage-grey `#E2E4DF` | |
| `--ink` | Headlines and key numbers | charcoal `#222222` | |
| `--ink-muted` | Body text, captions | `#555555` | |
| `--accent` | One accent at most per slide (rule, icon, highlight) | none, the template is monochrome | |
| `--font-head` | Headlines, big numbers | geometric sans, e.g. Poppins SemiBold | |
| `--font-body` | Body, labels | same family, Regular | |
| Logo | Small, in one corner or on the cover and closing slides only | none | |

**How to apply the brand without breaking the look:**
- Backgrounds stay light and low in saturation.
- On content slides, keep the brand's strongest colour to about 5–10% of the slide (rules, key numbers, small shapes, the motif's line work).
- A full-colour brand panel or background is reserved for the cover, section openers and the closing slide, at most one per slide. These slides are the deck's high points, so stronger colour there reads as rhythm instead of noise.
- Choose photos with a calm, consistent tone (muted, natural light, little clutter). Restyle or tint them toward the brand palette if needed.
- If the brand font is a serif or a condensed face, keep the same size ratios (section 4) and reduce letter-spacing only where needed.

---

## 2. Information architecture rules (the non-negotiables)

1. **One idea per slide.** If the slide needs two headlines, make it two slides.
2. **Write the headline as the message.** 2–6 words, Title Case, ideally 2 lines or fewer. If a reader saw only the headline, they should get the point.
3. **Group content in 1, 2, 3 or 5.**
   - **1**: a hero statement, quote, single big number or single product.
   - **2**: comparison, two people, two stats, two partners, two text columns.
   - **3**: services, steps/phases, contact methods, pillars.
   - **5**: timelines or milestone lists.
   - Lists of more than 5 are allowed only for navigation (agenda, table of contents, at most 8 rows) and must be single-line rows.
   - Never 4, 6 or 7 cards. Merge, split or cut content until it fits a valid group.
4. **Every item in a group has the same structure**: label, then short title, then 1–3 lines of body. Same length, same order, same image size.
5. **Body copy is short.** At most about 40 words per text block, and at most 3 short paragraphs on a single-idea slide. Cut to the claim and its proof.
6. **Numbers are heroes.** When a stat is the point, set it in display size (section 4) with a 1-line label and an optional 2-line note.
7. **Eyebrow labels add context, not content**: small, uppercase, letter-spaced, 2–6 words (e.g. "QUOTE AUTHOR", "DEVICE MOCKUP", "SHORT DESCRIPTION HERE").

### Rewrite test before designing
For each slide, write: `Headline (≤6 words) + one supporting sentence + one visual`. If that can't be done, the content isn't ready. Split it or cut it.

---

## 3. Layout system

Canvas: **16:9** (1920×1080, or 1600×900 / 1280×720 when scaled). Every value below is a percentage so it scales.

- **Outer margin:** about 7% of the width at the sides and about 12–15% of the height at top and bottom. Text never comes closer to the edge than this.
- **Images may bleed** to one or more edges (full height on one side, or a full-width strip at the top). Text never bleeds.
- **Grid:** 12 columns. Common splits:
  - **50 / 50**: image half and text half (or two panels with different backgrounds).
  - **60 / 40**: large image with a text column.
  - **Text 2/3 + image 1/3**: lists, agendas, timelines with a tall image on the right.
- **Whitespace:** about 40–50% of every slide is empty. If a slide feels full, remove elements rather than shrinking them.
- **Alignment:** left-aligned by default. Center only single-focus slides (objectives, pricing card, closing headline). Right-aligned text only when it sits against a left image (case-study style).
- **Vertical rhythm:** title block at the top margin, content anchored at the bottom or vertically centred. Keep a large gap between the title and content (at least 1.5× the headline size).
- **One visual focus per slide**: one dominant image, number or headline. Secondary images are small (thumbnails at most 1/6 of the slide).

---

## 4. Typography scale (relative to a 1080px-high slide)

| Element | Size | Weight | Style |
|---|---|---|---|
| Display number / closing headline | 140–200px | SemiBold | Tight letter-spacing; ALL CAPS only for a closing "GET IN TOUCH" type headline |
| Hero headline (section, cover) | 72–96px | SemiBold | Title Case, 2–3 stacked lines, line-height 1.1 |
| Slide title (standard) | 44–56px | SemiBold | Title Case, 1–2 lines |
| Item title (card, step, person) | 24–28px | SemiBold | |
| Quote | 44–52px | Medium | Sentence or Title Case, at most 4 lines, in quotation marks |
| Body | 18–22px | Regular | line-height 1.5, `--ink-muted`, about 45–60 characters per line |
| Eyebrow / meta label | 13–15px | Medium | UPPERCASE, letter-spacing +8–12% |

Use one font family, or two at most (head + body). Use no more than 3 sizes on any one slide, besides the eyebrow.

---

## 5. Slide pattern library

Pick a pattern by what the slide must do. Alternate patterns and backgrounds (`--bg`, `--bg-alt`, `--bg-tint`) so consecutive slides don't look identical.

| Purpose | Pattern | Group |
|---|---|---|
| **Cover / section opener** | Image left (about 45%, inset or bleed), eyebrow + 2-line hero headline + 2-line body on the right | 1 |
| **Agenda / Table of contents** | Title top-left, list of single-line rows (time or page number aligned right) in 2/3 of the width, tall image on the right third | list ≤8 |
| **Statement / About** | Eyebrow top-left, hero headline at the left middle, short body below, tall image on the right | 1 |
| **Objectives / Purpose** | Centered title + 2-line body, wide image below | 1 |
| **Quote** | Eyebrow ("QUOTE AUTHOR"), large quote at the left, one small image top-right on a contrasting panel | 1 |
| **Philosophy / Two columns** | Big title left + body right on the top row, two images or two text columns across the bottom | 2 |
| **Product intro** | Large image left (about 55%), eyebrow + title + short body right | 1 |
| **Strategy** | Full-width image strip at the top, title bottom-left, body bottom-right | 1 |
| **Team** | Title + 1-line intro left, 2 portrait photos (same crop) with name + uppercase role | 2 |
| **Highlights / Stats** | Image strip at the top, title left, 2 stats: label, then display number, then 2-line note | 2 |
| **Single big data point** | Title + narrow body left, huge number bottom-right, image strip top-right | 1 |
| **Services / Features** | Big stacked title left, 3 rows on the right (thumbnail + title + 2-line body) | 3 |
| **Process / Phases** | Title + image top, 3 numbered steps in a row joined by thin arrows (→) | 3 |
| **Timeline** | Title, 5 milestones on a thin vertical line (year bold + 1–2 line description), image on the right third | 5 |
| **Partners / Clients** | Title, 2 rows (logo in a white box + name + 2-line description), image on the right | 2 |
| **Case study / Portfolio** | Square image left; right-aligned year, project title, description and meta pairs (Client / Services) | 1 |
| **Device mockup** | Eyebrow + title + body bottom-left; device centred on a tinted right panel | 1 |
| **Pricing / Offer** | Image left half; centred card right: plan label, display price, 2-line note | 1 |
| **Contact** | Image on the left panel, title + 4–5 meta lines (company, address, phone, email, web) on the right panel | 1 |
| **Closing** | Image strip at the top, huge uppercase headline, 3 contact items evenly spaced along the bottom | 3 |

If no pattern fits, build one from the same parts: one title block, one dominant visual, one valid group.

---

## 6. Imagery: make it vivid

In a minimal deck, the image does most of the emotional work. With few words on the slide, one strong visual is what makes it feel rich instead of empty. Every slide gets one dominant visual.

### 6.1 Plan the visuals first (image brief)

Before sourcing anything, write a one-line brief for each slide's visual:

```
Slide 03 · hero · 4:5 portrait · picking robot carrying a tote down a warehouse aisle, natural light, empty space on the left · photo
```

- **Role:** *hero* (dominant, about 40–55% of the slide), *supporting* (strip or thumbnail), or *motif* (background pattern or shape).
- **Art direction for the whole deck:** pick one photography style (natural light, muted or warm or cool, calm, little clutter), one crop logic and one treatment (natural colour, or duotone in brand colours). Write it as one style sentence and reuse it for every image, so mixed sources still look like one set.

### 6.2 Sources, in order of preference

1. **The user's own images** (asked for in section 1). Real images of the actual product, team and place beat anything generated or stock. If they share a folder or link, choose from it against the briefs.
2. **Generated images**, only when an image-generation tool is actually available in this session. Check before offering; never promise one you don't have.
   - Lead the prompt with the subject and composition: what object, from what angle, where it sits in the frame, and where the empty space for text is. Then lighting and palette (name the brand colours), then the deck's style sentence. A prompt that leads with mood returns a poster, not a usable slide image.
   - Keep text, logos, UI and numbers out of generated images. The slide sets text in code, and generated text comes out garbled.
   - Match the slot's aspect ratio and generate at 1.5× its pixel size or more.
   - Look at every result. Regenerate once if it misses. One decisive image beats several mediocre ones.
   - Generated images are illustrative material, not evidence. Use them for concepts, environments, objects and abstract scenes. Never generate team headshots, customer logos, product screenshots, or real places and events and present them as real. Label any image that could be mistaken for real, and add it to the image list (6.4) for replacement.
3. **Licensed stock** (e.g. Unsplash, Pexels), when web access allows. Search for the subject's physical object, not its category ("warehouse robot carrying tote", not "technology"). Check the image loads and its licence allows the use, and credit it where required. Don't use photos of real public figures, or of recognisable people in a way that implies they endorse the company.
4. **Code-drawn visuals**, always available and often the most on-brand:
   - **A signature motif**: one abstract SVG shape system drawn in the brand palette and tied to the business (a route, grid, wave, orbit or stack), reused on every slide that has no photo. It is what keeps a photo-less deck looking like one set.
   - **Big type as image**: a huge number, word or initials on a tinted panel.
   - **Data as image**: a simple chart (use the dataviz skill if it's available).
   - **Diagrams** with countable parts (flows, cycles, steps) in flat SVG.
   - **Frames**: a CSS device or browser frame around a screenshot the user supplies.
   - **Duotone**: tint photos from mixed sources with the brand colours so they read as one set.

   Keep code-drawn art flat and geometric. Don't draw people, products or scenes with perspective in SVG; they look amateur. Use a placeholder (6.3) instead.

### 6.3 Placeholders when the real image comes later

When the right image doesn't exist yet (a team photo, a product shot), put in a deliberate placeholder rather than a weak substitute:
- Make it the exact slot size and crop, filled with `--bg-tint`, with a small eyebrow-style label saying what goes there: `PHOTO · Maya Chen headshot · 4:5`.
- Keep it in the layout so the slide still looks designed and the user can see what's missing.

### 6.4 Image list

End your reply with an **image list** covering every placeholder and every generated or stock image that should be replaced. Give the slide, slot, aspect ratio, subject and the style sentence for each, so the user can shoot it, find it or hand it to a photographer.

### 6.5 Treatment rules

- Crop images as clean rectangles with no rounded corners, shadows or borders. A thin inset (image inside the margin) and full bleed are both fine. Pick one per slide.
- People: consistent crop (head and shoulders), same background tone.
- Logos sit on white or `--bg-alt` boxes of equal size.
- Never stretch an image, and no clip art or decorative icon sets.

---

## 7. Building HTML slides

When the slides are HTML (a single page or a deck):

```html
<style>
:root{
  --bg:#EEEAE4; --bg-alt:#FBF9F4; --bg-tint:#E2E4DF;
  --ink:#222; --ink-muted:#555; --accent:#222;
  --font-head:'Poppins',system-ui,sans-serif; --font-body:'Poppins',system-ui,sans-serif;
  --mx:7%; --my:13%;
}
.slide{aspect-ratio:16/9; width:100%; position:relative; overflow:hidden;
  background:var(--bg); color:var(--ink); font-family:var(--font-body);
  display:grid; grid-template-columns:repeat(12,1fr); column-gap:2%;
  padding:var(--my) var(--mx); box-sizing:border-box; container-type:inline-size;}
.slide .bleed{position:absolute; top:0; bottom:0; object-fit:cover;} /* images that bleed */
.eyebrow{font-size:clamp(10px,0.75cqw,15px); letter-spacing:.1em; text-transform:uppercase; font-weight:500;}
.h-hero{font:600 clamp(32px,4.6cqw,96px)/1.1 var(--font-head);}
.h-title{font:600 clamp(24px,2.7cqw,56px)/1.15 var(--font-head);}
.h-item{font:600 clamp(14px,1.35cqw,28px)/1.25 var(--font-head);}
.display{font:600 clamp(60px,9cqw,200px)/1 var(--font-head); letter-spacing:-.02em;}
.body{font-size:clamp(12px,1.05cqw,22px); line-height:1.5; color:var(--ink-muted); max-width:34ch;}
</style>
```

- Size type in container units (`cqw`) so every slide scales as one piece.
- Use the 12-column grid for splits: `grid-column:1 / 7` and `7 / 13` for 50/50, `1 / 8` and `8 / 13` for 60/40.
- One `<section class="slide">` per idea. Set the background variant per slide with a modifier class.
- Load the brand fonts (or the fallback) once. Don't use more than two families.
- If the page is a scrolling deck, separate the slides with a small gap on a neutral page background, or use scroll-snap. Keep a 16:9 ratio at every width.
- Images: use `<img>` with `object-fit:cover` in a sized slot. Placeholders are the same slot with `background:var(--bg-tint)` and an `.eyebrow` label. Duotone: put the photo under a brand-colour layer with `mix-blend-mode:multiply` or `color`.

For Slides artifacts, PowerPoint or other tools, apply the same rules through that tool's own layouts, theme colours and text styles.

---

## 8. Speaker notes (write them for every slide)

The slide shows the one idea. The notes hold what the speaker *says*: the context, evidence, example and story that were cut from the slide to keep it clean. Write notes for every slide, including the cover and closing slides, unless the user says not to.

**Structure for each slide** (about 60–150 words, roughly 30–90 seconds spoken):

```
Slide 04 — Agenda
Key message: One sentence, the takeaway the audience must leave with.
Say:
- Talking point that expands the headline (the why or the so-what).
- Supporting detail, data source or example that isn't on the slide.
- (optional) A story, analogy or question for the audience.
Transition: One line that leads into the next slide's idea.
[~45 sec]
```

**How to write them:**
- Write in a spoken voice the presenter can read aloud: short sentences, first person plural ("we"), no slide-text repetition. The audience can already read the slide, so the notes add to it rather than echo it.
- Put anything you removed from the slide while enforcing the rules in section 2 (extra bullets, extra items, detailed numbers, caveats) into that slide's notes, so nothing the user gave you is lost.
- When the speaker would need a fact the brief doesn't give (a founder's background, what new funding is for), write a bracketed placeholder such as `[add: what the Series B funds]` instead of inventing it.
- For stat slides, give the source and what the number means in practice. For quote slides, say who the person is and why the quote matters. For process slides, give one sentence per step.
- Make the transitions chain the deck into a story. Read them in order: they should sound like one continuous talk.
- Give a time estimate per slide and a total at the end, so the user can check it against their slot.

**Where the notes go, by format:**
- **Slides artifact / PowerPoint / Google Slides:** in each slide's native speaker-notes field.
- **HTML slides:** in an `<aside class="notes">` after each slide, hidden by default (`.notes{display:none}`) and shown by a presenter toggle (for example the `N` key adds a class to `<body>` that reveals the notes under each slide). Make it printable too, in case the presenter works from paper.
- **Any other format, or no notes field:** deliver the notes as a separate document or section titled "Speaker notes", numbered to match the slides.

---

## 9. Quality checklist (run before delivering)

- [ ] Each slide has exactly one idea, and its headline says it in 6 words or fewer.
- [ ] Every group has 1, 2, 3 or 5 items (lists only for agenda/TOC, 8 or fewer).
- [ ] Items within a group share the same structure and length.
- [ ] No text block is longer than about 40 words. Nothing is shrunk below the body size to make it fit.
- [ ] Margins are respected. Only images bleed.
- [ ] About 40–50% of each slide is whitespace, with one dominant visual.
- [ ] Brand colours, fonts and logo come from the user. If defaults were used, the reply says so and lists what to send.
- [ ] The accent covers about 10% of content slides or less. Full-colour panels appear only on the cover, section openers and closing slide.
- [ ] Consecutive slides vary in pattern and background.
- [ ] Every slide has one dominant visual, and all imagery follows one art direction (style sentence, crop and treatment).
- [ ] The user was asked for their own images. No generated image is presented as real. Any placeholders are labelled with what belongs there.
- [ ] The reply ends with an image list of placeholders and images to replace.
- [ ] Text contrast meets WCAG AA (body ≥ 4.5:1) on every background.
- [ ] Every slide has speaker notes (key message, talking points, transition, time). Content cut from the slides appears in the notes, gaps are marked `[add: …]`, and the total time is stated.