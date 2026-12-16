# Slide layouts

The catalogue of Signifi slide layouts. This is the one place slide types are defined: briefs, outlines, copy, `deck.css` and the samples all use the IDs below.

## How IDs work

- A layout is named `<id>` or `<id>/<variant>`, for example `stat-trio` or `section-opener/red`. `<id>` alone means the `default` variant (for `section-opener`, the dark `default`).
- The same string appears everywhere:
  - in `brief.md` and `outline.md`: `03 · stat-trio/photo · "More devices per dollar…"`;
  - on the slide: `<section id="<slide-id>" class="slide l-<id> v-<variant>" data-layout="<id>" data-variant="<variant>">`;
  - in the sample file: `layouts/<id>--<variant>.html`.
- The slide's own `id` (`cover`, `ramp-morning`) names that slide in the deck. The layout ID names its pattern. Two slides can share a layout.
- Grounds are classes on the section or on a panel inside it: `g-alt` (Warm White), `g-dark` (Premium Black; always with `data-theme="dark"` on the same element, so the text tokens take `tokens.css`'s dark values), `g-red` (Calm Red gradient), `g-mood` (Gradient Mood). No class means Pure White.
- Every slide ends with `<aside class="notes">` (speaker notes; see Composition §7).
- Load order: `../tokens.css`, `../components/bundle.css`, `deck.css`. Type classes (`slide-h1` … `slide-small`, `stat-label`) come from `tokens.css`. Big numbers take the slide tokens `--text-slide-stat`, `--text-slide-stat-sm`, `--text-slide-stat-hero` and `--text-slide-number`, which `deck.css` applies per layout (named in the table below); the `stat` class is the print and web size, not a slide size.

To add a layout or variant: add a row here, its `.l-<id>` / `.v-<variant>` rules to `deck.css`, and a sample in `layouts/`. Then render it at 1920×1080 and check it (below).

## Layouts

Group is the count of items the layout holds (Composition §2). Type styles name the `tokens.css` classes. "Ref" is the slide in the reference Airline deck (`knowledge/product-lines/hd-locker/reference-work/airline-deck/project/slides/`) that shows the pattern.

| ID | Variants | Purpose | Group | Ground | Slots | Ref |
| --- | --- | --- | --- | --- | --- | --- |
| `cover` | `default` · `dark` · `light` | Opens the deck: product, audience, promise | 1 | `default`: Calm Red panel (left 880px) + full-bleed photo. `dark`: Premium Black + quarter-circle photo. `light`: white + render on Gradient Mood | logo with tag line, top-left; eyebrow (product · audience); title `slide-h1`; intro `slide-body`, 15 words or fewer; date `slide-small` | `cover` |
| `agenda` | `default` | Shows the deck's sections | list, 8 or fewer | white + tall photo on the right (560px) | headline `slide-h2`; single-line rows `slide-h4` with Barlow numbers; the current section gets the red rule | — |
| `section-opener` | `default` · `numbered` · `red` · `photo` · `minimal` | Starts a section or the appendix | 1 | `default`: Premium Black + graphic element. `numbered`: Premium Black + red edge bar. `red`: Calm Red. `photo`: white + quarter-circle photo. `minimal`: white | eyebrow (section name); title `slide-h2`; optional one line `slide-body`; `numbered` and `red`: section number `--text-slide-number` (`ink-subtle`, white on red) | `appendix` (default), `impact` and `frontline` (numbered) |
| `statement` | `default` · `dark` · `pattern` | One sentence the audience should remember | 1 | `default`: white + quarter-circle photo top-right. `dark`: Premium Black, no image. `pattern`: white + Warm White pattern patch | eyebrow; statement `slide-h2` (`dark`: `slide-h1`); one sentence `slide-body`, 25 words or fewer | `iceberg` (dark) |
| `quote` | `default` · `pair` | A customer's words as proof | 1 or 2 | `default`: Warm White + photo right (640px). `pair`: Premium Black + photo right (820px) | `default`: eyebrow; quote `slide-h3`, 4 lines or fewer; who `slide-small` caps. `pair`: headline `slide-h2`; two quotes `slide-h4` (regular) + who | `ramp-morning`, `frontline` (pair) |
| `stat-trio` | `default` · `photo` · `stacked` | Three numbers that make the case | 3 | `default`: white. `photo`: Warm White + photo strip on top (320px). `stacked`: white + photo left (820px) | eyebrow; headline `slide-h2` (`photo`: `slide-h3`); per stat: label `slide-small` caps, number `--text-slide-stat` (`stacked`: `--text-slide-stat-sm`) with unit at half size, label `stat-label`, note `slide-small` (2 lines); the key stat takes the red rule | `drivers` (default), `proof` (photo), `tco-payback` (stacked) |
| `stat-hero` | `default` · `dark` | One number that is the point | 1 | `default`: Warm White, number bottom-right. `dark`: Premium Black + graphic element, number bottom-left | eyebrow; headline `slide-h2`; body `slide-body`; number `--text-slide-stat-hero` with unit; label `stat-label` or `slide-h4`; source and caveat `slide-small` | `cost` (dark) |
| `feature-3` | `default` · `rows` | Three pillars, benefits or capabilities | 3 | `default`: white, three columns. `rows`: Warm White, stacked title left + three rows right | eyebrow; headline `slide-h2`; per item: title `slide-h4` (2–4 words, two lines), body `slide-small` (one sentence); `rows`: a 200px product thumbnail per row | `enterprise` (default), `impact` (rows) |
| `feature-6` | `default` | The full benefit set, two rows of three | 6 (2 × 3) | white | headline `slide-h3`; per item: title `slide-h4`, body `slide-small` | Brochure panel 4 |
| `compare-2` | `default` · `bars` | Before and after, or people and business | 2 | `default`: white, two columns. `bars`: Warm White, horizontal bars | eyebrow; headline `slide-h2`; `default`: per column label `slide-small` caps, title `slide-h3`, body `slide-body`; `bars`: row label `slide-body`, bar + value `slide-h4`, the "after" bar red; source `slide-small` | `ramp-morning` (default), `proof` (bars) |
| `process-3` | `default` | How it works, or the steps to a decision | 3 | white | eyebrow; headline `slide-h2`; per step: number Barlow Light (`slide-h2` size), title `slide-h4`, body `slide-small`; arrows between steps | `workflow-alt`, `offer` |
| `timeline-5` | `default` | Milestones: a pilot plan or rollout | 5 | Warm White | eyebrow; headline `slide-h3`; per milestone: date `slide-small` bold, title `slide-h4`, note `slide-small` (1–2 lines); the current milestone's dot is red | — |
| `product` | `default` | One product, its render and three facts | 1 | Gradient Mood | eyebrow; name `slide-h2`; up to 3 spec lines `slide-small` (text stays in the top 60%); render on the right thirds line | Brochure panel 2 |
| `photo-split` | `default` · `right` | A claim beside a real setting | 1 (2–3 rows) | `default`: white, photo left (820px). `right`: Warm White, photo right | eyebrow; headline `slide-h2`; 2–3 rows: title `slide-h4`, body `slide-body` | `offer` |
| `case-study` | `default` | One customer: challenge, solution, result | 1 | Warm White, photo left (820px) | customer logo (280 × 72); eyebrow "Case study · Customer"; headline `slide-h2`; three rows: label `slide-small` caps + body `slide-small`, 30 words or fewer each | `lowes`, `southwest` |
| `table` | `default` · `qa` | Assumptions, specs, or objections and answers | rows, 5 or fewer | `default`: white. `qa`: Warm White | eyebrow; headline `slide-h3`; `default`: header `slide-small` caps, cells `slide-body`, source cells `slide-small`, footnote `slide-small`; `qa`: question `slide-h4`, answer `slide-body` | `tco-payback` (assumptions), `faq` (qa) |
| `logo-strip` | `default` | Who already runs it | 5 | white | eyebrow; headline `slide-h2`; one proof line `slide-body`; five equal logo boxes on `surface-alt`, each with a `slide-small` caption | `enterprise-alt` |
| `closing` | `default` · `dark` | The one next step | 1 or 3 | `default`: Calm Red. `dark`: Premium Black, centred | logo with tag line; eyebrow "Next step"; the ask `slide-h1`; one line `slide-body`; `default`: three contact items `slide-h4` | `next` |

Patterns from the reference deck not in this list: the icon cards (`enterprise-alt`) wait for an approved icon set (FeatureGrid README); the iceberg and exploded-product drawings are one-off illustrations, built on `statement/dark` or `product`.

## Heading blocks

Any content layout can take one of three heading blocks in place of its eyebrow + headline. Use one style of heading block across a deck (STYLES.md picks it).

| Class | Markup | Use |
| --- | --- | --- |
| `hd-eyebrow` | `<div class="hd-eyebrow"><p class="eyebrow">Context</p><h2 class="slide-h2">Headline</h2></div>` | The default: a 2–6-word eyebrow above the headline |
| `hd-number` | `<div class="hd-number"><span class="hd-num">03</span><h2 class="slide-h2">Headline</h2></div>` | Numbered steps through a story, or slides inside a numbered section; Barlow Light number, `ink-subtle` |
| `hd-plain` | `<div class="hd-plain"><h2 class="slide-h2">Headline</h2></div>` | Headline only, for the fewest words |

Add `<p class="hd-sub">` inside any of them for a one-line subhead (`slide-body`, `space-6` below). The eyebrow is Calm Red; on `g-dark` it is `ink-muted`, and on a slide that carries its own red accent (`rule-accent`, the current agenda row or timeline dot, the "after" bar, the section bar) it steps back to `ink-muted`, so the slide keeps one red element.

## Furniture and checks

- Footer: `<img class="slide-logo">` bottom-right and `<p class="slide-pageno"></p>` bottom-left (empty, so it numbers itself), on every layout except `cover` and `closing`, which carry the tag-line logo top-left (`.cover-logo`, `.cl-logo`; centred on `closing/dark`). Claude Slides and HTML decks have no master, so this markup goes on every slide. On layouts with a full-height photo, `deck.css` moves the logo or number off the photo. Logo version per ground: README §3; logo widths: `deck.css`, nowhere else.
- `.qcrop qcrop--bl` (or `--tl`, `--tr`) crops a photo to a true quarter circle. `.placeholder` fills an image slot that has no real image yet.
- Content stays inside the 128px margin and above y 920. Render each new or changed slide at 1920×1080 and check: no overflow, nothing under `slide-small`, one red element (red grounds excepted).

Rules on words, groups, space, color rhythm and imagery are in `../Composition.md`; logo, type and color rules in `../README.md`; deck rules in `../Presentations.md`.
