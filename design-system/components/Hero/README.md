# Hero

The home page opener, left-aligned in one column: a small portrait in a raised frame with the workplace beside it, a light `heading-1` title, a `body-7` lede that starts with the name in bold, one main button, and a proof list of three highlights with orange dots. The facts card follows below.

## Markup
`section.hero > .container > div` (`figure.portrait` holding `span.portrait-frame > img` and `figcaption.caption-1` with a `map-pin`; `h1.heading-1.hero-title`; `p.body-7.hero-sub` with `<strong>`; `.hero-actions`; `ul.hero-proof.caption-1`), then `dl.facts` (see Facts). Inner pages use PageHero, with no portrait.

## Look
- Portrait 104 × 120 (84 × 96 under 768px), radius 20px inside a 28px frame with an 8px gap: `face`, `edge` and `raise`.
- Title and lede stay under 680px wide. The title steps down to `heading-2` under 960px, then `heading-3` under 768px.

## Rules
- Title: role and place, short enough for two lines ("Orthopedic resident at AMUH"). Plain `text-primary`, no colour effect.
- Proof items are facts with a number or a venue, no adjectives ("Q1 systematic review, 2026").
