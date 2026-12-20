# PostCard

A blog post in the list. The newest post is **featured**: a large card, image left and text right, a "Latest" badge and a `heading-5` title. The rest sit in a two-column grid: 16:10 cover, date, `title-1` title, a three-line summary and "Read post".

## Markup
`a.post-card.card` (featured: `card-lg post-card-featured`) with `span.post-cover > img` and `span.post-card-body` (`span.post-meta.caption-1` holding an optional `span.badge`, a `<time>` and a hidden `span.views` with the `eye` icon, filled in by script; `h2.post-card-title`; `span.body-6.post-card-summary`; `span.post-card-more.button-sm` with `arrow-right`). Grid: `div.post-grid`; wrap each card in `article.post-card-wrap`.

## Rules
- Dates written out in full: "October 30, 2026".
- Titles say what happened and where: "Field doctor at the Samarkand Marathon".
- The summary clamps at three lines; write it to stand alone at that length.
