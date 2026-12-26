# ContactPanel

The closing block of a page: an invitation to get in touch. The most raised surface on the site, in the same pale material as the cards: `face`, `edge`, the deep `raise-lg` shadow, radius `r-3xl`.

## Markup
`div.contact-panel` with `h2.heading-3`, `p.body-7`, `div.contact-actions` (`btn-inverted` + `btn-outline-inverted`, which look like the primary and secondary buttons). The contact page adds `p.contact-address` and a `p.contact-status` for copy feedback; `is-error` turns that line `text-accent`.

## Rules
- One per page, at the end, before the footer.
- Title states what you are open to; lede says what to write about.
- Text uses `text-on-feature` and `text-on-feature-subtle`, which are the normal ink and secondary text.
- Padding `s-800` × `s-700`; under 768px `s-500` × `s-300` with radius `r-2xl`, and the buttons share the row.
