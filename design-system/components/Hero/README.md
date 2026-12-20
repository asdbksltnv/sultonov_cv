# Hero

The home page opener: a gradient `heading-1` title, a `body-7` lede that starts with the name in bold, one primary button, and a proof list of three highlights with gold dots. The portrait sits right in a 4:5 frame with a blurred location caption.

## Markup
`section.hero > .container > .hero-grid` with the text column (`h1.heading-1.hero-title`, `p.body-7.hero-sub` with `<strong>`, `.hero-actions`, `ul.hero-proof.caption-1`) and `figure.portrait` (`img`, `figcaption.caption-1` with `map-pin`). Inner pages use `section.page-hero` with a `heading-2` title and no portrait.

## Rules
- Title: role and place, short enough for two lines ("Orthopedic resident at AMUH").
- Proof items are facts with a number or a venue, no adjectives ("Q1 systematic review, 2026").
- The gradient is only for page titles. Print turns it to solid black.
