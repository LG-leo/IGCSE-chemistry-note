"""Declare hreflang between the Chinese and English edition of the same page.

The site is built as four independent MkDocs sites, each with its own
``site_url`` ending in the edition id::

    https://…/IGCSE-chemistry-note/core-chinese/
    https://…/IGCSE-chemistry-note/supplement-chinese/
    https://…/IGCSE-chemistry-note/core-english/
    https://…/IGCSE-chemistry-note/supplement-english/

A page ``<slug>/`` in ``core-chinese`` is paired with ``<slug>/`` in
``core-english`` (and the same for the supplement pair), so the CN / EN URLs are
built from the edition's own ``site_url``.  Only topic / AO2 / handbook slugs are
paired (kept in sync with ``hreflang`` in tools/pages.json); single-language
extras never match, which is intended.  Never let an exception break the build.
"""
from __future__ import annotations

# keep in sync with tools/pages.json ("hreflang" field)
PAIRED = {"topic%d" % n for n in range(1, 13)} | {"ao2", "handbook"}
EDITION_PAIRS = {
    "core-chinese": "core-english",
    "core-english": "core-chinese",
    "supplement-chinese": "supplement-english",
    "supplement-english": "supplement-chinese",
}


def on_post_page(output: str, page, config) -> str:
    try:
        site_url = (config.get("site_url") or "").rstrip("/")
        prefix, _, edition = site_url.rpartition("/")
        if edition not in EDITION_PAIRS or "</head>" not in output:
            return output
        page_url = (getattr(page, "url", "") or "").lstrip("/")
        slug = page_url.split("/", 1)[0]
        if slug not in PAIRED:
            return output
        if not page_url.endswith("/"):
            page_url += "/"
        other = EDITION_PAIRS[edition]
        base = prefix + "/"
        cn_edition = edition if edition.endswith("chinese") else other
        en_edition = edition if edition.endswith("english") else other
        cn = "%s%s/%s" % (base, cn_edition, page_url)
        en = "%s%s/%s" % (base, en_edition, page_url)
        links = (
            '<link rel="alternate" hreflang="zh-Hans" href="%s">\n'
            '<link rel="alternate" hreflang="en" href="%s">\n'
            '<link rel="alternate" hreflang="x-default" href="%s">\n' % (cn, en, en)
        )
        return output.replace("</head>", links + "</head>", 1)
    except Exception:
        return output
