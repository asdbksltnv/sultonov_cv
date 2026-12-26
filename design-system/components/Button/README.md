# Button

Buttons start an action: emailing, opening contact details, sharing a post. Every button is the same raised pill; what sets the main action apart is its ink label and orange icon, not a filled background. Use **btn-primary** once per view for the main action (almost always "Email me"); **btn-secondary** for the rest, with a quieter `text-secondary` label.

## Markup the consumer provides
`<a|button class="btn btn-primary">` + optional leading `svg.icon` + a `<span>` label. Add `btn-sm` for the nav's Contact button and the Share button. In the contact panel the same pair is written `btn-inverted` (looks like primary) and `btn-outline-inverted` (looks like secondary).

## Look
- `face` with a 1px `edge` rim and `raise-sm`, radius `r-full`, padding `s-100` × `s-300`. `btn-sm` is `s-75` × `s-200` (`s-100` × `s-200` on touch screens).
- Hover: the shadow grows to `raise`; a secondary label moves to `text-primary`. Pressed: `press-sm`, so it sinks in, and scales to 0.98; under Reduce Motion the scale is off.

## Rules
- Labels are verbs in sentence case, two or three words: "Email me", "Copy address". A page name is fine when the button only goes there: "Contact".
- An icon leads the label for mail (`envelope`) and trails it for navigation (`arrow-right`).
- Never fill a button with orange or ink.
