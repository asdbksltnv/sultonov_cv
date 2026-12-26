# PostBody

The text of a blog post in the 720px reading column: `body-7` paragraphs in `text-secondary`, `text-primary` subheads and bold, a quote block, photos that open in the lightbox, two-up galleries and bullet lists.

## Markup
`div.post-body.container-narrow.body-7` holding `p`, `h2.heading-5`, `blockquote` (a pressed well: `face-well` with `press`, radius `r-2xl`), `ul.bullets`, `figure.post-figure > button.post-photo > img` + `figcaption.caption-2`, and `div.post-gallery` of two figures (3:4 crops). Video goes in `figure.post-figure > video`.

## Rules
- Paragraphs carry the facts: names, places, numbers, the session or abstract number.
- Portrait photos stay within 80% of the screen height instead of filling the column.
- Every photo has a caption naming who, what and where.
