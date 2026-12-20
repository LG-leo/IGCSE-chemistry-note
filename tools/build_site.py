#!/usr/bin/env python3
"""Build the four edition sites and assemble the deployable ``site/`` tree.

Pipeline (run from the repository root, with dependencies installed):

  1. ``python tools/build_docs.py`` stages ``build/editions/<id>/docs`` and writes
     one child MkDocs config per edition,
  2. for each edition (``core-chinese``, ``supplement-chinese``, ``core-english``,
     ``supplement-english``) runs ``mkdocs build --strict -f <child config>``,
  3. copies the four built sites into ``site/<id>/``,
  4. writes the root portal page ``site/index.html`` (links to the four editions),
  5. writes meta-refresh redirect stubs for the old pre-split URLs
     (``/cn/...``, ``/en/...``, ``/extras/...``) so existing links keep working.

The result is a single static tree ready for GitHub Pages (``gh-pages`` branch,
the whole ``site/`` directory).  Each edition is an independent MkDocs site with
its own home page, navigation and search index.
"""
from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
EDITIONS_ROOT = BUILD / "editions"
SITE = ROOT / "site"
MANIFEST_PATH = ROOT / "tools" / "pages.json"

TOPIC_SLUGS = ["topic%d" % n for n in range(1, 13)] + ["ao2", "handbook"]


def run(cmd: list) -> None:
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, cwd=str(ROOT), check=True)


def dir_size(path: Path) -> int:
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file())


def portal_html(manifest: dict) -> str:
    """Clean landing page: Core/Supplement × 中文/English table + 考纲和资料."""
    editions = {ed["id"]: ed for ed in manifest["editions"]}
    pages_by_dest = {}
    for page in manifest["pages"]:
        pages_by_dest.setdefault(page["dest"], []).append(page)
    artifact_editions = {a["dest"]: set(a.get("editions", []))
                         for a in manifest.get("artifacts", [])}

    def page_exists(eid: str, dest: str) -> bool:
        if dest in artifact_editions:
            return eid in artifact_editions[dest]
        return any(eid in p.get("editions", []) for p in pages_by_dest.get(dest, []))

    def page_href(eid: str, dest: str) -> str:
        if dest.endswith(".html"):
            return "%s/%s" % (eid, dest)
        return "%s/%s/" % (eid, dest[:-3])

    def enter_cell(eid: str, main: str, go: str) -> str:
        ed = editions[eid]
        return (
            '<a class="enter" href="%s/">'
            '<span class="enter-main">%s</span>'
            '<span class="enter-sub">%s</span>'
            '<span class="enter-go">%s</span>'
            '</a>'
            % (html.escape(eid), html.escape(main),
               html.escape(ed["card_desc"]), html.escape(go))
        )

    edition_rows = [
        (
            "Core", "Core 核心版", "只含考纲 Core 条款 · 12 个主题",
            "core-chinese", "中文版", "进入 →",
            "core-english", "English", "Enter →",
        ),
        (
            "Supplement", "Supplement 完整版", "Core + Supplement 完整版 · 12 个主题",
            "supplement-chinese", "中文版", "进入 →",
            "supplement-english", "English", "Enter →",
        ),
    ]
    edition_html = []
    for tag, name, note, cn_id, cn_main, cn_go, en_id, en_main, en_go in edition_rows:
        edition_html.append(
            '        <tr>\n'
            '          <th scope="row" class="edition-name">\n'
            '            <span class="ed-tag ed-tag--%s">%s</span>\n'
            '            <span class="ed-title">%s</span>\n'
            '            <span class="ed-note">%s</span>\n'
            '          </th>\n'
            '          <td>%s</td>\n'
            '          <td>%s</td>\n'
            '        </tr>' % (
                tag.lower(), html.escape(tag), html.escape(name), html.escape(note),
                enter_cell(cn_id, cn_main, cn_go), enter_cell(en_id, en_main, en_go),
            )
        )

    resource_rows = [
        (
            "考纲与总览", "Syllabus & overview",
            [("extras/overview-cn.md", "考纲总览"),
             ("extras/condensed-cn.md", "考纲浓缩版"),
             ("extras/p2-p4-question-types.md", "Paper 2/4 题型地图")],
            [("extras/overview-en.md", "Syllabus overview"),
             ("extras/condensed-en.md", "Condensed syllabus")],
        ),
        (
            "框架与速查", "Framework & reference",
            [("ao2.md", "AO2 跨主题框架"),
             ("extras/ao2-exam-cn.md", "AO2 综合题框架"),
             ("handbook.md", "考试速查手册"),
             ("extras/key-points.md", "考点总清单")],
            [("ao2.md", "AO2 framework"),
             ("extras/ao2-exam-en.md", "AO2 question frameworks"),
             ("handbook.md", "Quick-reference handbook"),
             ("extras/key-points.md", "Key points checklist")],
        ),
        (
            "元素周期表", "Periodic table",
            [("extras/periodic-table.md", "元素周期表（考点版）"),
             ("extras/periodic-table-standalone.html", "交互式元素周期表")],
            [("extras/periodic-table.md", "Periodic table (exam)"),
             ("extras/periodic-table-standalone.html", "Interactive periodic table")],
        ),
        (
            "专项训练", "Skills drills",
            [("extras/mcq-traps-cn.md", "选择题陷阱 56 题"),
             ("extras/organic-deduction-cn.md", "有机推断专项"),
             ("extras/p6-mock-cn.md", "Paper 6 模拟卷")],
            [("extras/mcq-traps-en.md", "56 MCQ traps"),
             ("extras/organic-deduction-en.md", "Organic deduction"),
             ("extras/p6-mock-en.md", "Paper 6 mock exam")],
        ),
        (
            "答题语言", "Exam language",
            [("extras/exam-language.md", "答题语言（命令词与模板）")],
            [("extras/exam-language-en.md", "Exam language")],
        ),
    ]

    def chips(eid: str, items: list) -> str:
        out = []
        for dest, label in items:
            if page_exists(eid, dest):
                out.append('<a class="chip" href="%s">%s</a>' % (
                    html.escape(page_href(eid, dest)), html.escape(label)))
        return "".join(out) or '<span class="none">—</span>'

    resource_html = []
    for zh_cat, en_cat, cn_items, en_items in resource_rows:
        resource_html.append(
            '        <tr>\n'
            '          <th scope="row"><span lang="zh-CN">%s</span>'
            '<span class="res-cat-en" lang="en">%s</span></th>\n'
            '          <td>%s</td>\n'
            '          <td>%s</td>\n'
            '        </tr>' % (
                html.escape(zh_cat), html.escape(en_cat),
                chips("core-chinese", cn_items), chips("core-english", en_items),
            )
        )

    repo = html.escape(manifest["site"]["repo"])
    template = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>IGCSE Chemistry 0620 笔记 · Core / Supplement · 中文 / English</title>
  <meta name="description" content="Cambridge IGCSE Chemistry 0620 (2026–2028) 笔记：选择 Core / Supplement 与 中文 / English，并查看考纲和资料。">
  <link rel="icon" type="image/svg+xml" href="core-chinese/assets/images/favicon.svg">
  <style>
    :root {
      color-scheme: light dark;
      --bg: #f4f7f7;
      --fg: #17252a;
      --muted: #5b6b6f;
      --card: #ffffff;
      --line: #dbe5e5;
      --accent: #00897b;
      --accent-soft: #e0f2f1;
      --supp: #4f5bd5;
      --supp-soft: #eceefe;
      --shadow: 0 10px 30px rgba(0, 60, 55, .10);
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #0f1719;
        --fg: #e6f0ef;
        --muted: #9fb3b1;
        --card: #182326;
        --line: #2a3a3d;
        --accent: #4dd0c4;
        --accent-soft: #16302e;
        --supp: #9aa4ff;
        --supp-soft: #232743;
        --shadow: 0 10px 30px rgba(0, 0, 0, .35);
      }
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      background: var(--bg);
      color: var(--fg);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
        "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif;
      line-height: 1.6;
      display: flex;
      flex-direction: column;
    }
    main { width: min(1020px, 100%); margin: 0 auto; padding: 48px 20px 32px; flex: 1; }
    header { text-align: center; margin-bottom: 34px; }
    header .flask { width: 46px; height: 46px; color: var(--accent); }
    h1 { font-size: clamp(1.6rem, 4vw, 2.2rem); margin: 8px 0 6px; letter-spacing: -.01em; }
    header p { color: var(--muted); margin: 0; font-size: .98rem; }
    .section-head {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin: 30px 0 12px;
    }
    .section-head h2 { font-size: 1.18rem; margin: 0; }
    .section-head span { color: var(--muted); font-size: .86rem; }
    .panel {
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 16px;
      box-shadow: var(--shadow);
      overflow: hidden;
    }
    .table-scroll { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; text-align: left; }
    th, td { padding: 16px 18px; vertical-align: top; }
    thead th {
      font-size: .8rem;
      letter-spacing: .06em;
      text-transform: uppercase;
      color: var(--muted);
      background: rgba(127, 127, 127, .08);
      border-bottom: 1px solid var(--line);
      padding-top: 12px;
      padding-bottom: 12px;
    }
    tbody tr + tr > * { border-top: 1px solid var(--line); }
    tbody tr:hover { background: rgba(127, 127, 127, .05); }
    .edition-table thead th:first-child,
    .edition-table tbody th { width: 34%; }
    .edition-name { font-weight: 400; }
    .ed-tag {
      display: inline-block;
      padding: 1px 9px;
      border-radius: 999px;
      font-size: .74rem;
      font-weight: 700;
      letter-spacing: .04em;
      margin-right: 8px;
    }
    .ed-tag--core { background: var(--accent-soft); color: var(--accent); }
    .ed-tag--supplement { background: var(--supp-soft); color: var(--supp); }
    .ed-title { font-weight: 700; font-size: 1.05rem; }
    .ed-note { display: block; color: var(--muted); font-size: .86rem; margin-top: 4px; }
    .enter {
      display: flex;
      flex-direction: column;
      gap: 2px;
      height: 100%;
      padding: 12px 14px;
      border: 1px solid var(--line);
      border-radius: 12px;
      color: inherit;
      text-decoration: none;
      background: var(--card);
      transition: border-color .15s ease, transform .15s ease, box-shadow .15s ease;
    }
    .enter:hover, .enter:focus-visible {
      border-color: var(--accent);
      transform: translateY(-2px);
      box-shadow: 0 6px 16px rgba(0, 60, 55, .10);
      outline: none;
    }
    .enter-main { font-weight: 700; font-size: 1rem; }
    .enter-sub { color: var(--muted); font-size: .82rem; }
    .enter-go { color: var(--accent); font-weight: 600; font-size: .88rem; margin-top: 4px; }
    .resource-table { font-size: .9rem; min-width: 640px; }
    .resource-table thead th:first-child,
    .resource-table tbody th { width: 20%; white-space: nowrap; }
    .res-cat-en { display: block; color: var(--muted); font-size: .78rem; font-weight: 500; }
    .chip {
      display: inline-block;
      margin: 0 6px 6px 0;
      padding: 3px 10px;
      border-radius: 999px;
      border: 1px solid var(--line);
      color: inherit;
      text-decoration: none;
      font-size: .84rem;
      background: var(--bg);
      transition: border-color .15s ease, color .15s ease, background-color .15s ease;
    }
    .chip:hover, .chip:focus-visible {
      border-color: var(--accent);
      color: var(--accent);
      background: var(--accent-soft);
      outline: none;
    }
    .none { color: var(--muted); }
    .note {
      text-align: center;
      color: var(--muted);
      font-size: .88rem;
      margin: 22px auto 0;
      max-width: 720px;
    }
    footer {
      text-align: center;
      color: var(--muted);
      font-size: .84rem;
      padding: 22px 16px 34px;
      border-top: 1px solid var(--line);
      margin-top: 28px;
    }
    footer a { color: var(--accent); text-decoration: none; }
    footer a:hover { text-decoration: underline; }
    @media (max-width: 640px) {
      main { padding: 32px 16px 24px; }
      th, td { padding: 12px; }
      .edition-table thead { display: none; }
      .edition-table, .edition-table tbody, .edition-table tr,
      .edition-table th, .edition-table td { display: block; width: 100%; }
      .edition-table tbody tr + tr { border-top: 1px solid var(--line); }
      .edition-table tbody th { padding-bottom: 4px; border: none; }
      .edition-table tbody td { padding: 5px 12px 12px; border: none; }
      .edition-table tbody tr:hover { background: transparent; }
    }
  </style>
</head>
<body>
  <main>
    <header>
      <svg class="flask" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"
           stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M9 3h6"/><path d="M10 3v6.2L4.8 18a2 2 0 0 0 1.8 3h10.8a2 2 0 0 0 1.8-3L14 9.2V3"/>
        <path d="M7.5 15h9"/>
      </svg>
      <h1>IGCSE Chemistry 0620 笔记</h1>
      <p>Cambridge IGCSE Chemistry 0620 (2026–2028) · Core &amp; Supplement · 中文 / English</p>
    </header>

    <section aria-labelledby="editions-title">
      <div class="section-head">
        <h2 id="editions-title">选择版本 / Choose an edition</h2>
        <span>四个独立站点，各有独立首页、导航与搜索</span>
      </div>
      <div class="panel">
        <table class="edition-table">
          <thead>
            <tr><th scope="col">版本 / Edition</th><th scope="col">中文</th><th scope="col">English</th></tr>
          </thead>
          <tbody>
__EDITION_ROWS__
          </tbody>
        </table>
      </div>
    </section>

    <section aria-labelledby="resources-title">
      <div class="section-head">
        <h2 id="resources-title">考纲和资料 / Syllabus &amp; resources</h2>
        <span>跨版本通用的考纲整理、速查手册与专项练习</span>
      </div>
      <div class="panel">
        <div class="table-scroll">
          <table class="resource-table">
            <thead>
              <tr><th scope="col">分类 / Category</th><th scope="col">中文资料</th><th scope="col">English</th></tr>
            </thead>
            <tbody>
__RESOURCE_ROWS__
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <p class="note">每个版本只包含该版本（Core 或 Supplement、中文或 English）的主题笔记，页面顶部可随时切换版本。</p>
  </main>
  <footer>
    Cambridge IGCSE Chemistry 0620 (2026–2028) · 开源笔记 ·
    <a href="__REPO__">GitHub 仓库</a> · © 2026 Leo Yang · CC BY-NC-SA 4.0
  </footer>
</body>
</html>
"""
    return (template
            .replace("__EDITION_ROWS__", "\n".join(edition_html))
            .replace("__RESOURCE_ROWS__", "\n".join(resource_html))
            .replace("__REPO__", repo))


def not_found_html(manifest: dict) -> str:
    name = html.escape(manifest["site"]["name"])
    return """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>404 · {name}</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
      "Microsoft YaHei", sans-serif; display: grid; place-items: center; min-height: 100vh;
      margin: 0; background: #f4f7f7; color: #17252a; text-align: center; }}
    @media (prefers-color-scheme: dark) {{
      body {{ background: #0f1719; color: #e6f0ef; }}
      a {{ color: #4dd0c4; }}
    }}
    a {{ color: #00897b; }}
  </style>
</head>
<body>
  <div>
    <h1>404</h1>
    <p>页面不存在 / Page not found.</p>
    <p><a href="/{base_path}/">返回首页 / Back to home</a></p>
  </div>
</body>
</html>
""".format(name=name, base_path=manifest["site"]["base_url"].rstrip("/").rsplit("/", 1)[-1])


def write_redirect(stub_file: Path, target_path: Path, canonical_url: str) -> None:
    """Write a meta-refresh + JS redirect stub from ``stub_file`` to ``target_path``."""
    stub_file.parent.mkdir(parents=True, exist_ok=True)
    rel = os.path.relpath(target_path, stub_file.parent).replace(os.sep, "/")
    if target_path.is_dir() and not rel.endswith("/"):
        rel += "/"
    stub_file.write_text(
        '<!doctype html>\n<html lang="zh">\n<head>\n<meta charset="utf-8">\n'
        '<title>Redirecting…</title>\n'
        '<link rel="canonical" href="%s">\n'
        '<meta http-equiv="refresh" content="0; url=%s">\n'
        '<script>location.replace("%s");</script>\n'
        '</head>\n<body>This page has moved: <a href="%s">%s</a></body>\n</html>\n'
        % (html.escape(canonical_url, quote=True), rel, rel, rel, rel),
        encoding="utf-8",
    )


def write_legacy_redirects(manifest: dict) -> int:
    """301-ish stubs for the old unified-site URLs (cn/…, en/…, extras/…)."""
    base = manifest["site"]["base_url"].rstrip("/") + "/"
    pages = manifest["pages"]
    count = 0

    def add_dir_redirect(old_dir: str, new_dir: str) -> None:
        nonlocal count
        stub = SITE / old_dir / "index.html"
        target = SITE / new_dir.rstrip("/")
        canonical = base + new_dir.strip("/") + "/"
        write_redirect(stub, target, canonical)
        count += 1

    for slug in TOPIC_SLUGS:
        add_dir_redirect("cn/core/%s" % slug, "core-chinese/%s/" % slug)
        add_dir_redirect("cn/%s" % slug, "supplement-chinese/%s/" % slug)
        add_dir_redirect("en/core/%s" % slug, "core-english/%s/" % slug)
        add_dir_redirect("en/%s" % slug, "supplement-english/%s/" % slug)

    preferred = ["supplement-chinese", "supplement-english", "core-chinese", "core-english"]
    for entry in pages:
        dest = entry["dest"]
        if not dest.startswith("extras/"):
            continue
        stem = Path(dest).stem
        target_edition = next(e for e in preferred if e in entry.get("editions", []))
        add_dir_redirect("extras/%s" % stem, "%s/extras/%s/" % (target_edition, stem))

    for artifact in manifest.get("artifacts", []):
        dest = artifact["dest"]          # extras/periodic-table-standalone.html
        target_edition = next(e for e in preferred if e in artifact.get("editions", []))
        stub = SITE / dest
        target = SITE / target_edition / dest
        write_redirect(stub, target, base + "%s/%s" % (target_edition, dest))
        count += 1
    return count


def main() -> int:
    if not MANIFEST_PATH.exists():
        print("ERROR: 找不到 %s" % MANIFEST_PATH, file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    editions = manifest["editions"]

    # 1) stage docs/ and child configs for every edition
    run([sys.executable, str(ROOT / "tools" / "build_docs.py")])

    # 2) build each edition strictly
    for edition in editions:
        eid = edition["id"]
        config = EDITIONS_ROOT / eid / "mkdocs.yml"
        if not config.exists():
            print("ERROR: 缺少生成的配置 %s（先运行 tools/build_docs.py）" % config, file=sys.stderr)
            return 1
        print("\n=== building edition: %s ===" % eid, flush=True)
        run([sys.executable, "-m", "mkdocs", "build", "--strict", "-f", str(config)])
        built = EDITIONS_ROOT / eid / "site"
        if not (built / "index.html").exists():
            print("ERROR: %s 构建结果缺少 index.html" % eid, file=sys.stderr)
            return 1

    # 3) assemble site/<edition>/ + root portal + redirects
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True, exist_ok=True)
    for edition in editions:
        eid = edition["id"]
        shutil.copytree(EDITIONS_ROOT / eid / "site", SITE / eid)
        print("  assembled site/%s  (%.1f MB)" % (eid, dir_size(SITE / eid) / 1e6))

    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    (SITE / "index.html").write_text(portal_html(manifest), encoding="utf-8")
    (SITE / "404.html").write_text(not_found_html(manifest), encoding="utf-8")
    redirects = write_legacy_redirects(manifest)

    print("\nroot portal: site/index.html (4 editions, %d legacy redirects, %.1f MB total)"
          % (redirects, dir_size(SITE) / 1e6))
    print("Done. Deploy ./site to the gh-pages branch.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
