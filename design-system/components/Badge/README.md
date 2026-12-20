# Badge

A one- or two-word type label above a card title: "Published paper", "ePoster", "Current". `text-accent` on `surface-accent-subtle`, `caption-3`, pill radius.

## Markup
`<span class="badge">`; `badge badge-muted` for a neutral label. Usually inside a **meta row** (`div.meta-row`) with a `caption-1` secondary label, a `·` separator (`span.sep`, `aria-hidden`) and a `caption-5 mono` date.

## Rules
- At most one badge per card. It names the kind of thing, never a score.
