# Patient guides

Every guide has its own folder here with `guide.json`, `uz.md` and `ru.md`.

## See the drafts

    python3 tools/guides.py --preview

This writes a copy of the site to `.preview/`. It is never published.

## Publish a guide

1. A clinician reads both languages and approves them.
2. In `guide.json` set `"draft": false` and the real `published` and `updated` dates.
3. If a named senior doctor reviewed it, fill in both of these. Leave them as `null` otherwise:
   `"reviewed_by": {"name": "...", "role": {"uz": "...", "ru": "..."}}` and `"reviewed_on": "2027-01-15"`
4. Run `python3 tools/build.py` (it needs Pillow: `python3 -m pip install Pillow`).

## Text format

- `## Heading`, `### Question`, `- list`, `1. steps`, `**bold**`, `[link](page.html)`
- Table: `| Column | Column |`, then `|---|---|`, then the rows
- Source: `[@evans]`. The name must exist under `sources` in `guide.json`. Numbers are added automatically.
- Photo: `![description](photo-name "Caption")`. The name must exist in `images.json`, which holds the author and licence.
- Boxes start with `:::answer`, `:::urgent Title` or `:::myth Claim` and end with `:::`
- An `:::urgent` box always appears at the very end of the page, wherever it is written in the text

Rules: every medical number needs a source, no brand names of medicines, no prices, no patient photos without written consent.
