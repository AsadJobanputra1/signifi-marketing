# Slide styles

Presenters differ: some lead with photos, some with numbers, some say as little as possible. A style is a named preset that picks, for each layout in `LAYOUTS.md`, the variant to use by default, plus a few density limits. A brief picks one style (and one structure from `STRUCTURES.md`); the outline can still name a different variant for a single slide.

Styles only choose among the variants in `LAYOUTS.md`. They never add colors, fonts, sizes or layouts. The limits below sit inside Composition.md (one idea per view, 6-word headlines, 40-word blocks, groups of 1/2/3/5); where a style is stricter, the style wins.

## The four styles

| Style | In one line | Suits |
| --- | --- | --- |
| `standard` | The reference Airline deck: dark numbered openers, numbers on rules, real photos beside the claims | The default. Sales reps presenting live to an operations audience |
| `photo-led` | Every slide carries a real setting; the words sit beside it | First meetings and site-walk follow-ups, where the audience must picture the locker in their own building |
| `data-led` | Numbers and sources first; tables and bars over pictures | Finance, procurement and IT reviewers; business cases; decks read without a presenter |
| `minimal` | The fewest words: one line per slide, white space, no decoration | Executives and sponsors; short slots; decks forwarded upward |

## Layout → default variant

| Layout | `standard` | `photo-led` | `data-led` | `minimal` |
| --- | --- | --- | --- | --- |
| `cover` | `default` | `default` | `dark` | `light` |
| `agenda` | `default` | `default` | `default` | (skip) |
| `section-opener` | `numbered` | `photo` | `minimal` | `minimal` |
| `statement` | `default` | `default` | `default` | `pattern` |
| `quote` | `default` | `default` | `default` | `default` |
| `stat-trio` | `default` | `photo` | `stacked` | `default` |
| `stat-hero` | `default` | `default` | `default` | `default` |
| `feature-3` | `default` | `rows` | `default` | `default` |
| `feature-6` | `default` | `default` | `default` | (use `feature-3`) |
| `compare-2` | `bars` | `default` | `bars` | `default` |
| `process-3` | `default` | `default` | `default` | `default` |
| `timeline-5` | `default` | `default` | `default` | `default` |
| `product` | `default` | `default` | `default` | `default` |
| `photo-split` | `default` | `default` | `right` | `default` |
| `case-study` | `default` | `default` | `default` | `default` |
| `table` | `qa` | `qa` | `default` | `default`: one main-deck table where the structure needs it (the `pilot-proposal` scorecard, the `business-case` assumptions), 5 rows or fewer; any other table goes to the appendix |
| `logo-strip` | `default` | `default` | `default` | `default` |
| `closing` | `default` | `default` | `dark` | `dark` |
| Heading block | `hd-eyebrow` | `hd-eyebrow` | `hd-number` | `hd-plain` |

The appendix divider is `section-opener/default` in every style.

No style defaults a content layout to a dark variant. The dark content variants (`quote/pair`, `stat-hero/dark`, `statement/dark`) are an occasional emphasis the outline picks for a single slide, within Composition §5: never two in a row, and never next to a dark or red cover, opener or closing.

## Density

| Limit | `standard` | `photo-led` | `data-led` | `minimal` |
| --- | --- | --- | --- | --- |
| Words per slide, headline included (notes excluded) | 50 | 35 | 70 (tables and sources included) | 20 (the one main-deck table excepted) |
| Images per slide | 0–1 | 1 on every content slide | 0–1; a chart counts as the image | 0–1, only when the image is the point |
| Stats per slide | up to 3 | up to 3 | up to 3, each with its source on the slide | 1 (`stat-hero`) |
| Body text | `slide-body`, 2 lines a block | one line a block | `slide-body` or `slide-small` | none beyond one supporting line |
| Main-deck length (see STRUCTURES.md) | as the structure | as the structure | as the structure, more in the appendix | the low end of the range |

Everything cut to meet these limits moves to the speaker notes or the appendix (Composition §7).
