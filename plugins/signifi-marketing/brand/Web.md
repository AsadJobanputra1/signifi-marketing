# Web (signifi.com)

The website takes the same system to the screen: white space, monochrome blocks, one red action, Neue Montreal headlines over DIN text. Use `tokens.css`, the `web-*` type classes and `components/bundle.css`.

## Setup

```html
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components/bundle.css">
<!-- Neue Montreal / DIN 2014 stay primary; until licensed webfonts are added, the stacks fall back to Inter Tight / Barlow. Office-only fonts (Aptos, Bahnschrift, Grandview) are in the stacks for local use, not as webfonts. -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500&family=Barlow:wght@300;400;600&display=swap">
<html data-theme="light"> <!-- or "dark" for Premium Black sections -->
```

Dark sections: put `data-theme="dark"` on the section element. Semantic tokens (`--surface`, `--ink`, `--accent`…) switch automatically, and `components/bundle.css` paints the section's `surface` and `ink`, so load both stylesheets.

## Grid and spacing

- Max content width **1280px**; 12 columns; gutter `space-5` (24px); side padding `space-6` (40px) on desktop, `space-4` under 720px.
- Section padding `space-8` (96px) desktop, `space-7` (64px) mobile.
- Alternate section grounds: `surface` → `surface-alt` (Warm White) → a dark `data-theme="dark"` band. Never two red bands.

## Page patterns

- **Header:** wordmark-only logo at 120px wide, nav in `label` style, one primary Button ("Book a demo"). It's white, and gets a `line` bottom rule on scroll.
- **Hero:** two options. (a) Calm Red gradient panel (left 5 columns) + full-bleed product-in-use photo, mirroring the brochure cover. (b) Gradient Mood band with a product render on the right third and `web-display` headline on the left.
- **Proof row:** 2 or 3 StatBlocks.
- **Benefits:** FeatureGrid (3 columns, 2 on tablet, 1 on mobile).
- **Product cards:** ProductCard on `surface-alt`.
- **Social proof:** client name in `web-h3`, quote in `web-h2` Neue Montreal Regular. No stars or emoji.
- **CTA band:** Premium Black, `web-h1` statement, primary Button.
- **Footer:** Premium Black, logo with tag line (reversed), links in `web-small` / `ink-muted`.

## Interaction

- Primary action: `accent-fill` → `accent-hover` on hover. Only one primary Button per view.
- Links: `accent-text`, underline on hover.
- Focus ring: 2px `accent-text` outline with a 2px offset (white on red). Visible on every interactive element.
- Motion: short and functional (150–250ms ease-out fades and slides). No parallax on product renders.

## Accessibility

- Body text is `ink` on `surface` / `surface-alt`. Never set body text in `signifi-red` or `gray-600`.
- Text over photos needs a solid panel or the darker half of a gradient behind it.
- Alt text on renders names the product and what it shows ("HD Locker, 96-device unit, front view").
