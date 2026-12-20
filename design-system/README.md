The visual language of Asadbek Sultonov's personal CV site (asadbeksultonov.com): an orthopedic surgery resident's portfolio of clinical work, research, awards and writing. It is quiet and factual: warm off-white neutrals, one gold accent for data, one typeface, flat surfaces and hairline borders. The work should read first; the design stays out of the way.

## Content fundamentals

- **Voice.** First person, plain and specific. Lead with facts that can be checked: a venue, a year, a number. "AAHKS 2026 ePoster, under 15% acceptance", not "award-winning researcher".
- **I / you.** "I" for the CV owner ("I'm happy to talk about orthopedic research, trauma care and collaborative clinical projects."). The reader is rarely addressed; buttons speak for them ("Email me").
- **Casing.** Sentence case everywhere: titles, buttons, nav ("Explore my work", "Contact details"). Keep paper titles exactly as published.
- **Punctuation.** No exclamation marks. Date ranges use an en dash with spaces: "Apr 2025 – present". A middle dot joins related facts: "Central Asian University, Tashkent · GPA 3.81".
- **Numbers.** Real figures only: GPA, paper count, award count, languages. Set them in Geist Mono (`.mono`) with tabular figures.
- **No emoji, no exclamation, no superlatives.** Medals are words ("1st", "Gold"), not icons.
- **Three languages.** Every page exists in English, Uzbek and Russian. Russian labels are the longest: leave room for them in pills and buttons.

## Visual foundations

### Colour
- The page is `surface-page`; content sits in `surface-card` cards with a 1px `border`. `surface-subtle` bands (`section-alt`) separate long pages. No shadows, no gradients except the page-title text gradient (`hero-from` → `hero-to`).
- Text is `text-primary` for headings and copy, `text-secondary` for ledes, descriptions and bullets, `text-tertiary` for dates and separators. Keep `text-tertiary` off `surface-subtle` (4.3:1): use `text-secondary` there.
- Gold is the only hue. `mark-accent` marks data (bars, meter fill, proof dots), `text-accent` colours links, award places and badge labels, `surface-accent-subtle` fills badges. Never use gold for large fills or backgrounds.
- `surface-feature` is the one dark block per page (the contact panel), with `text-on-feature`, `text-on-feature-subtle` and the inverted buttons.
- Dark theme follows the reader's system setting on the live site (`prefers-color-scheme`); here it is `data-theme="dark"`. Every text pair above holds 4.5:1 in both themes.

### Type
- One family, **Geist** (400, 500, 600), for everything; **Geist Mono** (400, 500) only for dates, DOIs, axis labels and figures. Both load from Google Fonts.
- Named styles: `heading-1`…`heading-6` (600, tight negative tracking), `title-1`…`title-5` (500), `body-1`…`body-7` (`body-3` is the default; `body-7` is the 18px lede), `button-md`/`button-sm`, `caption-1`…`caption-5`. Apply the style as a class: `<h2 class="heading-3">`.
- Page titles: `heading-1` on home, `heading-2` on inner pages, both with the text gradient. They step down to `heading-3`/`heading-4` under 768px.
- Lines of copy stay under 680px wide.

### Spacing and layout
- Spacing steps `s-25` (2px) through `s-900` (96px). Cards pad `s-300`; grids gap `s-200`; sections pad `s-900` top and bottom (`s-700` on mobile).
- Content width `container` (1200px) plus `gutter` (32px, 16px under 768px).
- Grids split 7:5 (hero, about, bento) or into equal 2, 3, 4 and 5 columns; they collapse to one column under 768px.

### Shape
- Radii: buttons `r-lg`, media tiles `r-xl`, cards `r-2xl`, large cards, the portrait and the contact panel `r-3xl`, every pill (nav, chips, badges, meters) `r-full`.
- Nested corners follow outer radius minus gap: a 24px card with 12px inset gives a 12px inner radius.
- Lists inside cards divide with a 1px rule drawn as its own element (`.divided`), never a one-sided border.

### Motion
- One easing, `cubic-bezier(0.22, 1, 0.36, 1)`; 300ms for colour, 500ms for movement, 700ms for scroll reveals.
- Sections fade up 32px as they enter; buttons and tiles press to 0.98; arrows nudge 4px on hover; photos zoom to 1.02–1.03.
- Under Reduce Motion: opacity only, no movement, no skeleton pulse.

### States
- Hover moves a surface one step (`surface-card` → `surface-hover`, quiet links → `surface-subtle`) and lifts text from secondary to primary.
- Focus: a 2px solid `focus-ring` outline with a 2px offset on every focusable element (3.2:1 light, 9.5:1 dark); `accent-300` inside the dark contact panel.
- Current nav item: `surface-hover` fill; current language: `action-primary` fill.

### Imagery
- Real photographs from clinical work, conferences and graduation. Portraits crop high (`object-position: 50% 10%`). Gallery tiles are 4:3, post covers 16:10, the hero portrait 4:5.
- Certificates are documents: show the whole page on white with `object-fit: contain`, never cropped.
- Photos open in the lightbox with a caption that names the event and place.

## Iconography

- The site's own twelve-icon sprite (Phosphor Regular shapes, 256-unit grid, filled paths): `envelope`, `arrow-right`, `arrow-left`, `arrow-up`, `arrow-up-right`, `x`, `copy`, `article`, `map-pin`, and on the blog `share`, `eye` and `calendar`. They are in **Icons**.
- Draw them inline (`<svg class="icon">`) so they take `currentColor`; `.icon` is 1.25em, `.icon-sm` 1em. The files in Icons are inked `gray-870` for display only.
- Icons sit beside a label, never alone, except the lightbox close button (which has an `aria-label`).
- `arrow-up-right` marks external links; `arrow-right` marks a page you will move to.

## Logo

- The mark is a serif capital A whose right leg is a knee joint, in bone white on black, with the line "ORTHOPAEDIC SURGEON" in the lockup. Files are in **Logos**.
- In the nav the mark sits in a 32px circle on `gray-1000`. Always keep its black ground; never recolour or redraw it.

## Using this system

- Load `design-system/tokens.css` (colour, spacing, radius, layout tokens and the type classes), then `design-system/components/bundle.css` (Google Fonts import and every component's classes). There is no script bundle: components are plain HTML with the class names each component's guide lists.
- Name tokens, never raw hex: `color: var(--text-secondary)`, `padding: var(--s-300)`, `border-radius: var(--r-2xl)`.
- Images in components come from the Photos and Logos groups.
