# MediaItem

A photo or certificate tile that opens in the lightbox: a raised tile with 8px padding, the image in a 4:3 frame, the caption below.

## Markup
`div.media-grid` of `button.media-item[data-full][data-caption]` with `span.media-frame > img` and `span.body-5`. Certificates sit in `.cert-grid`: white frame, `object-fit: contain`, never cropped.

## Look
- `face`, `edge` and `raise`, radius `r-xl` (20px), so the frame inside has 12px.
- Hover: the shadow grows to `raise-hi` and the photo scales to 1.03. Pressed: the tile sinks to `press`.

## Rules
- Captions name the event and place: "KUA 2025, oral presentation, Seoul".
- Four columns, three under 1080px, two under 768px.
