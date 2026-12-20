# ProjectCard

One thing you built, on the Projects page: a large card with the preview image on the left (6:5 split) and the pitch on the right: meta row, name, one-line subtitle, description, an "Open the app" button, quick links as chips, and a credit line.

## Markup
`article.card.card-lg.project` with `a.project-media > img` (`tabindex="-1"`, `aria-hidden`: the button is the real link) and `div.project-body` (`div.meta-row`, `h2.heading-6`, `p.body-5.project-sub`, `p.body-6.desc`, `div.project-actions` with `btn-primary`, `p.caption-2.project-label`, `ul.chip-row` of `a.chip.chip-link`, `p.caption-2.text-tertiary.project-credit`). Stacks under 960px.

## Rules
- Keep the project's own name in its own language ("3D Anatomiya Laboratoriyasi"); the subtitle says who it is for.
- External links use `arrow-up-right` and a visually hidden "(opens in a new tab)".
- Credit data sources and licences in the last line.
