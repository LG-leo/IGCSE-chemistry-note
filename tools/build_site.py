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
    editions = manifest["editions"]
    base_name = manifest["site"]["name"]
    repo = manifest["site"]["repo"]
    cards = []
    for ed in editions:
        cards.append(
            '      <a class="card" href="{id}/">\n'
            '        <span class="badge">{lang}</span>\n'
            '        <h2>{title}</h2>\n'
            '        <p>{desc}</p>\n'
            '        <span class="go">进入 / Open →</span>\n'
            '      </a>'.format(
                id=html.escape(ed["id"]),
                lang=html.escape(ed["docs_lang"] == "cn" and "中文" or "English"),
                title=html.escape(ed["card_title"]),
                desc=html.escape(ed["card_desc"]),
            )
        )
    return """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{site_name} · Core / Supplement · 中文 / English</title>
  <meta name="description" content="Cambridge IGCSE Chemistry 0620 (2026–2028) 笔记：Core 核心版与 Supplement 完整版，中文与 English 各一个独立站点。">
  <link rel="icon" type="image/svg+xml" href="core-chinese/assets/images/favicon.svg">
  <style>
    :root {{
      color-scheme: light dark;
      --bg: #f4f7f7;
      --fg: #17252a;
      --muted: #5b6b6f;
      --card: #ffffff;
      --line: #dbe5e5;
      --accent: #00897b;
      --accent-soft: #e0f2f1;
      --shadow: 0 10px 30px rgba(0, 60, 55, .10);
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #0f1719;
        --fg: #e6f0ef;
        --muted: #9fb3b1;
        --card: #182326;
        --line: #2a3a3d;
        --accent: #4dd0c4;
        --accent-soft: #16302e;
        --shadow: 0 10px 30px rgba(0, 0, 0, .35);
      }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      background: var(--bg);
      color: var(--fg);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
        "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif;
      line-height: 1.6;
      display: flex;
      flex-direction: column;
    }}
    main {{ width: min(1080px, 100%); margin: 0 auto; padding: 64px 24px 40px; flex: 1; }}
    header {{ text-align: center; margin-bottom: 40px; }}
    header .flask {{ width: 56px; height: 56px; color: var(--accent); }}
    h1 {{ font-size: clamp(1.7rem, 4vw, 2.5rem); margin: 12px 0 8px; letter-spacing: -.01em; }}
    header p {{ color: var(--muted); margin: 0; font-size: 1.02rem; }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 20px;
      margin: 36px 0 28px;
    }}
    @media (max-width: 720px) {{ .grid {{ grid-template-columns: 1fr; }} main {{ padding-top: 40px; }} }}
    .card {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 26px 26px 22px;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 16px;
      box-shadow: var(--shadow);
      color: inherit;
      text-decoration: none;
      transition: transform .15s ease, border-color .15s ease;
    }}
    .card:hover, .card:focus-visible {{ transform: translateY(-3px); border-color: var(--accent); outline: none; }}
    .badge {{
      align-self: flex-start;
      padding: 2px 10px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: .78rem;
      font-weight: 600;
      letter-spacing: .04em;
    }}
    .card h2 {{ margin: 4px 0 0; font-size: 1.35rem; }}
    .card p {{ margin: 0; color: var(--muted); flex: 1; }}
    .go {{ color: var(--accent); font-weight: 600; margin-top: 10px; }}
    .note {{
      text-align: center;
      color: var(--muted);
      font-size: .92rem;
      margin: 8px auto 0;
      max-width: 720px;
    }}
    footer {{
      text-align: center;
      color: var(--muted);
      font-size: .84rem;
      padding: 24px 16px 36px;
      border-top: 1px solid var(--line);
      margin-top: 32px;
    }}
    footer a {{ color: var(--accent); text-decoration: none; }}
    footer a:hover {{ text-decoration: underline; }}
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
      <p>Core 核心版 · Supplement 完整版 · 中文 / English · 四个独立站点</p>
    </header>
    <section class="grid" aria-label="选择版本 / Choose an edition">
{cards}
    </section>
    <p class="note">每个版本都有独立首页、独立侧栏导航与独立搜索索引，只包含该版本（Core 或 Supplement、中文或 English）的内容。<br>
      Each edition is a self-contained site with its own home page, navigation and search index.</p>
  </main>
  <footer>
    Cambridge IGCSE Chemistry 0620 (2026–2028) · 开源笔记 ·
    <a href="{repo}">GitHub 仓库</a> · © 2026 Leo Yang · CC BY-NC-SA 4.0
  </footer>
</body>
</html>
""".format(cards="\n".join(cards), repo=html.escape(repo), site_name=html.escape(base_name))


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
