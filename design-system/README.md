The visual language of Asadbek Sultonov's personal CV site (asadbeksultonov.com): an orthopedic surgery resident's portfolio of clinical work, research, awards and writing. It is quiet and factual: one pale blue-grey material lit from the top left, large light figures, one orange accent for data and the main action, one typeface. Things you can press are raised out of the page; things that hold content or values are pressed into it. The work should read first; the design stays out of the way.

## Content fundamentals

- **Voice.** First person, plain and specific. Lead with facts that can be checked: a venue, a year, a number. "AAHKS 2026 ePoster, under 15% acceptance", not "award-winning researcher".
- **I / you.** "I" for the CV owner ("I'm happy to talk about orthopedic research, trauma care and collaborative clinical projects."). The reader is rarely addressed; buttons speak for them ("Email me").
- **Casing.** Sentence case everywhere: titles, buttons, nav ("Explore my work", "Contact details"). Keep paper titles exactly as published.
- **Punctuation.** No exclamation marks. Date ranges use an en dash with spaces: "Apr 2025 – present". A middle dot joins related facts: "Central Asian University, Tashkent · GPA 3.81".
- **Numbers.** Real figures only: GPA, paper count, award count, languages. Dates, identifiers and data are Geist Mono (`.mono`) with tabular figures; the large facts figures are light Geist.
- **No emoji, no exclamation, no superlatives.** Medals are words ("1st", "Gold"), not icons.
- **Three languages.** Every page exists in English, Uzbek and Russian. Russian labels are the longest: leave room for them in pills and buttons.

## Visual foundations

### Material
Every surface is the same colour as the page. Depth, not colour or lines, tells parts apart.

- **Raised** (`face` + a 1px `edge` rim + a `raise` shadow) stands out of the page: cards, buttons, the nav pill, the current language, the contact panel. Four heights: `raise-sm` for small controls, `raise` for cards, `raise-lg` for the contact panel, `raise-hi` for hover on cards and tiles that are links.
- **Pressed** (`face-well` + `press` or `press-sm`) is sunk into it: chips, the language switch track, the current nav link, quotes, the contents list in patient guides. No rim.
- The light always comes from the top left: a white shadow up and left, a blue-grey one down and right. Never turn it around or tint it.
- Keep to three levels: a raised card, a well in it, a raised thumb in the well. Do not put a card in a card.
- Leave at least `s-300` between raised parts so their shadows do not run together, and never clip them with `overflow: hidden` on the parent.

### Colour
- The page is `surface-page` with a soft light at the top centre. There are no alternating section bands: space separates sections.
- Text is `text-primary` for headings and copy, `text-secondary` for ledes, descriptions, bullets and labels at rest, `text-tertiary` for dates and separators. All hold at least 4.5:1 on the page and on both faces; the lowest is `text-accent` at 4.6:1 at the darkest point of a pressed face.
- Orange is the only hue. `mark-accent` marks data and the main action (bars, meter fill, proof dots, the icon in the main button), `text-accent` colours links, award places, badge labels and the nav's Contact button, `surface-accent-subtle` fills badges. Never use orange for large fills or buttons.
- `mark-accent` is 2.4:1 on the page, so it never carries meaning alone: a label, a value or a position says the same thing.
- Solid ink (`action-primary`) is only for the skip link and chart tooltips; `overlay` is the one dark surface, behind the lightbox.
- Light theme only, whatever the reader's system setting (`color-scheme: light`).

### Type
- One family, **Geist** (300, 400, 500, 600), for everything; **Geist Mono** (400, 500) only for dates, DOIs, axis labels and data. Both load from Google Fonts.
- Named styles: `heading-1`…`heading-4` (400, tight negative tracking), `heading-5`, `heading-6` and `title-1`…`title-5` (500), `body-1`…`body-7` (`body-3` is the default; `body-7` is the 18px lede), `button-md`/`button-sm`, `caption-1`…`caption-5`. Apply the style as a class: `<h2 class="heading-3">`.
- The bigger the type, the lighter it is. The facts figures sit outside the named styles: Geist 300, 3rem, -0.05em (2.5rem under 768px).
- Page titles: `heading-1` on home and the blog index, `heading-2` on inner pages, in plain `text-primary`. The home title steps down to `heading-2` under 960px; under 768px page titles are `heading-3` and post titles `heading-4`.
- Lines of copy stay under 680px wide.

### Spacing and layout
- Spacing steps `s-25` (2px) through `s-900` (96px). Cards pad `s-300`; grids gap `s-300`; sections pad `s-900` top and bottom (`s-700` on mobile).
- Content width `container` (1200px) plus `gutter` (32px, 16px under 768px).
- The hero is one left-aligned column. Project cards split 6:5, about and bento 7:5; other grids use equal 2, 3, 4 or 5 columns. About and project cards collapse to one column under 960px, most others under 768px. The nav folds into the menu at 1200px and below.

### Shape
- Radii: every button and pill (nav, chips, badges, the language switch, meters) `r-full`; media tiles `r-xl`; cards `r-2xl`; large cards, the facts card and the contact panel `r-3xl`; post covers and tooltips `r-lg`.
- Nested corners follow outer radius minus gap: a 24px card with 8px inset gives a 16px inner radius.
- Lists inside cards divide with a 2px groove, dark above and light below, drawn as its own element (`.divided`), never a one-sided border.

### Motion
- One easing, `cubic-bezier(0.22, 1, 0.36, 1)`; 300ms for colour and shadow, 500ms for movement, 700ms for scroll reveals.
- Sections fade up 32px as they enter; buttons press to 0.98 and tiles to 0.99; arrows nudge 4px on hover; photos zoom to 1.02–1.03.
- Under Reduce Motion: opacity only, no movement, no skeleton pulse.

### States
- Hover raises a part further (`raise-sm` → `raise`, `raise` → `raise-hi`) and lifts quiet text from secondary to primary. The surface colour does not change. Links without a surface (footer, back link) get a `surface-subtle` pill.
- Pressing a part sinks it: buttons to `press-sm`, cards and tiles to `press`.
- Current item: a pressed link in the nav; a raised thumb in the language switch.
- Focus: a 2px solid `focus-ring` outline with a 2px offset on every focusable element (4.6:1 on the page, at least 4.2:1 on any surface).
- When the reader asks for more contrast (`prefers-contrast: more`), `edge` becomes a solid `#6b7485`, secondary and tertiary text turn to ink, and wells get an outline.
- In print the shadows and faces go.

### Imagery
- Real photographs from clinical work, conferences and graduation. Gallery tiles are 4:3, post covers 16:10 (4:3 on the featured post). The hero portrait is a background-free cut-out in a round recessed well with a raised ring, up to 400px wide (200px on phones).
- Certificates are documents: show the whole page on white with `object-fit: contain`, never cropped.
- Photos open in the lightbox with a caption that names the event and place.

## Iconography

- The site's own twelve-icon sprite (Phosphor Regular shapes, 256-unit grid, filled paths): `envelope`, `arrow-right`, `arrow-left`, `arrow-up`, `arrow-up-right`, `x`, `copy`, `article`, `map-pin`, and on the blog `share`, `eye` and `calendar`. They are in **Icons**.
- Draw them inline (`<svg class="icon">`) so they take `currentColor`; `.icon` is 1.25em, `.icon-sm` 1em. The files in Icons are inked `gray-870` for display only.
- Icons sit beside a label, never alone, except the lightbox close button (which has an `aria-label`).
- `arrow-up-right` marks external links; `arrow-right` marks a page you will move to.
- The icon in the main button is `mark-accent`; elsewhere icons take the text colour.

## Logo

- The mark is a serif capital A whose right leg is a knee joint, in bone white on black, with the line "ORTHOPAEDIC SURGEON" in the lockup. Files are in **Logos**.
- In the nav the mark sits in a 32px circle on `gray-1000`. Always keep its black ground; never recolour or redraw it.

## Using this system

- Load `design-system/tokens.css` (colour, gradient, shadow, spacing, radius, layout tokens and the type classes), then `design-system/components/bundle.css` (Google Fonts import and every component's classes). There is no script bundle: components are plain HTML with the class names each component's guide lists.
- Name tokens, never raw hex: `color: var(--text-secondary)`, `padding: var(--s-300)`, `border-radius: var(--r-2xl)`. A raised part always takes all three: `background: var(--face)`, `border: 1px solid var(--edge)`, `box-shadow: var(--raise)`.
- Images in components come from the Photos and Logos groups.
- The live site is the source of truth: `css/style.css` for tokens and components. When it changes, change `tokens.json`, `tokens.css` and `bundle.css` with them.
- `bundle.css` also carries the patient-guide classes (`.guide-…`) so that it matches the live stylesheet; they do not have component guides yet.
