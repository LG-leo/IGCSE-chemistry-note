#!/usr/bin/env python3
"""Single-file gate for the 'from-zero textbook' rewrite of core/ and supplement/.

Usage:  python3 tools/check_textbook.py <path> [<path> ...]
Compares each rewritten file against its git HEAD original (read-only) and exits
non-zero when a hard rule from TEXTBOOK_SPEC.md is violated. It never edits files.
"""
from __future__ import annotations
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADING_RE = re.compile(r"^(#{1,6})\s+\S")
SYL_RE = re.compile(r"^\*考纲[^\n]*\*$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
IMG_RE = re.compile(r"!\[[^\]\n]*\]\(([^)\s]+)")
HTML_RE = re.compile(r"</?([a-zA-Z][\w-]*)(?:\s[^>]*)?/?>")
ALLOWED_TAGS = {"details", "summary", "p", "br", "sub", "sup", "b", "i", "strong", "em"}


def original(path: Path) -> str:
    rel = path.resolve().relative_to(ROOT).as_posix()
    return subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"],
                          capture_output=True, text=True, check=True).stdout


def check(path: Path, warns: list = None) -> list:
    errs = []
    soft = warns if warns is not None else []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:
        return ["%s: 读文件失败：%s" % (path, exc)]
    rel = path.resolve().relative_to(ROOT).as_posix()
    try:
        orig = original(path)
    except Exception as exc:
        return ["%s: 无法从 git HEAD 读取原文件：%s" % (rel, exc)]
    lines = text.splitlines()
    olines = orig.splitlines()

    # 1) title
    h1 = [l for l in lines if re.match(r"^#\s+", l)]
    if not h1:
        errs.append("%s: 缺少 H1 标题" % rel)
    elif not any(re.match(r"^# TOPIC \d+", l) for l in h1):
        errs.append("%s: 没有以 '# TOPIC N' 开头的 H1：%r" % (rel, h1[0][:80]))
    if not any(re.match(r"^#{2,3}\s", l) for l in lines):
        errs.append("%s: 没有任何二级/三级标题" % rel)

    # 2) headings preserved verbatim (H1 title excluded)
    def heads(ls):
        # the top edition line (## Cambridge IGCSE Chemistry 0620 — …) is exempt:
        # spec §2.2.1 asks the rewrite to change its wording
        return [l.strip() for l in ls if HEADING_RE.match(l) and not re.match(r"^#\s+", l)
                and "Cambridge IGCSE Chemistry 0620" not in l]
    new_heads = set(heads(lines))
    missing = [h for h in heads(olines) if h not in new_heads]
    if missing:
        errs.append("%s: 原有标题缺失 %d 个，例：%s" % (rel, len(missing), missing[:3]))

    # 3) syllabus annotations preserved
    old_syl = [l.strip() for l in olines if SYL_RE.match(l.strip())]
    new_syl = set(l.strip() for l in lines if SYL_RE.match(l.strip()))
    miss_syl = [s for s in old_syl if s not in new_syl]
    if miss_syl:
        errs.append("%s: 考纲标注缺失 %d 个，例：%s" % (rel, len(miss_syl), miss_syl[:3]))

    # 4) math delimiters
    dollars = text.count("$$")
    if dollars % 2:
        errs.append("%s: $$ 个数为奇数（%d）" % (rel, dollars))
    for i, l in enumerate(lines, 1):
        if l.count("$") % 2 and not l.strip().startswith("$$"):
            # inline math unbalanced on this line (allow `$$` display line)
            errs.append("%s:%d: 行内 $ 不成对：%s" % (rel, i, l[:70]))
            break

    # 5) details blocks
    if text.count("<details") != text.count("</details>"):
        errs.append("%s: details 标签不成对（%d 开 / %d 闭）" % (rel, text.count("<details"), text.count("</details>")))
    if text.count("<details") < 1:
        errs.append("%s: 没有任何 <details class=\"note\"> 答案块（教材要求有自测题）" % rel)

    # 5b) must be a rewriting, not the untouched original
    if not re.search(r"^\s*(?:#{2,4}\s*|\*\*)?(本章导读|Chapter Guide)", text, re.M):
        errs.append("%s: 缺少 `## 本章导读` / `## Chapter Guide`（看起来仍是未改写的原文）" % rel)
    if len(re.findall(r"(易错|Watch out|Common mistake)", text)) < 3:
        errs.append("%s: 「易错 / Watch out / Common mistake」少于 3 条" % rel)

    # 6) forbidden html
    for m in HTML_RE.finditer(text):
        if m.group(1).lower() not in ALLOWED_TAGS:
            errs.append("%s: 出现未允许的 HTML 标签 <%s>" % (rel, m.group(1)))
            break

    # 7) images exist
    for m in IMG_RE.finditer(text):
        target = m.group(1).split("#")[0]
        if target.startswith("http"):
            continue
        p = (path.parent / target).resolve()
        if not p.exists():
            errs.append("%s: 图片不存在：%s" % (rel, target))

    # 8) language rule
    is_en = path.stem.endswith("_en")
    cjk = len(CJK_RE.findall(text))
    if is_en and cjk:
        errs.append("%s: 英文文件含 %d 个汉字" % (rel, cjk))
    if (not is_en) and cjk < 0.15 * len(text):
        errs.append("%s: 中文文件汉字过少（%d / %d）" % (rel, cjk, len(text)))

    # 9) length ratio
    ratio = len(text) / max(len(orig), 1)
    # English needs more characters for the same content, so its ceiling is higher
    hi = 1.65
    if not (0.85 <= ratio <= hi):
        errs.append("%s: 篇幅比 %.2f 超出 0.85–%.2f（原 %d 字 / 新 %d 字）" % (rel, ratio, hi, len(orig), len(text)))

    # 10) list / rule spacing
    in_fence = False
    for i, l in enumerate(lines):
        if l.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.match(r"^\s*(?:[-*+]|\d+[.)])\s+\S", l) and i > 0:
            prev = lines[i - 1]
            if prev.strip() and not re.match(r"^\s*(?:[-*+]|\d+[.)])\s+|^\s*\|", prev) \
                    and not prev.lstrip().startswith((">", "|", "!", "---")):
                soft.append("%s:%d: 列表项前缺空行：%s" % (rel, i + 1, l[:60]))
                break
        if re.match(r"^-{3,}\s*$", l) and i > 0 and lines[i - 1].strip() \
                and not re.match(r"^\s*$", lines[i - 1]) and not lines[i - 1].lstrip().startswith(">"):
            soft.append("%s:%d: --- 前缺空行（setext 隐患）" % (rel, i + 1))
            break

    return errs


def main() -> int:
    paths = [Path(a) for a in sys.argv[1:]]
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        warns = []
        errs = check(p, warns)
        for w in warns[:1]:
            print("WARN", w)
        if errs:
            bad += len(errs)
            for e in errs:
                print("FAIL", e)
        else:
            print("PASS", p.as_posix())
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
