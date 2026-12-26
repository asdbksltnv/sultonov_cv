# Nav

A floating raised pill fixed 16px from the top: round logo mark and name, page links, the EN/UZ/RU switch and a small "Contact" button with a `text-accent` label. Blurred `surface-nav` over the page, `edge` rim, `raise` shadow.

## Markup
`header.nav > nav.nav-bar[aria-label="Main"]` with `a.brand` (`span.brand-mark > img` of the logo mark on black, `span.brand-name`), `ul.nav-links` (current page `aria-current="page"`), `div.lang-switch.caption-3`, `a.btn.btn-primary.btn-sm.nav-cta`, and `button.nav-toggle` (two spans) for small screens. At 1200px and below the links, the switch and the button fold into `div.nav-panel`, a full-height blurred menu (see MobileMenu).

## Rules
- The current page is the only pressed link (`face-well`, `press-sm`, `text-primary`). Other links are `text-secondary` and only change colour on hover.
- The brand mark always sits on black (`gray-1000`): the artwork has a black ground.
- The Uzbek and Russian menus have one more link, to the patient guides ("Bemorlarga", "Пациентам").
- Russian labels are the longest; check that the pill still fits just above 1200px when a link is added.
