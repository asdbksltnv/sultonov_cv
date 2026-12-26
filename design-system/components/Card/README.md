# Card

The base container: a raised `face` with a 1px `edge` rim and the `raise` shadow, radius `r-2xl`, padding `s-300`. `card-lg` (padding `s-400`, radius `r-3xl`) holds the one featured item in a group; under 768px it takes the normal card's padding and radius.

## Markup
`<div|article|li class="card">`. Cards sit straight on `surface-page`, with at least `s-300` between them so their shadows do not run together.

## Rules
- Raised means it stands out of the page. Content that is held or typed into sits in a pressed well (`face-well` with `press`) instead, and a well can sit inside a card.
- Never put a raised card inside another card. Only small controls (buttons, thumbs) are raised on top of a card.
- A card that is a link grows its shadow to `raise-hi` on hover and sinks to `press` while pressed. A card that is not a link has no hover.
- No coloured side borders. Lists inside a card divide with `.divided`: a 2px groove, dark above and light below, drawn as its own element.
