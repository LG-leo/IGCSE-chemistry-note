"""Declare hreflang between the Chinese and English version of the same page.

Site layout is ``{cn,en}/<slug>/`` for the Supplement (complete) edition and
``{cn,en}/core/<slug>/`` for the Core edition, where ``<slug>`` is the same on both
sides (``topic1`` … ``topic12``, ``ao2``, ``handbook``), so the counterpart URL is
obtained by swapping the first path segment and keeping any edition segment.
Single-language extra pages never match, which is intended.  Never let an
exception break the build.
"""
from __future__ import annotations

import re

# keep in sync with tools/pages.json ("hreflang" field)
PAIRED = {"topic%d" % n for n in range(1, 13)} | {"ao2", "handbook"}

_PAGE = re.compile(r"^(cn|en)/(?:(core|supplement)/)?([A-Za-z0-9_-]+)/$")


def on_post_page(output: str, page, config) -> str:
    try:
        match = _PAGE.match((getattr(page, "url", "") or "").lstrip("/"))
        if not match or "</head>" not in output:
            return output
        lang, edition, slug = match.groups()
        if slug not in PAIRED:
            return output
        base = (config.get("site_url") or "").rstrip("/")
        middle = edition + "/" if edition else ""
        cn = "%s/cn/%s%s/" % (base, middle, slug)
        en = "%s/en/%s%s/" % (base, middle, slug)
        links = (
            '<link rel="alternate" hreflang="zh-Hans" href="%s">\n'
            '<link rel="alternate" hreflang="en" href="%s">\n'
            '<link rel="alternate" hreflang="x-default" href="%s">\n' % (cn, en, en)
        )
        return output.replace("</head>", links + "</head>", 1)
    except Exception:
        return output
