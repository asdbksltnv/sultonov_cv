# Facts

Five key numbers in one raised card, set large and light. Label above (`caption-2`, `text-secondary`), value below.

## Markup
`dl.facts` of `div > dt.caption-2 + dd.heading-4.mono`. `.facts dd` sets the value's type itself (Geist 300, 3rem, -0.05em; 2.5rem under 768px), so the classes on `dd` do not show.

## Look
- `face`, `edge` and `raise`, radius `r-3xl` (28px under 768px). No lines between the cells: space separates them.
- Five columns, three under 960px, two under 768px.

## Rules
- Only real, checkable figures: GPA, papers, awards, languages, exam result.
- Values are a figure or one short word ("Pass"); anything longer breaks the row.
