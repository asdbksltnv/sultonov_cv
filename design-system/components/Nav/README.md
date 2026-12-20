# Nav

A floating pill fixed 16px from the top: round logo mark and name, page links, the EN/UZ/RU switch and a small primary "Email me". Blurred `surface-nav` over the page.

## Markup
`nav.nav > div.nav-bar` with `a.brand` (`span.brand-mark > img` of the logo mark on black, `span.brand-name.title-4`), `ul.nav-links` (current page `aria-current="page"`), `div.lang-switch.caption-3`, `a.btn.btn-primary.btn-sm.nav-cta`, and `button.nav-toggle` (two spans) for small screens. Under 1140px the links fold into `div.nav-panel`, a full-height blurred menu.

## Rules
- The current page is the only filled link (`surface-hover`).
- The brand mark always sits on black (`gray-1000`): the artwork has a black ground.
