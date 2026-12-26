# CareerChart

A timeline of roles: one bar per role, orange (`mark-accent`) while ongoing, `mark-muted` once completed, a dashed "Today" line, and the same data as a table behind "View as table".

## Markup
`figure.card.chart` with `div.chart-head` (title `h2.title-2`, `p.body-6`, `ul.chart-legend.caption-2` with `i.key.key-bar` / `key-muted`), `div.chart-plot` (an SVG using `.grid .ax .lbl .bar .bar.done .baseline .now-line .now-lbl`) and `details.chart-table` with the source `table`. On the live site `js/main.js` draws the SVG from the table's `data-start`/`data-end`.

## Rules
- The table is the source of truth and stays in the page (it prints; the chart does not).
- Ongoing vs completed differ in lightness (orange vs light blue-grey), and the legend names them.
- Axis numbers in Geist Mono.
