# Chip

A neutral tag for interests and skills: a small pressed pill, `face-well` with `press-sm`, `caption-1` in `text-secondary`, padding 6px × 14px.

## Markup
`<ul class="chip-row">` of `<li class="chip">`. As links (project tags), use `<a class="chip chip-link">`: the pill is raised instead (`face`, `raise-sm`), its shadow grows to `raise` on hover and it sinks to `press-sm` while pressed.

## Rules
- Pressed means it is only a label; raised means it can be pressed. Never make a plain tag raised.
- Nouns in sentence case: "Arthroplasty", "Data visualization". No icons, no counts.
