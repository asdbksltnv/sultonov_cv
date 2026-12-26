# PostHeader

The top of a blog post, in the 720px reading column: back link, date (and view count), a light `heading-2` title, lede, and a small Share button with a live status line.

## Markup
`header.post-header.container-narrow` with `a.back-link.caption-1`, `p.post-meta.caption-1` (`<time>` + hidden `span.views`), `h1.heading-2.hero-title.post-title`, `p.body-7.hero-sub`, `div.post-actions` (`button.btn.btn-secondary.btn-sm[data-share]` with the `share` icon + `p.caption-1.share-status[role=status]`). The hero photo follows in `figure.post-hero-media`.

## Rules
- The lede is one sentence of what happened, with the specific detail: "My oral presentation on 64 pediatric supine mini PCNL cases …".
- Status messages are short sentences: "Link copied."
