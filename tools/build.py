#!/usr/bin/env python3
"""Build every generated page. Run from the site folder after any edit:

    python3 tools/build.py

1. tools/pages.py builds the English pages (index.html, about.html,
                  experience.html, ...) from src/
2. tools/i18n.py  builds the Uzbek (uz/) and Russian (ru/) versions of them
3. tools/blog.py  builds the blog (blog/, uz/blog/, ru/blog/) from posts/,
                  the old gallery redirects, and sitemap.xml
4. tools/guides.py builds the patient guides (uz/bemorlarga/, ru/patsientam/)
                  from src/guides/, leaving out drafts
5. tools/redirects.py  writes _redirects, the address rules for Cloudflare
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pages  # noqa: E402
import i18n  # noqa: E402
import blog  # noqa: E402
import guides  # noqa: E402
import redirects  # noqa: E402

pages.main()
i18n.main()
blog.main()
guides.main()
redirects.main()
