# Button

Buttons start an action: emailing, opening contact details, sharing a post. Use **btn-primary** once per view for the main action (almost always "Email me"); **btn-secondary** for the rest. On the dark contact panel use **btn-inverted** and **btn-outline-inverted** instead.

## Markup the consumer provides
`<a|button class="btn btn-primary">` + optional leading `svg.icon` + a `<span>` label. Add `btn-sm` for the nav CTA.

## Rules
- Labels are verbs in sentence case, two or three words: "Email me", "Contact details", "Copy link".
- An icon leads the label for mail (`envelope`) and trails it for navigation (`arrow-right`).
- Pressed state scales to 0.98; under Reduce Motion the scale is off.
- Radius `r-lg`, padding `s-75` × `s-100` (`s-100` × `s-200` on touch screens).
