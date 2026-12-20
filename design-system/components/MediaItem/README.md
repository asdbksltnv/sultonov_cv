# MediaItem

A photo or certificate tile that opens in the lightbox: 8px padded card, image in a 4:3 frame, caption below. Image scales to 1.03 on hover.

## Markup
`div.media-grid` of `button.media-item[data-full][data-caption]` with `span.media-frame > img` and `span.body-5`. Certificates sit in `.cert-grid`: white frame, `object-fit: contain`, never cropped.

## Rules
- Captions name the event and place: "KUA 2025, oral presentation, Seoul".
- Four columns, three under 1080px, two under 768px.
