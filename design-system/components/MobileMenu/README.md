# MobileMenu

At 1200px and below the nav pill keeps only the brand and a round raised menu button (pressed in while the menu is open); the button opens a full-height blurred panel with large links, a Contact button and the big language switch. Items fade up one after another.

## Markup
`button.nav-toggle[aria-expanded][aria-controls="navPanel"]` with two `span` lines (they rotate into an X when open) inside the `nav-bar`; `div.nav-panel#navPanel` (add `is-open`) with `ul` of `a` (current page `aria-current="page"`), `a.btn.btn-primary`, `div.lang-switch.lang-switch-lg`. The page sets `body.menu-open` to stop scrolling. Each item's delay comes from `--stagger`.

## Rules
- The button's label switches between "Open menu" and "Close menu".
- Under Reduce Motion the items only fade, without moving.
