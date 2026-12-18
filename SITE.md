# 网站构建与部署 / Site build & deploy

在线地址：<https://lg-leo.github.io/IGCSE-chemistry-note/>

站点用 **MkDocs Material** 生成。内容源分三处：`core/`（`IG_CHEM_CAIE1..12_*`，只含 Core 条款的
Core 核心版）、`supplement/`（文件名相同，Core + Supplement 完整版）以及仓库根目录的其余源 `.md`
（`IG_CHEM_CAIE*` 已不在根目录：主题笔记只在上述两个文件夹；根目录留 `IG_CAIE_CHEMISTRY_*`、
`CAIE_AO2*.md`、`CAIE_(CN|EN)summerize_syllabus.md`、`periodic_table_IGCSE.md` 等）。
`docs/` 下的网页由脚本生成，**不要手改**。与姊妹仓库 `IGCSE-Biology_CUP_CAIE-Note` 同一套做法。

规模（`python tools/build_docs.py --check` 的实测输出）：**67 个源文件 → 69 个页面 + 首页**，
nav 70 条（69 页 + 首页），`site/` 约 17 MB。

## 目录职责

| 路径 | 作用 |
|---|---|
| `mkdocs.yml` | 站点配置：Material 主题（teal 主色，明暗双 palette）、搜索（`lang: en + zh`）、`pymdownx.arithmatex`、本地 MathJax、`exclude_docs`（`*.pdf`、`*.docx`、`README.md`、`SITE.md`）；`>>> nav` 与 `<<< nav` 两个标记之间的导航块由脚本整段重写 |
| `tools/build_docs.py` | 唯一生成入口：读清单 → 剔署名行 → 拆主题 1 的考纲总览 → 修 setext 隐患 → 首个 H1 变标题、其余 H1 降 H2 → 解包内嵌 HTML 周期表 → 重写 `docs/index.md` 与 nav → 复制 `assets/`；图片链接会按目标页嵌套深度重算（`../../assets/…`） |
| `tools/pages.json` | 发布清单：源文件 → 目标页、nav 标签、hreflang 配对、排除清单。文件名不规则，必须显式维护 |
| `core/` | **Core 核心版**源文件：`IG_CHEM_CAIE1..12_{cn,en}.md`，只含考纲 Core 条款；对应网页 `cn/core/topic1…12.md`、`en/core/topic1…12.md` |
| `supplement/` | **Supplement 完整版**（Core + Supplement）源文件：`IG_CHEM_CAIE1..12_{cn,en}.md`；对应网页沿用旧地址 `cn/topic1…12.md`、`en/topic1…12.md` |
| `hooks/hreflang.py` | 给 `{cn,en}/<slug>/` 与 `{cn,en}/core/<slug>/` 成对页面互发 `hreflang`（`topic1…12`、`ao2`、`handbook`），保留版本路径段；`try/except` 兜底，任何异常都不让构建失败 |
| `overrides/main.html` | 在 `extrahead` 补 `keywords` / Open Graph / Twitter card 标签 |
| `assets/images/favicon.svg` | 站点图标（锥形瓶，teal `#009688`）；`assets/` 整目录复制到 `docs/assets/` |
| `assets/js/mathjax-config.js`、`assets/vendor/mathjax/tex-svg.js` | 本地托管的 MathJax（2.1 MB，不走 CDN） |
| `periodic_table_IGCSE.md` | 考点版周期表 → `docs/extras/periodic-table.md` |
| `periodic table of the elements.html` | 交互式周期表的源文件（正文就是一整段 HTML 代码块）→ 解包成 `docs/extras/periodic-table-standalone.html`，**不进 nav**，只从首页和 `periodic-table` 页跳转 |
| `docs/` | **生成产物**：`docs/cn/`、`docs/en/`、`docs/extras/`、`docs/assets/` 已 gitignore |
| `site/` | `mkdocs build` 输出，已 gitignore |
| `_backup/`、`Translate from md to word/` | 历史备份与 DOCX 转换脚本，不参与构建 |

## 本地构建

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python tools/build_docs.py          # 生成 docs/{cn,en,extras} + docs/index.md，重写 mkdocs.yml 的 nav
mkdocs build --strict               # 产出 site/
mkdocs serve                        # 本地预览 http://127.0.0.1:8000
```

`python tools/build_docs.py --check` 只做校验、不写文件；CI 在建站前会先跑它一次。
依赖见 `requirements.txt`（mkdocs 1.6+、mkdocs-material 9.6+、pymdown-extensions 10.7+、jieba）；
CI 用 Python 3.12，本机 3.9 也能跑。

## 站点页面清单 / Pages

| 分组 | 页面 | 来源 |
|---|---|---|
| 首页 | `index.md`（`hide: navigation, toc`，网格卡片） | 脚本生成 |
| 中文笔记 · Core 核心版 | `cn/core/topic1…12.md` | `core/IG_CHEM_CAIE1..12_cn.md` |
| 中文笔记 · Supplement 完整版 | `cn/topic1…12.md` | `supplement/IG_CHEM_CAIE1..12_cn.md` |
| 中文笔记 · 跨主题框架与手册 | `cn/ao2.md`、`cn/handbook.md` | `IG_CHEM_EXAM_AO2_cn.md`、`IG_CHEM_EXAM_HANDBOOK_cn.md` |
| English Notes · Core Edition | `en/core/topic1…12.md` | `core/IG_CHEM_CAIE1..12_en.md` |
| English Notes · Supplement Complete Edition | `en/topic1…12.md` | `supplement/IG_CHEM_CAIE1..12_en.md` |
| English Notes · framework & handbook | `en/ao2.md`、`en/handbook.md` | `IG_CHEM_EXAM_AO2_en.md`、`IG_CHEM_EXAM_HANDBOOK_en.md` |
| 考纲与总览 | `extras/overview-cn.md`、`extras/overview-en.md` | 从 `supplement/IG_CHEM_CAIE1_cn/en.md` 拆出的「📋 考纲综合整理 / 📋 Syllabus Overview」整段（拆完后 topic1 从 `TOPIC 1` 开始） |
| 考纲与总览 | `extras/condensed-cn.md`、`extras/condensed-en.md` | `CAIE_(CN)summerize_syllabus.md`、`CAIE_(EN)summerize_syllabus.md` |
| 考纲与总览 | `extras/key-points.md` | `IG_CAIE_CHEMISTRY_KEY_POINT.md`（双语单页） |
| 考纲与总览 | `extras/periodic-table.md` | `periodic_table_IGCSE.md`（页首由脚本插入两个按钮，指向 standalone 版） |
| 考纲与总览 | `extras/periodic-table-standalone.html` | `periodic table of the elements.html`，原样解包发布 |
| 专项训练 | `extras/mcq-traps-{cn,en}.md` | `IG_CAIE_CHEMISTRY_MCQ_TRAPS_{cn,en}.md` |
| 专项训练 | `extras/organic-deduction-{cn,en}.md` | `IG_CAIE_CHEMISTRY_ORGANIC_DEDUCTION_{cn,en}.md` |
| 专项训练 | `extras/p6-mock-{cn,en}.md` | `IG_CAIE_CHEMISTRY_P6_MOCK_{cn,en}.md` |
| 专项训练 | `extras/p2-p4-question-types.md` | `IGCSE_Chemistry_0620_P2_P4_question_types.md`（Paper 2/4 题型地图，21 段 → 官方 12 Topic） |
| 专项训练 | `extras/ao2-exam-{cn,en}.md` | `CAIE_AO2.md`、`CAIE_AO2_EN.md` |
| 答题语言 | `extras/exam-language.md`、`extras/exam-language-en.md` | `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md`、`IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_en.md` |

## 部署（操作步骤）

本仓库**还没有**上线过：`gh-pages` 分支不存在，Pages 设置也没动过。第一次上线按这四步做：

1. 仓库 → Settings → Pages → **Source 选 `Deploy from a branch`**，Branch 选 **`gh-pages`**、目录 **`/ (root)`**。
2. 确认 `.github/workflows/build-deploy.yml` 存在，且 Actions 已启用（Settings → Actions → General）。
3. push 到 `main`，等 workflow 跑完：checkout → setup-python 3.12 → `pip install -r requirements.txt`
   → `python tools/build_docs.py --check` → `python tools/build_docs.py` → `mkdocs build --strict`
   → `peaceiris/actions-gh-pages@v4` 把 `site/` 推到 **`gh-pages`**（`force_orphan: true`，不污染主分支历史）。
4. 打开 <https://lg-leo.github.io/IGCSE-chemistry-note/>，抽查：侧栏导航、中英两版互相跳转、
   一页公式、一次搜索。

`gh-pages` 分支由 CI 覆写，**不要手工改它**；要改内容请改 `core/`、`supplement/` 或根目录的源文件后 push 到 `main`。

## 构建期硬约束

`tools/build_docs.py` 先收集所有问题再一次报错（不在第一处就崩），以下任一不满足即退出码 1：

- **清单层**：`tools/pages.json` 的 `dest` 不能重复、必须是 `.md`、不能自己定义 `index.md`（首页是生成的）、
  `group` 必须是 nav 里声明过的分组。
- **源文件层**：清单里的每个源文件都必须存在且非空。
- **产物层**：生成页面数必须等于清单里的页面数（当前 69 页；清单 67 个源文件，其中主题 1 的 CN / EN 各额外拆出 1 个 overview 页）；nav 叶子数必须等于页面数 + 1（含首页）；
  每页非空、且以 `---\ntitle: ` 开头的 front matter 开始。
- **一页一 H1**：封面式 H1（`Cambridge IGCSE Chemistry 0620 …`）直接丢弃；其余第一个 H1 抽成 front matter
  `title` 并从正文移除；**其他所有 H1 一律降为 H2，不继续向下级联**——保证每页只有一棵 heading 树。
- **`---` 上方必须留空行**：一行文字紧接下一行 `---`，python-markdown 会把 `---` 当成 setext 下划线，
  把上一段变成 `<h2>`、分隔线消失。`build_docs.py` 搬运时会自动补空行并在日志里报
  `修正 setext 隐患 N 处`，但**源文件本身也要改**——GitHub 上直接读源文件看到的是错的。
  清单里的源文件仍有若干处（行号随内容修订而变，**以 `build_docs.py --check` 的实时输出为准**，
  不要按本文档写死的行号去定位；多为 `> **结语**` 引用块紧接 `---`）。
- **去掉署名行**：`这份笔记由 LG-leo 整理和维护`、`我的其他课程笔记`、`This note is maintained by`、
  `Check out my other notes` / `My other notes` 等样板行在搬运时剔除，只在 README 保留。
- **数学必须渲染**：源码的 `$…$` / `$$…$$` 由 `pymdownx.arithmatex`（generic 模式）转成 `\(…\)` / `\[…\]`，
  交给本地 MathJax 渲染；构建后不得残留裸 `$$`，`\(…\)` 数量应与源码公式数同量级。
- **零外部资源**：页面运行时不请求任何外部域名；MathJax 本地托管，Material 字体走系统字体栈，不拉 Google Fonts。
- **`mkdocs build --strict` 必须绿**：断链、缺文件、未纳入 nav 的页面都算失败。
- **不进站点的文件**：`license.md`、
  `README.md`、`SITE.md`、`periodic table of the elements.html`（它只是 standalone 页的源）、
  `_backup/**`、`Translate from md to word/**`、`.venv/**`、`*.pdf`。

## 已知局限

- **多 H1 源文件被压平（仅剩主题 1）**：主题 4 的 `# Part 1/2` 与主题 1 的 `# I./II./III.` 已统一重构为
  `## 4.1`／`## 4.2` 与 `## N.x`，不再产生"部分与小节同级"的错位。现存的多 H1 只有主题 1 的
  「📋 考纲总览」区块——它会按设计被拆成独立页面，属预期行为。
- **仓库里有内容但站点上没有**：`license.md`（许可证正文）、`README.md` / `SITE.md`（仓库维护文档）、原始素材
  `periodic table of the elements.html`（只作为 standalone 页的源，本身不出页面）、
  `_backup/**`、`Translate from md to word/**`、以及所有 `*.pdf` / `*.docx`。
  想找这些文件请回 GitHub 仓库，站点搜索里搜不到。
- **考纲 PDF 未随仓库分发**：本仓库没有 Cambridge 0620 的 syllabus PDF（不重发版权文件），
  `exclude_docs` 也把 `*.pdf` / `*.docx` 排掉；考纲内容以 `CAIE_(CN|EN)summerize_syllabus.md`
  的浓缩整理和主题 1 里拆出的 overview 页呈现。
- **搜索索引偏大**：中文用 jieba 分词，两套版本共 69 页生成的
  `site/search/search_index.json` 约 **4.4 MB**，**首次点开搜索框时**才下载（不影响首屏）。
- **数学在客户端渲染**：本地托管的 `tex-svg.js` 约 **2.1 MB**（gzip 后约 0.66 MB），
  随首次打开含公式的页面加载；换来离线可用、国内无 CDN 依赖。公式多的页面在慢网络下会短暂看到
  LaTeX 源码。
- **整站体积约 17 MB**：MathJax 2.1 MB + 搜索索引 4.4 MB 占大头，其余是 69 页 HTML 与静态资源；
  移动端首次全量访问会偏重，但每页只加载自身 HTML + 一次 MathJax。
- **交互式周期表是"markdown 里塞 HTML"**：`extras/periodic-table-standalone.html` 自带 CSS，
  不受 Material 主题控制，也不参与中英切换与 hreflang 配对，nav 里没有它（只能从首页和
  `periodic-table` 页的两个按钮到达）。
- **许可证正文不在站点里**：CC BY-NC-SA 4.0 全文在 `license.md`，只在仓库可读；
  站点只在页脚写一行 `© 2026 Leo Yang · Licensed under CC BY-NC-SA 4.0`。
- **Core / Supplement 分版靠文件夹而非页面内筛选**：`core/` 只保留 Core 条款（Supplement-only 小节
  已删除、混合小节的 Supplement 部分已裁掉），`supplement/` 为完整版；站点静态生成，不提供页内
  "只看 Core"筛选，而是直接提供两套导航（`cn/core/…` 与 `cn/…`）。
- **交互式周期表只有 CSS 悬停提示**：`extras/periodic-table-standalone.html` 没有任何 JS，
  元素信息靠 `:hover` 的 tooltip 显示；触屏设备上等于看不到，源文件里也自己标注了
  "悬停效果仅在 HTML 版本中支持"。
- **首页卡片的摘要由正文自动截取**：个别页面会抽到一句"半截话"（如 `en/topic4` 的 description 取到了
  `This definition embodies three key elements:`），在首页卡片上读起来突兀；要改需在源文件首段补一句概括性的话。
