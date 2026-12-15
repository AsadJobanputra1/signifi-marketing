# StatBlock

A big number with its unit and label, laid out as on the HD Locker brochure ("96 Devices · 7 sq. ft. Floor Area"). The printed brochure still shows 6 sq. ft. and needs correcting to 7.

```html
<div class="sg-stats">
  <div class="sg-stat"><span class="sg-stat__value">7<span class="sg-stat__unit">sq. ft.</span></span><span class="sg-stat__label">Floor Area</span></div>
</div>
```

- Numbers are always DIN 2014 Regular, never Neue Montreal.
- Units sit beside the number at about half size; labels go under it in Title Case, 1–3 words.
- 1, 2 or 3 stats per row (one when a single number is the point). Every number must be real and sourced (the consumer provides it). The third stat in the preview is a placeholder and is labelled as one.
- On slides scale to `stat` (64px) + `stat-label`; spacing between stats `space-8`.
