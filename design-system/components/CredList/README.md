# CredList

A plain two-column list of smaller credentials and training: courses, CME credit, conference hours. No icons, no dates column.

## Markup
`div.card > ul.cred-list.body-6` of `li`. Two CSS columns with an `s-600` gap; one column under 768px. Items never break across columns.

## Rules
- One line per item: what, who issued it, and when if it matters ("UpToDate CME, AMA PRA Category 1 Credit, Oct 2025").
- Certificates with an image go in a MediaItem grid instead (`.cert-grid`).
