# Role

One position in the Experience list: date column on the left (mono date, optional "Current" badge), title, organisation and bullets on the right.

## Markup
`ol.roles > li.card.role` with `div.role-date` (`span.caption-5.mono`, optional `span.badge`) and a body (`h2.title-1`, `p.body-6.role-org`, `ul.bullets.body-6`). Date column is 200px, 160px under 960px, stacked under 768px.

## Rules
- Dates as "Apr 2025 – present" with an en dash and spaces.
- Bullets start with a verb, one line of substance each, no full stop needed but keep it consistent within a role.
- Bullet dots are `border-strong`, never the accent.
