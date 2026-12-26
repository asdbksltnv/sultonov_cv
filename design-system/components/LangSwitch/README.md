# LangSwitch

A pressed pill with the site's three languages: English, Uzbek, Russian. The current language is a small raised thumb inside it.

## Markup
`div.lang-switch.caption-3[role="group"][aria-label="Language"]` of `a` elements with `hreflang`, `lang` and the language's own name as `aria-label`; the current one has `aria-current="true"`. `lang-switch-lg` is the larger version inside the mobile menu.

## Look
- Track: `face-well` with `press-sm`, padding 3px, radius `r-full`. Current language: `face` with `raise-sm` and `text-primary`; the others are `text-secondary`.

## Rules
- Two-letter uppercase codes: EN, UZ, RU. Never flags.
- These are links to another page, so the thumb does not slide.
