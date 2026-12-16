# Button

Buttons carry one action each; the red primary button is the single focal action of a view.

| Variant | Class | Use |
| --- | --- | --- |
| Primary | `sg-btn sg-btn--primary` | The one main action: "Book a demo", "Contact sales". `accent-fill` (#D22A45), white Barlow SemiBold 16px. |
| Dark | `sg-btn sg-btn--dark` | Secondary action on light grounds; the "Learn more" button from the creatives. Inverts to white on dark themes. |
| Outline | `sg-btn sg-btn--outline` | Tertiary actions, downloads. |
| Text | `sg-btn sg-btn--text` | Inline "read more" links, with an arrow; Calm Red text. |
| Small | add `sg-btn--sm` | Header and dense areas. |

- One primary button per view; never two red buttons side by side.
- Labels: verb first, 1–3 words, sentence case ("Book a demo", not "BOOK A DEMO" or "Click here").
- The primary fill is `accent-fill` (#D22A45), not Signifi Red: white measures 5.05:1 on it (4.48:1 on Signifi Red, which fails AA for button labels), so 16px and small 14px labels pass. Hover is `accent-hover` (7.25:1).
- Web: `radius-sm` corners. In print and slides use square corners (`border-radius: 0`).
- Consumer provides: the element (`<a>` or `<button>`) and label.
- On red: inside the hero panel or an `sg-on-red` container, use Dark (shows white), Outline or Text (both white). The focus ring is white.
