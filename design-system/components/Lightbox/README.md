# Lightbox

Full-screen viewer for photos, certificates and video: `overlay` backdrop, image up to 80vh with radius `r-lg`, caption under it, round close button top right.

## Markup
`div.lightbox` (add `open`) with `button.lightbox-close` (`x` icon) and `figure > img|video + figcaption`. Escape closes it; focus returns to the tile that opened it.
