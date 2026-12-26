# PageLink

A card that links to one section page, used in the home page's "Explore my work" grid: title, one-line description, and an arrow that nudges right on hover while the card's shadow grows to `raise-hi`. Pressed, the card sinks to `press`.

## Markup
`<ul class="page-links">` of `<li><a class="card page-link">` with `h3.title-1`, `span.body-6`, trailing `arrow-right` icon. The projects card spans the row with `page-link-wide` + `page-link-feature` and a preview image.

## Rules
- Description: one sentence, no full stop needed beyond one, written as what the reader will find ("Publications, conference presentations and applied AI projects.").
- Three columns at desktop, two under 960px, one under 600px.
