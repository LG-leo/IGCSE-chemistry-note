#!/usr/bin/env python3
"""Stage the source notes into four independent edition sites.

The 12 topic notes live in two editions: ``core/IG_CHEM_CAIE1..12_*`` (Core-only)
and ``supplement/IG_CHEM_CAIE1..12_*`` (complete Core + Supplement edition).
The published site is split into four independent MkDocs sites (see
``tools/pages.json`` -> ``editions``):

  * ``core-chinese``       — Core only, Chinese
  * ``supplement-chinese`` — Core + Supplement, Chinese
  * ``core-english``       — Core only, English
  * ``supplement-english`` — Core + Supplement, English

The remaining sources (``IG_CHEM_EXAM_*``, ``IG_CAIE_CHEMISTRY_*``, ``CAIE_*``,
``periodic_table_IGCSE.md``) stay at the repository root and are shared into the
editions that need them.  MkDocs needs one ``docs_dir`` per site; this script is
the only staging generator:

  1. reads ``tools/pages.json`` (the manifest: editions, nav, every page),
  2. strips the boilerplate credit lines,
  3. splits the "📋 考纲综合整理 — 全书总览" / "📋 Syllabus Overview" H1 section out of
     topic 1 into its own page (so topic 1 starts at "TOPIC 1"),
  4. makes sure no paragraph is glued to a ``---`` line (python-markdown would turn
     that into a giant setext <h2>),
  5. turns the first H1 into the front-matter ``title`` and demotes every other H1 to H2,
  6. unwraps the fenced-HTML interactive periodic table into a standalone page,
  7. for each edition, writes ``build/editions/<id>/docs/``, its ``index.md`` and
     a child MkDocs config (``build/editions/<id>/mkdocs.yml`` inheriting the
     repository-level ``mkdocs.yml`` template),
  8. copies ``assets/`` into each edition's ``docs/assets/``.

Run from the repository root:

    python tools/build_docs.py            # validate + stage the four editions
    python tools/build_docs.py --check    # validate only, write nothing

Exit code is non-zero (loudly) if the manifest, a source file, or a generated page
violates the invariants below.  Nothing here ever edits the root sources.
"""
from __future__ import annotations

import json
import posixpath
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
EDITIONS_ROOT = BUILD / "editions"
MKDOCS = ROOT / "mkdocs.yml"
MANIFEST_PATH = ROOT / "tools" / "pages.json"
ASSETS = ROOT / "assets"
CHECK_ONLY = "--check" in sys.argv[1:]

# --------------------------------------------------------------------------- regexes
H1_RE = re.compile(r"^#\s+(?P<text>\S.*?)\s*$")
BQ_H1_RE = re.compile(r"^>\s*#\s+(?P<text>\S.*?)\s*$")          # `> # ...` (blockquoted H1)
SECTION_RE = re.compile(r"^#{2,6}\s+\S")                        # H2..H6, used by the invariants
HR_RE = re.compile(r"^-{3,}\s*$")
# a whole line that is one display-math block: `$$ … $$` (optionally indented, e.g. in a list)
DISPLAY_MATH_RE = re.compile(r"^\s*\$\$.+\$\$\s*$")
MATH_PAIR_RE = re.compile(r"\$\$([^$]+?)\$\$")
BULLET_RE2 = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+")
SHALLOW_DISPLAY_RE = re.compile(r"^(\s{1,3})(\$\$.+\$\$)\s*$")
# a line that starts a list item (optionally inside a blockquote)
LIST_START_RE = re.compile(r"^(\s*)((?:>\s*)*)(?:[-*+]|\d+[.)])\s+\S")
# lines that must NOT be treated as prose when checking what precedes a list
BLOCK_START_RE = re.compile(r"^\s*(?:#{1,6}\s|\||!!!|\?\?\?|```|~~~|<)")
BQ_HR_RE = re.compile(r"^>\s*-{3,}\s*$")
FENCE_RE = re.compile(r"^\s*(?:```|~~~)")
BULLET_RE = re.compile(r"^[-*+]\s+")
MD_NOISE = re.compile(r"\*\*|\*|`|\[|\]|!|^#+\s*|\]\([^)]*\)")
COVER_PREFIX = "Cambridge IGCSE Chemistry 0620"

# boilerplate credit lines that must never reach the published site
CREDIT_MARKERS = (
    "这份笔记由 LG-leo",
    "我的其他课程笔记",
    "This note is maintained by",
    "Check out my other notes",
    "My other notes",
)

MAX_DESCRIPTION = 150
MIN_DESCRIPTION = 60
# a candidate that ends like this is a fragment ("… three key elements:"), not a summary
BAD_TAIL = (":", "：", ";", "；", ",", "，")
# sentence terminators used to cut a long paragraph instead of truncating mid-word
SENTENCE_END_RE = re.compile(r"[。！？；]|[.!?](?=\s|$)")


class Problems(list):
    """Collect violations instead of dying on the first one."""

    def add(self, fmt: str, *args) -> None:
        self.append(fmt % args if args else fmt)


# --------------------------------------------------------------------------- helpers
def fence_map(lines: list) -> list:
    """True for every line that belongs to a fenced code block (fence lines included)."""
    flags, inside = [], False
    for line in lines:
        if FENCE_RE.match(line):
            flags.append(True)
            inside = not inside
            continue
        flags.append(inside)
    return flags


def is_credit(line: str) -> bool:
    text = BULLET_RE.sub("", line.strip())
    return any(text.startswith(marker) for marker in CREDIT_MARKERS)


def strip_credits(lines: list, problems: Problems) -> tuple:
    flags = fence_map(lines)
    kept, dropped = [], 0
    for line, fenced in zip(lines, flags):
        if not fenced and is_credit(line):
            dropped += 1
            continue
        kept.append(line)
    return kept, dropped


def deepen_shallow_display_math(lines: list) -> tuple:
    """Give a display-math line inside a list item the indentation it needs.

    python-markdown only keeps an indented block *in* the list item when the indent
    reaches the item's content column (4 spaces for a top-level ``- item``).  A
    ``  $$ … $$`` line at 2 spaces falls out of the list and is then only seen by
    arithmatex's inline processor, which leaves stray ``$`` around the formula.
    Lines indented 1–3 spaces are therefore re-indented to 4.  Content is untouched.
    """
    flags = fence_map(lines)
    out, fixed = [], 0
    for line, fenced in zip(lines, flags):
        match = None if fenced else SHALLOW_DISPLAY_RE.match(line)
        if match:
            out.append("    " + match.group(2))
            fixed += 1
            continue
        out.append(line)
    return out, fixed


def separate_glued_lists(lines: list) -> tuple:
    """Put a blank line between a prose lead-in and the list that follows it.

    python-markdown does start a list without a preceding blank line, but then the
    list is *lazily* glued to the paragraph: the first item is swallowed into the
    paragraph text and — worse — any indented block inside the item (display math at
    indent 4, a nested paragraph, a nested list) is parsed as an **indented code
    block**, so a formula is published as highlighted source code.

    A blank line fixes both: the list is a real list and indented content stays inside
    the `<li>` (verified: `$$…$$` at indent 4 renders as display math inside the item).
    Sources write ``**碱的特性反应**：`` directly above ``- 与酸反应（中和）：``, so this
    is systemic (~960 places).  Only a blank line is added.
    """
    flags = fence_map(lines)
    out, fixed = [], 0
    for line, fenced in zip(lines, flags):
        match = None if fenced else LIST_START_RE.match(line)
        if match and out:
            prev = out[-1]
            glued = (prev.strip() and not LIST_START_RE.match(prev)
                     and not BLOCK_START_RE.match(prev)
                     and not HR_RE.match(prev) and not BQ_HR_RE.match(prev))
            if glued:
                quote = (match.group(2) or "").strip()
                indent = match.group(1) or ""
                out.append((indent + quote).strip() if quote else "")
                fixed += 1
        out.append(line)
    return out, fixed


def split_inline_display_math(lines: list) -> tuple:
    """Move a mid-line ``$$ … $$`` block out of its paragraph.

    Sources write things like ``设反应为：$$aA(g) + bB(g) …$$``.  Arithmatex's inline
    processor only understands ``$ … $``, so the second ``$`` of the pair is consumed
    and a stray ``$`` plus a half-parsed formula end up on the page.  The block is put
    on its own line (inside the list item when the line is a bullet) so arithmatex
    takes it as display math.  Nothing is removed — only line breaks are added.
    """
    flags = fence_map(lines)
    out, fixed = [], 0
    for line, fenced in zip(lines, flags):
        if fenced or "$$" not in line or DISPLAY_MATH_RE.match(line):
            out.append(line)
            continue
        pairs = list(MATH_PAIR_RE.finditer(line))
        if len(pairs) != 1:                 # 0 = multi-line block marker, 2+ = leave alone
            out.append(line)
            continue
        match = pairs[0]
        before, body, after = line[:match.start()], match.group(1).strip(), line[match.end():]
        bullet = BULLET_RE2.match(line)
        indent = " " * (len(bullet.group(1)) + 2) if bullet else ""
        if before.strip():
            out.append(before.rstrip())
        out.append("")
        out.append(indent + "$$" + body + "$$")
        out.append("")
        if after.strip():
            out.append(indent + after.strip())
        fixed += 1
    return out, fixed


def normalise_display_math(lines: list) -> tuple:
    """Give every ``$$ … $$`` line its own paragraph.

    A display-math line glued to neighbouring text — ``$$a$$`` directly followed by a
    bold line, or two display blocks on consecutive lines — is *one* markdown
    paragraph.  Arithmatex then wraps the whole paragraph and leaves literal ``$$``
    markers inside a single ``\\[…\\]``, which MathJax cannot parse (two equations
    render as one broken one, or not at all).  A blank line before and after makes
    each block independent.  Nothing is removed: only blank lines are added.
    """
    flags = fence_map(lines)
    out, fixed = [], 0
    total = len(lines)
    for index, (line, fenced) in enumerate(zip(lines, flags)):
        if not fenced and DISPLAY_MATH_RE.match(line):
            if out and out[-1].strip():
                out.append("")
                fixed += 1
            out.append(line)
            after = lines[index + 1] if index + 1 < total else ""
            if after.strip():
                out.append("")
                fixed += 1
            continue
        out.append(line)
    return out, fixed


def normalise_thematic_breaks(lines: list) -> tuple:
    """Make sure a ``---`` line never directly follows text.

    ``text`` on one line and ``---`` on the next is a *setext H2 underline* to
    python-markdown: the paragraph (or a bold line) is swallowed into one giant
    heading.  The root notes are already normalised; this keeps the generator from
    re-introducing the defect (and covers the blockquoted variant ``> ---``).
    """
    flags = fence_map(lines)
    out, fixed = [], 0
    for line, fenced in zip(lines, flags):
        prev = out[-1] if out else ""
        if not fenced:
            if HR_RE.match(line) and prev.strip() and not HR_RE.match(prev) and not BQ_HR_RE.match(prev):
                out.append("")
                fixed += 1
            elif BQ_HR_RE.match(line) and prev.strip().startswith(">") and prev.strip() != ">" \
                    and not BQ_HR_RE.match(prev) and not HR_RE.match(prev):
                out.append(">")
                fixed += 1
        out.append(line)
    return out, fixed


def drop_cover_headings(lines: list) -> tuple:
    """Drop document-level cover H1s (``# Cambridge IGCSE Chemistry 0620 — …``)."""
    flags = fence_map(lines)
    kept, dropped = [], 0
    for line, fenced in zip(lines, flags):
        if not fenced:
            match = H1_RE.match(line)
            if match and match.group("text").startswith(COVER_PREFIX):
                dropped += 1
                continue
        kept.append(line)
    return kept, dropped


def find_heading(lines: list) -> tuple:
    """Index + text of the first H1 (plain or blockquoted), ignoring code fences."""
    flags = fence_map(lines)
    for index, (line, fenced) in enumerate(zip(lines, flags)):
        if fenced:
            continue
        match = H1_RE.match(line) or BQ_H1_RE.match(line)
        if match:
            return index, match.group("text").strip()
    return None, None


def take_section(lines: list, marker: str) -> tuple:
    """Cut the H1 section containing ``marker`` out of ``lines``.

    Returns ``(title, section_lines, remaining_lines)``; section_lines excludes the H1.
    """
    flags = fence_map(lines)
    start, title = None, None
    for index, (line, fenced) in enumerate(zip(lines, flags)):
        if fenced:
            continue
        match = H1_RE.match(line) or BQ_H1_RE.match(line)
        if match and marker in match.group("text"):
            start, title = index, match.group("text").strip()
            break
    if start is None:
        return None, None, lines
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if flags[index]:
            continue
        if H1_RE.match(lines[index]) or BQ_H1_RE.match(lines[index]):
            end = index
            break
    return title, lines[start + 1:end], lines[:start] + lines[end:]


def demote_headings(lines: list) -> tuple:
    """Turn every remaining H1 into an H2 (one level only, never cascading)."""
    flags = fence_map(lines)
    out, demoted = [], 0
    for line, fenced in zip(lines, flags):
        if not fenced:
            match = H1_RE.match(line)
            if match:
                out.append("## " + match.group("text"))
                demoted += 1
                continue
            match = BQ_H1_RE.match(line)
            if match:
                out.append("> ## " + match.group("text"))
                demoted += 1
                continue
        out.append(line)
    return out, demoted


def collapse_thematic_breaks(lines: list) -> tuple:
    """Collapse decorative ``---`` runs into a single rule.

    Two rules on consecutive lines (``---`` then ``---``) are read by python-markdown
    as a *setext H2* with the text "---", which then shows up as a bogus `---` entry
    in the page TOC.  Sources use and re-use ``---`` as a separator, so this happens a
    lot.  Only blank lines are dropped — no text is touched.
    """
    flags = fence_map(lines)
    out, dropped = [], 0
    last_hr = last_bq_hr = False
    for line, fenced in zip(lines, flags):
        is_hr = (not fenced) and bool(HR_RE.match(line))
        is_bq_hr = (not fenced) and bool(BQ_HR_RE.match(line))
        if (is_hr and last_hr) or (is_bq_hr and last_bq_hr):
            dropped += 1
            continue
        out.append(line)
        if line.strip():
            last_hr, last_bq_hr = is_hr, is_bq_hr
    return out, dropped


def trim(lines: list) -> list:
    while lines and (not lines[0].strip() or HR_RE.match(lines[0])):
        lines.pop(0)
    while lines and (not lines[-1].strip() or HR_RE.match(lines[-1])):
        lines.pop()
    return lines


def count_sections(lines: list) -> int:
    flags = fence_map(lines)
    return sum(1 for line, fenced in zip(lines, flags) if not fenced and SECTION_RE.match(line))


CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def clip(text: str) -> str:
    """Shorten to MAX_DESCRIPTION, cutting at a sentence end when possible.

    A hard slice leaves descriptions that stop mid-word ("The core of…"); so a
    sentence terminator inside the window wins, and ``…`` is only added when the cut
    really fell inside the text.
    """
    if len(text) <= MAX_DESCRIPTION:
        return text
    window = text[:MAX_DESCRIPTION]
    match = SENTENCE_END_RE.search(window)
    if match and match.end() >= MIN_DESCRIPTION:
        return window[:match.end()].strip()
    cut = window.rfind(" ")
    if cut < MIN_DESCRIPTION:
        cut = MAX_DESCRIPTION
    return window[:cut].rstrip(" ,，、;-—·") + "…"


def paragraphs(lines: list):
    """Yield paragraphs: consecutive prose lines joined, code blocks and headings dropped.

    Sources are hard-wrapped, so a single line is often a mid-sentence fragment
    ("… three key elements:" was in fact a list lead-in).  Joining the lines of one
    paragraph before describing keeps the sentence whole.
    """
    buffer = []

    def flush():
        if buffer:
            joined = buffer[0]
            for part in buffer[1:]:
                if CJK_RE.search(joined[-1:]) and CJK_RE.search(part[:1]):
                    joined += part
                else:
                    joined += " " + part
            buffer.clear()
            return joined
        return None

    current_lang = None
    for line, fenced in zip(lines, fence_map(lines)):
        text = line.strip()
        if fenced or not text or text[0] in "#|<>!*=" or BULLET_RE2.match(text) or HR_RE.match(text):
            joined = flush()
            if joined:
                yield joined
            current_lang = None
            continue
        # the notes interleave the Chinese and English version line by line; keep the
        # two languages in separate paragraphs so a CN card never quotes English
        lang = bool(CJK_RE.search(text))
        if buffer and lang != current_lang:
            joined = flush()
            if joined:
                yield joined
        current_lang = lang
        buffer.append(text)
    joined = flush()
    if joined:
        yield joined


def clean_inline(text: str) -> str:
    text = re.sub(r"\$\$[^$]+\$\$", "", text)      # display math
    text = re.sub(r"\$[^$]+\$", "", text)          # inline math
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = MD_NOISE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def describe(lines: list, fallback: str, lang: str = None) -> str:
    """First real paragraph of a page, as a one-line description.

    ``lang`` ("cn"/"en") prefers a paragraph written in that language, so a Chinese
    page's card on the home page does not show the English half of the paragraph.
    """
    strict, lenient = [], []
    for paragraph in paragraphs(lines):
        text = clean_inline(paragraph)
        if len(text) < 24:
            continue
        if len(text) >= MIN_DESCRIPTION and not text.endswith(BAD_TAIL):
            strict.append(text)
            if lang is None or (bool(CJK_RE.search(text)) == (lang == "cn")):
                return clip(text)
        else:
            lenient.append(text)
    for pool in (strict, lenient):
        for text in pool:
            if lang is None or (bool(CJK_RE.search(text)) == (lang == "cn")):
                return clip(text)
    for pool in (strict, lenient):
        if pool:
            return clip(pool[0])
    return fallback


def front_matter(title: str, description: str) -> str:
    return "---\ntitle: %s\ndescription: %s\n---\n\n" % (
        json.dumps(title, ensure_ascii=False),
        json.dumps(description, ensure_ascii=False),
    )


# --------------------------------------------------------------------------- staging
def prepare_source(path: Path, problems: Problems, stats: dict) -> list:
    lines = path.read_text(encoding="utf-8").splitlines()
    lines, credits = strip_credits(lines, problems)
    lines, unglued = separate_glued_lists(lines)
    lines, inline_split = split_inline_display_math(lines)
    lines, deepened = deepen_shallow_display_math(lines)
    lines, merged = normalise_display_math(lines)
    lines, breaks = normalise_thematic_breaks(lines)
    lines, collapsed = collapse_thematic_breaks(lines)
    lines, covers = drop_cover_headings(lines)
    stats["credits"] += credits
    stats["lists"] += unglued
    stats["math"] += merged + inline_split
    stats["indent"] += deepened
    stats["breaks"] += breaks
    stats["rules"] += collapsed
    stats["covers"] += covers
    return lines


def render_page(entry: dict, lines: list, problems: Problems, stats: dict,
                title_override: str = None, heading_consumed: bool = False) -> str:
    """Build one docs page: title extraction, H1 demotion, front matter, body."""
    lines = list(lines)
    title = title_override
    if not heading_consumed:
        index, found = find_heading(lines)
        if index is None:
            problems.add("%s: 找不到任何 H1，无法确定页面标题", entry["src"])
            return ""
        if not title:
            title = found
        del lines[index]
        stats["h1_titles"] += 1

    lines, demoted = demote_headings(lines)
    stats["demoted"] += demoted
    lines = trim(lines)
    if not lines:
        problems.add("%s -> %s: 正文为空（只剩标题）", entry["src"], entry["dest"])
        return ""

    sections = count_sections(lines) + (1 if entry.get("section_heading") else 0)
    if sections < 1:
        problems.add("%s -> %s: 正文没有任何二级标题（页面无目录）", entry["src"], entry["dest"])
    stats["pages_with_sections"] += 1 if sections else 0

    title = (title or entry.get("nav") or Path(entry["dest"]).stem).strip()
    body = "\n".join(lines) + "\n"
    # Topic sources live in the repository root or in core/ / supplement/, while
    # generated pages inside an edition can be nested (extras/foo.md -> ../assets/...).
    # Normalise every source link (assets/ or ../assets/) to the page's own depth.
    depth = len(Path(entry["dest"]).parent.parts)
    body = re.sub(r"(!\[[^]\n]*\]\()(?:\.\./)*assets/",
                  lambda match: match[1] + "../" * depth + "assets/", body)
    lang = entry["group"].split("-")[0] if entry["group"].split("-")[0] in ("cn", "en") else None
    head = front_matter(title, describe(lines, "%s · IGCSE Chemistry 0620" % title, lang))

    prepend = entry.get("prepend") or []
    if prepend:
        head += "\n".join(prepend) + "\n\n"
    if entry.get("section_heading"):
        head += "## %s\n\n" % entry["section_heading"]
    info = {"title": title, "nav": entry["nav"], "group": entry["group"],
            "topic": entry.get("topic"), "lines": lines}
    for edition_id in entry.get("editions", []):
        stats["written"].setdefault(edition_id, {})[entry["dest"]] = dict(info)
    return head + body


def build_pages(manifest: dict, problems: Problems, stats: dict) -> dict:
    """Render every manifest entry once and place it in each edition it belongs to.

    Returns ``{edition_id: {dest: markdown}}``.  A shared page (e.g. the bilingual
    key-points checklist) is rendered once and copied into its editions.
    """
    pages = manifest["pages"]
    by_source = {}
    for entry in pages:
        by_source.setdefault(entry["src"], []).append(entry)

    rendered = {edition["id"]: {} for edition in manifest["editions"]}

    def place(entry: dict, content: str) -> None:
        for edition_id in entry.get("editions", []):
            if edition_id in rendered:
                rendered[edition_id][entry["dest"]] = content

    for src, entries in by_source.items():
        path = ROOT / src
        if not path.exists():
            problems.add("清单里的源文件不存在：%s", src)
            continue
        if not path.read_text(encoding="utf-8").strip():
            problems.add("源文件是空的：%s", src)
            continue
        lines = prepare_source(path, problems, stats)

        extracts = []
        for entry in entries:
            if "extract" not in entry:
                continue
            title, section, lines = take_section(lines, entry["extract"])
            if title is None:
                problems.add("%s: 找不到要拆出去的章节标记「%s」", src, entry["extract"])
                continue
            stats["splits"] += 1
            extracts.append((entry, section, entry.get("title") or title))

        for entry in entries:
            if "extract" not in entry:
                place(entry, render_page(entry, lines, problems, stats))
        for entry, section, title in extracts:
            place(entry, render_page(
                entry, section, problems, stats, title_override=title, heading_consumed=True))
    return rendered


def build_artifacts(manifest: dict, problems: Problems, stats: dict) -> dict:
    """Non-page files copied into docs/ (currently: the interactive periodic table)."""
    out = {}
    for artifact in manifest.get("artifacts", []):
        path = ROOT / artifact["src"]
        if not path.exists():
            problems.add("清单里的源文件不存在：%s", artifact["src"])
            continue
        raw = path.read_text(encoding="utf-8")
        match = re.search(r"```(?:html)?[ \t]*\n(.*?)\n```", raw, re.S)
        if not match:
            problems.add("%s: 找不到 ```html 代码围栏", artifact["src"])
            continue
        html = match.group(1).strip() + "\n"
        # the file carries a second, duplicated </body></html> pair at the end
        dup = re.search(r"</body>\s*</html>\s*</body>\s*</html>\s*$", html)
        if dup:
            html = html[:dup.start()] + "</body>\n</html>\n"
            stats["dedup_body"] += 1
        if "<script" in html.lower():
            problems.add("%s: 独立页面里出现了 <script>（站点要求零外部/零脚本）", artifact["src"])
        if re.search(r"https?://", html):
            problems.add("%s: 独立页面里出现了外部 URL", artifact["src"])
        if html.count("</html>") != 1 or html.count("</body>") != 1:
            problems.add("%s: 独立页面 </body>/</html> 不是唯一一对", artifact["src"])
        out[artifact["dest"]] = html
    return out


# --------------------------------------------------------------------------- math gate
FRONT_MATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
PRE_RE = re.compile(r"<pre\b.*?</pre>", re.S)
ARITH_DISPLAY_RE = re.compile(r'class="arithmatex">\\\[')
ARITH_INLINE_RE = re.compile(r'class="arithmatex">\\\(')


def _markdown_renderer():
    """python-markdown built from mkdocs.yml's own markdown_extensions.

    Same extensions, same config as the real build, so the gate cannot drift from what
    MkDocs does.
    """
    try:
        import markdown
        from mkdocs.utils import yaml_load
    except ImportError as exc:                      # pragma: no cover
        raise SystemExit("ERROR: 数学渲染校验需要 mkdocs/markdown 已安装（%s）" % exc)
    config = yaml_load(MKDOCS.read_text(encoding="utf-8"))
    extensions, extension_configs = [], {}
    for entry in config.get("markdown_extensions") or []:
        if isinstance(entry, str):
            extensions.append(entry)
        else:
            for name, value in entry.items():
                extensions.append(name)
                if value:
                    extension_configs[name] = value
    return markdown.Markdown(extensions=extensions, extension_configs=extension_configs)


def verify_math_rendering(pages: dict, problems: Problems, stats: dict) -> None:
    """Hard gate: every ``$$…$$`` pair must become display math, never a code block.

    Renders each generated page with the project's own markdown configuration and fails
    the build (also under ``--check``) when

      * a ``<pre>`` block contains ``$$``  (the formula was published as source code),
      * the page has fewer display-math blocks than ``$$`` pairs,
      * literal ``$$`` survives outside a math wrapper, or the delimiters are unpaired.
    """
    renderer = _markdown_renderer()
    for name, content in sorted(pages.items()):
        body = FRONT_MATTER_RE.sub("", content, count=1)
        dollars = body.count("$$")
        pairs, odd = divmod(dollars, 2)
        if odd:
            problems.add("%s: $$ 定界符有 %d 个（奇数），公式不成对", name, dollars)
        renderer.reset()
        try:
            html = renderer.convert(body)
        except Exception as exc:                    # noqa: BLE001 - report, never hide
            problems.add("%s: 预览渲染失败：%s", name, exc)
            continue
        code_with_math = [block for block in PRE_RE.findall(html) if "$$" in block]
        if code_with_math:
            problems.add("%s: %d 个 <pre> 代码块里出现 $$（公式被当成代码）：%s",
                         name, len(code_with_math), re.sub(r"\s+", " ", code_with_math[0])[:160])
        display = len(ARITH_DISPLAY_RE.findall(html))
        if display < pairs:
            problems.add("%s: 源码 $$ 对 %d 个，HTML 里只有 %d 个 display 公式块",
                         name, pairs, display)
        leftover = PRE_RE.sub("", html)
        if "$$" in leftover:
            problems.add("%s: HTML 里仍残留 %d 个裸 $$", name, leftover.count("$$"))
        stats["math_pairs"] += pairs
        stats["math_display"] += display
        stats["math_inline"] += len(ARITH_INLINE_RE.findall(html))


# --------------------------------------------------------------------------- index
def _page_label(entry: dict, edition: dict) -> str:
    if edition.get("docs_lang") == "en" and entry.get("nav_en"):
        return entry["nav_en"]
    return entry["nav"]


# Home-page "考纲和资料" table: category -> ordered page destinations.
HOME_RESOURCES = {
    "cn": [
        ("考纲与总览", ["extras/overview-cn.md", "extras/condensed-cn.md",
                        "extras/p2-p4-question-types.md"]),
        ("框架与速查", ["ao2.md", "extras/ao2-exam-cn.md", "handbook.md",
                        "extras/key-points.md"]),
        ("元素周期表", ["extras/periodic-table.md",
                        "extras/periodic-table-standalone.html"]),
        ("专项训练", ["extras/mcq-traps-cn.md", "extras/organic-deduction-cn.md",
                      "extras/p6-mock-cn.md"]),
        ("答题语言", ["extras/exam-language.md"]),
    ],
    "en": [
        ("Syllabus & overview", ["extras/overview-en.md", "extras/condensed-en.md"]),
        ("Framework & reference", ["ao2.md", "extras/ao2-exam-en.md", "handbook.md",
                                   "extras/key-points.md"]),
        ("Periodic table", ["extras/periodic-table.md",
                            "extras/periodic-table-standalone.html"]),
        ("Skills drills", ["extras/mcq-traps-en.md", "extras/organic-deduction-en.md",
                           "extras/p6-mock-en.md"]),
        ("Exam language", ["extras/exam-language-en.md"]),
    ],
}

ARTIFACT_LABELS = {
    "extras/periodic-table-standalone.html": {
        "cn": "交互式元素周期表",
        "en": "Interactive periodic table",
    },
}


def _topic_grid(entries: list, edition: dict) -> str:
    """Compact link grid for the 12 topic pages (no auto-generated long blurbs)."""
    items = []
    for entry in entries:
        items.append("- [%s](%s)" % (_page_label(entry, edition), entry["dest"]))
    return '<div class="topic-grid" markdown>\n\n%s\n\n</div>\n' % "\n".join(items)


def _resource_table(edition: dict, pages: list) -> str:
    """Compact two-column table: category -> links to syllabus & resource pages."""
    lang = edition["docs_lang"]
    by_dest = {page["dest"]: page for page in pages if page["group"] != "home"}
    header = "| 分类 | 资料 |" if lang == "cn" else "| Category | Resources |"
    lines = [header, "|---|---|"]
    for category, dests in HOME_RESOURCES[lang]:
        chips = []
        for dest in dests:
            if dest in by_dest:
                label = _page_label(by_dest[dest], edition)
            else:
                label = ARTIFACT_LABELS[dest][lang]
            # trim redundant language tags / bilingual suffixes in the small table
            if lang == "cn":
                label = label.replace("（中文）", "").split(" / ")[0]
            else:
                label = label.replace(" (English)", "")
            chips.append("[%s](%s)" % (label, dest))
        lines.append("| **%s** | %s |" % (category, " · ".join(chips)))
    return "\n".join(lines) + "\n"


# Order / labels of the four-edition switcher bar shown above the tabs.
EDITION_BAR = [
    ("core-chinese", "Core 中文"),
    ("supplement-chinese", "Supplement 中文"),
    ("core-english", "Core English"),
    ("supplement-english", "Supplement English"),
]


def _url_path(dest: str, index_name: str) -> str:
    """URL directory of a generated page (directory URLs are enabled)."""
    if dest == index_name:
        return ""
    return dest[:-3] + "/" if dest.endswith(".md") else dest


def edition_links_for(dest: str, current_id: str, edition_ids: list,
                      rendered: dict, index_name: str) -> dict:
    """Relative URL of this page in every edition (home page if it has none)."""
    cur = posixpath.normpath(posixpath.join(current_id, _url_path(dest, index_name)))
    links = {}
    for tid in edition_ids:
        exists = dest == index_name or dest in rendered.get(tid, {})
        target = _url_path(dest, index_name) if exists else ""
        rel = posixpath.relpath(posixpath.join(tid, target), cur)
        links[tid] = "./" if tid == current_id else rel.rstrip("/") + "/"
    return links


def attach_edition_links(manifest: dict, rendered: dict, index_pages: dict) -> None:
    """Write per-page ``edition_links`` front matter for the top edition bar."""
    index_name = manifest["site"]["index"]
    edition_ids = [edition["id"] for edition in manifest["editions"]]

    def inject(content: str, links: dict) -> str:
        marker = "\n---\n"
        cut = content.find(marker, 4)
        if cut == -1:
            raise ValueError("页面的 front matter 缺少结束标记")
        return content[:cut] + "\nedition_links: " + json.dumps(links, ensure_ascii=False) + content[cut:]

    for eid in edition_ids:
        index_pages[eid] = inject(
            index_pages[eid], edition_links_for(index_name, eid, edition_ids, rendered, index_name))
        for dest in list(rendered[eid]):
            rendered[eid][dest] = inject(
                rendered[eid][dest], edition_links_for(dest, eid, edition_ids, rendered, index_name))


def build_edition_index(manifest: dict, edition: dict, stats: dict) -> str:
    """Clean edition home: hero + compact 12-topic grid + 考纲和资料 table."""
    eid = edition["id"]
    lang = edition["docs_lang"]
    pages = [p for p in manifest["pages"] if eid in p.get("editions", [])]
    primary = [p for p in pages
               if p["group"] == "%s-%s" % (lang, edition["syllabus_edition"])]

    head = (
        "---\n"
        "title: %s\n"
        "description: %s\n"
        "hide:\n"
        "  - navigation\n"
        "  - toc\n"
        "---\n\n"
        % (json.dumps(edition["index_title"], ensure_ascii=False),
           json.dumps(edition["site_description"], ensure_ascii=False))
    )

    if lang == "cn":
        actions = (
            "[开始阅读 Topic 1 :material-arrow-right:](topic1.md)"
            "{ .md-button .md-button--primary }\n"
            "[考纲和资料 :material-arrow-down:](#syllabus){ .md-button }\n\n"
        )
        topics_heading = "## 主题笔记\n\n"
        res_heading = "## 考纲和资料 {#syllabus}\n\n"
    else:
        actions = (
            "[Start with Topic 1 :material-arrow-right:](topic1.md)"
            "{ .md-button .md-button--primary }\n"
            "[Syllabus & resources :material-arrow-down:](#syllabus){ .md-button }\n\n"
        )
        topics_heading = "## Topics\n\n"
        res_heading = "## Syllabus & resources {#syllabus}\n\n"

    parts = [
        head,
        "# %s\n\n" % edition["index_title"],
        "**%s**\n\n" % edition["index_subtitle"],
        actions,
        topics_heading,
        _topic_grid(primary, edition),
        "\n",
        res_heading,
        _resource_table(edition, pages),
    ]
    return "".join(parts)


# --------------------------------------------------------------------------- nav
def quote(label: str) -> str:
    return '"%s"' % label.replace('"', "'")


def collect_groups(nav: list) -> set:
    """All group ids declared in the (arbitrarily nested) nav tree."""
    groups = set()
    for node in nav:
        if "group" in node:
            groups.add(node["group"])
        groups |= collect_groups(node.get("children", []))
    return groups


def build_edition_nav(manifest: dict, edition: dict, problems: Problems,
                      rendered: dict) -> tuple:
    """Nav YAML block for one edition; also verifies nav covers every edition page."""
    eid = edition["id"]
    by_group = {}
    for entry in manifest["pages"]:
        if eid in entry.get("editions", []):
            by_group.setdefault(entry["group"], []).append(entry)

    lines = ["nav:", "  - %s: %s" % (quote(edition["home_nav"]), manifest["site"]["index"])]
    leaves = 1
    emitted = set()
    base_url = manifest["site"]["base_url"].rstrip("/") + "/"

    def render(node: dict, depth: int) -> list:
        nonlocal leaves
        pad = "  " * depth
        out = ["%s- %s:" % (pad, quote(node["label"]))]
        if "group" in node:
            for entry in by_group.get(node["group"], []):
                if entry["dest"] in emitted:
                    problems.add("%s: 页面被 nav 重复引用：%s", eid, entry["dest"])
                emitted.add(entry["dest"])
                out.append("%s  - %s: %s" % (pad, quote(_page_label(entry, edition)), entry["dest"]))
                leaves += 1
        elif "links" in node:
            for link in node["links"]:
                out.append("%s  - %s: %s" % (pad, quote(link["label"]),
                                             quote(base_url + link["edition"] + "/")))
        else:
            for child in node.get("children", []):
                out.extend(render(child, depth + 1))
        return out

    for node in edition["nav"]:
        lines.extend(render(node, 1))

    generated = set(rendered.get(eid, {}))
    missing = sorted(generated - emitted)
    extra = sorted(emitted - generated)
    if missing:
        problems.add("%s: 以下页面未加入 nav：%s", eid, ", ".join(missing))
    if extra:
        problems.add("%s: nav 引用了未生成的页面：%s", eid, ", ".join(extra))
    return "\n".join(lines) + "\n", leaves


def build_edition_config(manifest: dict, edition: dict, nav_block: str) -> str:
    """Child MkDocs config (inherits the root ``mkdocs.yml`` template)."""
    base = "../../../"
    site = manifest["site"]
    base_url = site["base_url"].rstrip("/") + "/"
    lines = [
        "# 由 tools/build_docs.py 自动生成（继承仓库根目录的 mkdocs.yml）— 不要手改",
        "INHERIT: %smkdocs.yml" % base,
        "site_name: %s" % json.dumps(edition["site_name"], ensure_ascii=False),
        "site_description: %s" % json.dumps(edition["site_description"], ensure_ascii=False),
        "site_url: %s" % json.dumps(base_url + edition["id"] + "/", ensure_ascii=False),
        "docs_dir: docs",
        "site_dir: site",
        "hooks:",
        "  - %shooks/hreflang.py" % base,
        "theme:",
        "  custom_dir: %soverrides" % base,
        "  language: %s" % json.dumps(edition["theme_lang"]),
        "plugins:",
        "  - search:",
        "      lang: [%s]" % ", ".join(json.dumps(x) for x in edition["search_lang"]),
        "extra:",
        "  edition_id: %s" % json.dumps(edition["id"]),
        "  edition_label: %s" % json.dumps(edition["label"], ensure_ascii=False),
        "  edition_lang: %s" % json.dumps(edition["theme_lang"]),
        "  portal_url: %s" % json.dumps(base_url),
        "  edition_bar: %s" % json.dumps(
            [{"id": eid, "label": label} for eid, label in EDITION_BAR
             if eid in {e["id"] for e in manifest["editions"]}], ensure_ascii=False),
        "",
    ]
    return "\n".join(lines) + nav_block


# --------------------------------------------------------------------------- staging
def stage_editions(manifest: dict, rendered: dict, artifacts: dict,
                   index_pages: dict, configs: dict) -> None:
    if EDITIONS_ROOT.exists():
        shutil.rmtree(EDITIONS_ROOT)
    EDITIONS_ROOT.mkdir(parents=True, exist_ok=True)
    artifact_by_dest = {a["dest"]: a for a in manifest.get("artifacts", [])}
    for edition in manifest["editions"]:
        eid = edition["id"]
        ed_dir = EDITIONS_ROOT / eid
        docs = ed_dir / "docs"
        docs.mkdir(parents=True, exist_ok=True)

        for dest, content in sorted(rendered[eid].items()):
            target = docs / dest
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        (docs / manifest["site"]["index"]).write_text(index_pages[eid], encoding="utf-8")

        artifacts_copied = 0
        for dest, html in artifacts.items():
            art = artifact_by_dest.get(dest, {})
            if eid in art.get("editions", []):
                target = docs / dest
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(html, encoding="utf-8")
                artifacts_copied += 1

        dst_assets = docs / "assets"
        dst_assets.mkdir(parents=True, exist_ok=True)
        copied = 0
        for source in sorted(ASSETS.rglob("*")):
            if source.is_dir() or source.name == ".DS_Store":
                continue
            rel = source.relative_to(ASSETS)
            target = dst_assets / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            copied += 1
        for rel in ("images", "js", "vendor/mathjax"):
            (dst_assets / rel).mkdir(parents=True, exist_ok=True)

        (ed_dir / "mkdocs.yml").write_text(configs[eid], encoding="utf-8")
        print("  staged build/editions/%s: %d pages + index, %d artifact(s), %d assets"
              % (eid, len(rendered[eid]), artifacts_copied, copied))


# --------------------------------------------------------------------------- main
def main() -> int:
    problems = Problems()
    stats = {"credits": 0, "lists": 0, "breaks": 0, "rules": 0, "math": 0, "indent": 0, "covers": 0,
             "math_pairs": 0, "math_display": 0, "math_inline": 0,
             "h1_titles": 0, "demoted": 0,
             "splits": 0, "dedup_body": 0, "pages_with_sections": 0, "written": {}}

    if not MANIFEST_PATH.exists():
        print("ERROR: 找不到 %s" % MANIFEST_PATH, file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    pages = manifest["pages"]
    editions = manifest.get("editions") or []
    if not editions:
        problems.add("清单缺少 editions 定义")
    edition_ids = [ed["id"] for ed in editions]
    if len(set(edition_ids)) != len(edition_ids):
        problems.add("editions 的 id 重复：%s", ", ".join(edition_ids))

    declared_groups = set()
    for edition in editions:
        declared_groups |= collect_groups(edition.get("nav", []))

    # --- manifest-level invariants -----------------------------------------
    seen = {}
    for entry in pages:
        dest = entry["dest"]
        if dest == manifest["site"]["index"]:
            problems.add("清单不能再定义首页 %s（它是生成的）", dest)
        if not dest.endswith(".md"):
            problems.add("清单目标页必须是 .md：%s", dest)
        if entry["group"] not in declared_groups:
            problems.add("%s: 未知的 nav 分组 %s", dest, entry["group"])
        entry_editions = entry.get("editions") or []
        if not entry_editions:
            problems.add("%s: 没有指定 editions", dest)
        for eid in entry_editions:
            if eid not in edition_ids:
                problems.add("%s: 未知的版本 %s", dest, eid)
                continue
            key = (eid, dest)
            if key in seen:
                problems.add("版本 %s 里目标页重复：%s（%s 与 %s）", eid, dest, seen[key], entry["src"])
            seen[key] = entry["src"]

    for artifact in manifest.get("artifacts", []):
        for eid in artifact.get("editions", []):
            if eid not in edition_ids:
                problems.add("%s: artifact 引用了未知版本 %s", artifact["dest"], eid)

    rendered = build_pages(manifest, problems, stats)
    artifacts = build_artifacts(manifest, problems, stats)

    # --- description for each edition's home-page cards ---------------------
    for edition in editions:
        eid = edition["id"]
        lang = edition["docs_lang"]
        for dest, info in stats["written"].get(eid, {}).items():
            info["desc"] = describe(info["lines"], "%s · IGCSE Chemistry 0620" % info["title"], lang)

    index_pages, configs = {}, {}
    for edition in editions:
        eid = edition["id"]
        index_pages[eid] = build_edition_index(manifest, edition, stats)
        nav_block, nav_leaves = build_edition_nav(manifest, edition, problems, rendered)
        configs[eid] = build_edition_config(manifest, edition, nav_block)

        n_pages = len(rendered.get(eid, {}))
        expected = sum(1 for p in pages if eid in p.get("editions", []))
        if n_pages != expected:
            problems.add("%s: 生成页面数 %d != 清单条数 %d", eid, n_pages, expected)
        if nav_leaves != n_pages + 1:          # + index.md
            problems.add("%s: nav 条目数 %d != 页面数 %d（含首页）", eid, nav_leaves, n_pages + 1)
        if not index_pages[eid].strip():
            problems.add("%s: 首页内容为空", eid)
        elif not index_pages[eid].startswith("---\ntitle: "):
            problems.add("%s: 首页缺少 front matter", eid)
        for dest, content in rendered.get(eid, {}).items():
            if not content.strip():
                problems.add("%s/%s: 生成内容为空", eid, dest)
            elif not content.startswith("---\ntitle: "):
                problems.add("%s/%s: 缺少 front matter", eid, dest)

    # per-page edition switcher links live in the front matter (top bar)
    attach_edition_links(manifest, rendered, index_pages)

    # hard math gate: render every edition page with the project's own config
    math_pages = {}
    for edition in editions:
        eid = edition["id"]
        for dest, content in rendered.get(eid, {}).items():
            math_pages["%s/%s" % (eid, dest)] = content
        math_pages["%s/%s" % (eid, manifest["site"]["index"])] = index_pages[eid]
    verify_math_rendering(math_pages, problems, stats)

    if problems:
        print("构建校验失败（%d 处）：" % len(problems), file=sys.stderr)
        for problem in problems:
            print("  ! " + problem, file=sys.stderr)
        return 1

    total = sum(len(rendered[eid]) for eid in edition_ids)
    print("清单校验通过：%d 个源文件 -> %d 个版本共 %d 个页面 + %d 个版本首页"
          % (len({p["src"] for p in pages}), len(edition_ids), total, len(edition_ids)))
    for edition in editions:
        eid = edition["id"]
        print("  %-18s %2d 页 + 首页（nav %d 条）"
              % (eid, len(rendered[eid]), len(rendered[eid]) + 1))
    print("  剔除署名行 %d 行 · 列表前补空行 %d 处 · 修正公式块 %d 处（其中重排缩进 %d 处）"
          " · 修正 setext 隐患 %d 处"
          " · 去掉封面 H1 %d 个"
          % (stats["credits"], stats["lists"], stats["math"], stats["indent"],
             stats["breaks"], stats["covers"]))
    print("  数学渲染校验：$$ 对 %d 个 -> display 公式块 %d 个 / 行内公式 %d 个（<pre> 内无 $$）"
          % (stats["math_pairs"], stats["math_display"], stats["math_inline"]))
    print("  首个 H1 -> 标题 %d 个 · 其余 H1 降级 %d 个 · 拆分章节 %d 个 · 去重 </body></html> %d 处"
          " · 合并重复分隔线 %d 处"
          % (stats["h1_titles"], stats["demoted"], stats["splits"], stats["dedup_body"],
             stats["rules"]))

    if CHECK_ONLY:
        print("--check：只校验，未写任何文件")
        return 0

    stage_editions(manifest, rendered, artifacts, index_pages, configs)
    print("Done. 下一步：python tools/build_site.py（逐版 mkdocs build --strict 并组装 site/）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
