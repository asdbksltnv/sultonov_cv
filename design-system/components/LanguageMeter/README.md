# LanguageMeter

Language level as five pills: filled `mark-accent` with a soft `glow`, empty `mark-track` pressed into the card, with the level in words beside it.

## Markup
`ul.lang-list.divided > li` with `span.body-5` (language), `span.meter[data-level="1-5"][role="img"][aria-label="Advanced, 4 of 5"]` holding five `<i>`, and `span.caption-2.lang-level`.

## Rules
- Always print the level word (Native, Advanced, Basic): the pills alone are decoration.
