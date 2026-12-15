# Brochures

The **HD Locker presentation brochure** is the reference layout. It runs four 1920 × 1080 landscape panels, read as two spreads. Build product brochures on the same rhythm.

## The four-panel rhythm

1. **Cover**: left third is a **Calm Red gradient panel** (`gradient-calm-red`) with the white logo + tag line, the product promise in `slide-h3` white (*"Device Management Reimagined"*), and a 3-line intro in `slide-body` white. The right two-thirds are a full-bleed **in-use photo** (a worker at the unit in a warehouse).
2. **Proof**: white panel with a `slide-h3` headline (*"More devices per dollar. More devices per square foot."*), two **stats** in DIN (*96* Devices · *7 sq. ft.* Floor Area; the printed brochure still shows 6 and needs correcting to 7), and three product views on a grey floor. Beside it, a full-bleed hero environment shot.
3. **Value story**: a `slide-h3` statement (*"We didn't just improve device management. We changed its economics."*), a second headline (*"More capacity. Lower costs. Greater intelligence."*), and three mid-dot bullets in `slide-small`. Paired with a real-installation photo.
4. **Benefits**: a white panel with six features in a 3-column grid (two rows of 3). The current HD Locker brochure has eight and is to be revised to six. Titles are `slide-h4`-style DIN (two lines), descriptions `slide-small`. Use generous row spacing (`space-7`).

## Logo in the page template

Every brochure page or panel carries the Signifi logo as part of its template. Get the file as the README's Logo section says: the SVGs in Assets → Logos (preferred for print; on dark covers and closing pages, `signifi-logo-tagline-reversed-web.svg` from signifi.com works too), or the public files at https://media.signifi.com/app/uploads/2024/07/Creation-sans-titre-5.png and https://media.signifi.com/app/uploads/2020/06/grid-branding-setup-09-1024x1024.webp.

| Page | Logo version | Position and size |
| --- | --- | --- |
| Cover panel | With tag line, all white on the Calm Red panel | Upper part of the panel, about 360px wide on a 1920 × 1080 panel (as in HD Locker) |
| Inside pages | Wordmark only: black on white, reversed on dark or photo pages | One fixed corner on every page (bottom-right by default), at least 25 mm wide |
| Back page | With tag line, reversed or white for the ground | Centred or top-left, larger than inside pages, with URL and contact below |

- Set it on the master page (InDesign/Illustrator parent page, PowerPoint master, or the shared HTML page frame), so every page gets it in the same place.
- Keep 3 × "I" clear space, and never place it over a busy part of a photo.
- **For agents building a brochure from this file:** fetch the logo first, place it on the template per this table, then build the pages.

## Rules

- **Copy:** one claim per panel; headline in Neue Montreal, everything else in DIN. Bullets start with the gain: *"Higher storage density. More devices. Less floor space."*
- **Photography:** each spread pairs a text panel with one large photo. Show the unit in a real or realistic setting, never a cut-out on white beside text. Keep photos full-bleed, square-cornered and uncaptioned.
- **Red:** the cover panel is the only large red area. Inside pages stay monochrome except a small red mark (the logo's accent, a highlight bar) or a graphic element.
- **Stats:** number in `stat` (DIN Regular), unit at half size beside the number (*7* sq. ft.), label in `stat-label` under it.
- **Print:** CMYK values from the guide. Signifi Red is C6 M96 Y69 K0; Premium Black is C76 M67 Y65 K81 (rich black: use it for large fields, 100K for small text); Warm White is C7 M6 Y8 K0. Keep the logo 25 mm wide or more, and keep 3× "I" clear space.
- **Back page:** Premium Black or Calm Red, reversed or white logo with tag line, URL and contact in DIN.

## Checklist from the HD Locker sample

These are details to tidy up in the HD Locker brochure itself:
- Panel 2 gives the floor area as 6 sq. ft.: correct it to 7 sq. ft.
- Panel 4 has eight features: cut it to six (two rows of 3) and move the rest into the detail layer.
- The brochure's red mark at top-left of panel 2 is cropped. Use the full `signifi-mark-red.svg` with clear space.
- Feature 7 reads "ring hardware…": it should start "Bring hardware…".
- Use one form of the trademark: SignifiVISION™ (not "SignifiVISION™." with a trailing TM-then-period).