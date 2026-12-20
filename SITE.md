# 网站构建与部署 / Site build & deploy

在线入口：<https://lg-leo.github.io/IGCSE-chemistry-note/>（根入口页，四张卡片进入四个独立站点）

站点按 **版本 × 语言** 拆成四个独立的 MkDocs Material 站点，不再把 Core / Supplement 混在同一套导航里：

| 版本 | 在线地址 | 页数（含首页） | 内容 |
|---|---|---|---|
| `core-chinese` | <https://lg-leo.github.io/IGCSE-chemistry-note/core-chinese/> | 24 + 首页 | 中文 · 只含考纲 Core 条款 |
| `supplement-chinese` | <https://lg-leo.github.io/IGCSE-chemistry-note/supplement-chinese/> | 24 + 首页 | 中文 · Core + Supplement 完整版 |
| `core-english` | <https://lg-leo.github.io/IGCSE-chemistry-note/core-english/> | 23 + 首页 | English · Core syllabus only |
| `supplement-english` | <https://lg-leo.github.io/IGCSE-chemistry-note/supplement-english/> | 23 + 首页 | English · Core + Supplement complete |

内容源分三处：`core/`（`IG_CHEM_CAIE1..12_*`，只含 Core 条款的 Core 核心版）、`supplement/`
（文件名相同，Core + Supplement 完整版）以及仓库根目录的其余源 `.md`（`IG_CHEM_EXAM_*`、
`IG_CAIE_CHEMISTRY_*`、`CAIE_*`、`periodic_table_IGCSE.md` 等）。

规模（`python tools/build_docs.py --check` / `tools/build_site.py` 的实测输出）：
**67 个源文件 → 4 个版本共 94 个页面 + 4 个版本首页**，另有根入口页、404 页与 74 个旧链接跳转页；
`site/` 合计约 **34 MB**（四版各自带一份 MathJax 与图片资源，见"已知局限"）。

## 目录职责

| 路径 | 作用 |
|---|---|
| `mkdocs.yml` | **基础配置模板**（不再是可直接构建的整站配置）：Material 主题（teal 主色、明暗双 palette）、搜索、`pymdownx.arithmatex`、本地 MathJax、`exclude_docs`；无 `nav`。各版子配置通过 `INHERIT: ../../../mkdocs.yml` 继承它 |
| `tools/pages.json` | 发布清单 v2：`site`（`base_url`、仓库地址等）、`editions`（四版的 id、标题、描述、`nav` 结构）、`pages`（每个源文件 → 目标页、nav 标签、所属 `editions`、hreflang 配对）、`artifacts`、`excluded` |
| `tools/build_docs.py` | **唯一暂存生成入口**：读清单 → 剔署名行 → 拆主题 1 的考纲总览 → 修 setext / 公式块 / 列表隐患 → 首个 H1 变标题、其余 H1 降 H2 → 解包内嵌 HTML 周期表 → 为每个版本生成 `build/editions/<id>/docs/`（含该版 `index.md` 首页）与 `build/editions/<id>/mkdocs.yml` 子配置 → 复制 `assets/`。`--check` 只校验不写文件 |
| `tools/build_site.py` | **一键构建与组装入口**：先调用 `build_docs.py`，再对四个版本分别执行 `mkdocs build --strict -f build/editions/<id>/mkdocs.yml`，把结果复制到 `site/<id>/`，最后写根入口页 `site/index.html`、`site/404.html`、`.nojekyll` 和 74 个旧 URL 跳转页 |
| `core/` | **Core 核心版**源文件：`IG_CHEM_CAIE1..12_{cn,en}.md`，只含考纲 Core 条款 → 进入 `core-chinese/`、`core-english/` |
| `supplement/` | **Supplement 完整版**（Core + Supplement）源文件：`IG_CHEM_CAIE1..12_{cn,en}.md` → 进入 `supplement-chinese/`、`supplement-english/` |
| `hooks/hreflang.py` | 在每版页面的 `<head>` 写入中英对应页的 `hreflang`：`core-chinese/<slug>/` ↔ `core-english/<slug>/`、`supplement-chinese/<slug>/` ↔ `supplement-english/<slug>/`（`topic1…12`、`ao2`、`handbook`）；按当前版本的 `site_url` 推导对应版本 URL，`try/except` 兜底 |
| `overrides/main.html` | 在 `extrahead` 补 `keywords` / Open Graph / Twitter card 标签（四版共用） |
| `assets/images/favicon.svg` | 站点图标（锥形瓶，teal `#009688`）；`assets/` 整目录复制到每一版的 `docs/assets/` |
| `assets/js/mathjax-config.js`、`assets/vendor/mathjax/tex-svg.js` | 本地托管的 MathJax（2.1 MB，不走 CDN） |
| `periodic_table_IGCSE.md` | 考点版周期表 → 各版 `extras/periodic-table.md` |
| `periodic table of the elements.html` | 交互式周期表的源文件（正文就是一整段 HTML 代码块）→ 解包成各版 `extras/periodic-table-standalone.html`，**不进 nav**，只从首页和 `periodic-table` 页跳转 |
| `build/editions/<id>/` | **生成产物（gitignore）**：`docs/` 暂存页 + 资源、`mkdocs.yml` 子配置、`site/` 该版 MkDocs 原始输出 |
| `site/` | **最终部署产物（gitignore）**：`index.html`（根入口页）、`core-chinese/`、`supplement-chinese/`、`core-english/`、`supplement-english/`，以及 `cn/`、`en/`、`extras/` 下的旧链接跳转页 |
| `docs/` | **已废弃**（旧单站暂存目录），已从仓库移除并加入 gitignore |
| `_backup/`、`Translate from md to word/` | 历史备份与 DOCX 转换脚本，不参与构建 |

### 各版本收录内容

- **四个版本共有**：该版对应的 12 个主题页；本语言的 AO2 跨主题框架与考试速查手册；交互式周期表（standalone）与考点版周期表；`key-points` 考点总清单（双语，两版语言都收）。
- **中文两版（`core-chinese` / `supplement-chinese`）的备考专项**：`overview-cn`、`condensed-cn`、`key-points`、`periodic-table`（考纲与总览）；`mcq-traps-cn`、`organic-deduction-cn`、`p6-mock-cn`、`p2-p4-question-types`、`ao2-exam-cn`（专项训练）；`exam-language`（双语答题语言）。
- **English 两版（`core-english` / `supplement-english`）的 Exam Skills**：`overview-en`、`condensed-en`、`key-points`、`periodic-table`（Syllabus & Overview）；`mcq-traps-en`、`organic-deduction-en`、`p6-mock-en`、`ao2-exam-en`（Skills drills）；`exam-language-en`（Exam language）。

## 本地构建与预览

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

python tools/build_docs.py --check     # 只校验清单/源文件/数学公式，不写文件（CI 建站前先跑）
python tools/build_docs.py             # 暂存 build/editions/<id>/docs + 生成四版子配置
python tools/build_site.py             # 暂存 + 四版 mkdocs build --strict + 组装 site/
mkdocs build --strict -f build/editions/core-chinese/mkdocs.yml   # 也可只构建某一版
mkdocs serve -f build/editions/core-chinese/mkdocs.yml            # 本地预览某一版 http://127.0.0.1:8000
```

依赖见 `requirements.txt`（mkdocs 1.6+、mkdocs-material 9.6+、pymdown-extensions 10.7+、jieba）；
CI 用 Python 3.12，本机 3.9 也能跑。`mkdocs serve` 一次只能预览一个版本（顶部版本切换条与根入口页
只在 `build_site.py` 组装出的 `site/` 里完整生效）。

## 站点页面清单 / Pages

| 分组 | 页面（每版内相对路径） | 来源 |
|---|---|---|
| 各版首页 | `index.md`（`hide: navigation, toc`，12 张主题卡片 + 本版框架/专项链接 + 版本切换按钮） | `build_docs.py` 按 `editions` 生成 |
| 中文 Core · 主题 | `core-chinese/topic1…12.md` | `core/IG_CHEM_CAIE1..12_cn.md` |
| 中文 Supplement · 主题 | `supplement-chinese/topic1…12.md` | `supplement/IG_CHEM_CAIE1..12_cn.md` |
| English Core · Topics | `core-english/topic1…12.md` | `core/IG_CHEM_CAIE1..12_en.md` |
| English Supplement · Topics | `supplement-english/topic1…12.md` | `supplement/IG_CHEM_CAIE1..12_en.md` |
| 跨主题框架与手册（中） | `ao2.md`、`handbook.md`（两个中文版都有） | `IG_CHEM_EXAM_AO2_cn.md`、`IG_CHEM_EXAM_HANDBOOK_cn.md` |
| AO2 framework & handbook（英） | `ao2.md`、`handbook.md`（两个英文版都有） | `IG_CHEM_EXAM_AO2_en.md`、`IG_CHEM_EXAM_HANDBOOK_en.md` |
| 考纲与总览 | `extras/overview-{cn,en}.md` | 从 `supplement/IG_CHEM_CAIE1_{cn,en}.md` 拆出的「📋 考纲综合整理 / 📋 Syllabus Overview」整段 |
| 考纲与总览 | `extras/condensed-{cn,en}.md` | `CAIE_(CN)summerize_syllabus.md`、`CAIE_(EN)summerize_syllabus.md` |
| 考纲与总览 | `extras/key-points.md` | `IG_CAIE_CHEMISTRY_KEY_POINT.md`（双语，四版都有） |
| 考纲与总览 | `extras/periodic-table.md` | `periodic_table_IGCSE.md`（四版都有） |
| 考纲与总览 | `extras/periodic-table-standalone.html` | `periodic table of the elements.html`，原样解包发布（四版都有） |
| 专项训练 | `extras/mcq-traps-{cn,en}.md` | `IG_CAIE_CHEMISTRY_MCQ_TRAPS_{cn,en}.md` |
| 专项训练 | `extras/organic-deduction-{cn,en}.md` | `IG_CAIE_CHEMISTRY_ORGANIC_DEDUCTION_{cn,en}.md` |
| 专项训练 | `extras/p6-mock-{cn,en}.md` | `IG_CAIE_CHEMISTRY_P6_MOCK_{cn,en}.md` |
| 专项训练 | `extras/p2-p4-question-types.md` | `IGCSE_Chemistry_0620_P2_P4_question_types.md`（中文两版） |
| 专项训练 | `extras/ao2-exam-{cn,en}.md` | `CAIE_AO2.md`、`CAIE_AO2_EN.md` |
| 答题语言 | `extras/exam-language.md`、`extras/exam-language-en.md` | `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md`（中文两版）、`IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_en.md`（英文两版） |

## 部署（操作步骤）

GitHub Pages 同一个仓库只能发布**一个**站点根目录，所以四个版本不是四个仓库/四个域名，而是
放在同一个 `gh-pages` 站点下的四个独立子目录，根路径放一张入口页。

1. 仓库 → Settings → Pages → **Source 选 `Deploy from a branch`**，Branch 选 **`gh-pages`**、目录 **`/ (root)`**。
2. 确认 `.github/workflows/build-deploy.yml` 存在，且 Actions 已启用（Settings → Actions → General）。
3. push 到 `main`，等 workflow 跑完：checkout → setup-python 3.12 → `pip install -r requirements.txt`
   → `python tools/build_docs.py --check` → `python tools/build_site.py`
   → `peaceiris/actions-gh-pages@v4` 把整个 **`site/`** 推到 **`gh-pages`**（`force_orphan: true`，不污染主分支历史）。
4. 打开根入口页，抽查四版：页头版本切换条、顶部标签、同号 Topic 的中英 `hreflang`、一页公式、一次搜索；
   再抽查一条旧地址（如 `/cn/topic1/`）是否跳到新版对应页。

`gh-pages` 分支由 CI 覆写，**不要手工改它**；要改内容请改 `core/`、`supplement/` 或根目录源文件后 push 到 `main`。

### 旧 URL 跳转

`build_site.py` 在 `site/` 下为旧单站地址生成 meta-refresh + JS 跳转页（含 `rel=canonical`）：

| 旧地址 | 跳到 |
|---|---|
| `/cn/core/<slug>/` | `core-chinese/<slug>/` |
| `/cn/<slug>/` | `supplement-chinese/<slug>/` |
| `/en/core/<slug>/` | `core-english/<slug>/` |
| `/en/<slug>/` | `supplement-english/<slug>/` |
| `/extras/<page>/`（中文或双语页） | `supplement-chinese/extras/<page>/` |
| `/extras/<page>/`（英文页） | `supplement-english/extras/<page>/` |
| `/extras/periodic-table-standalone.html` | `supplement-chinese/extras/periodic-table-standalone.html` |

`<slug>` 为 `topic1…12`、`ao2`、`handbook`，共 56 条 + 18 条 extras 跳转 = 74 条。

## 构建期硬约束

`tools/build_docs.py` 先收集所有问题再一次报错（不在第一处就崩），以下任一不满足即退出码 1：

- **清单层**：`tools/pages.json` 的 `editions` id 不能重复；每个 `page` 必须声明 `editions` 且不能引用未知版本；
  **同一版本内** `dest` 不能重复（不同版本可以同名，如 `core-chinese/topic1.md` 与 `supplement-chinese/topic1.md`）；
  `dest` 必须是 `.md`、不能自己定义 `index.md`；`group` 必须在该版 nav 里声明过；artifact 的 `editions` 必须合法。
- **源文件层**：清单里的每个源文件都必须存在且非空。
- **产物层**：每一版生成页面数必须等于清单里属于该版的页面数；每版 nav 条目数必须等于该版页面数 + 1（含首页）；
  每版每个页面都必须出现在且只出现在 nav 一次；每页非空、且以 `---\ntitle: ` 开头的 front matter 开始。
- **一页一 H1**：封面式 H1（`Cambridge IGCSE Chemistry 0620 …`）直接丢弃；其余第一个 H1 抽成 front matter
  `title` 并从正文移除；**其他所有 H1 一律降为 H2，不继续向下级联**——保证每页只有一棵 heading 树。
- **`---` 上方必须留空行**：一行文字紧接下一行 `---`，python-markdown 会把 `---` 当成 setext 下划线。
  `build_docs.py` 搬运时会自动补空行并在日志里报 `修正 setext 隐患 N 处`，但**源文件本身也要改**——
  以 `build_docs.py --check` 的实时输出为准，不要按本文档写死的行号去定位。
- **去掉署名行**：`这份笔记由 LG-leo 整理和维护`、`我的其他课程笔记`、`This note is maintained by`、
  `Check out my other notes` 等样板行在搬运时剔除，只在 README 保留。
- **数学必须渲染**：每版的每一页都用项目自身的 markdown 配置（从 `mkdocs.yml` 读取）预渲染校验；
  `$$…$$` 必须变成 display 公式块，不得残留裸 `$$`、不得落进 `<pre>` 代码块。四版合计 94 页 + 4 首页全部过闸。
- **零外部资源**：页面运行时不请求任何外部域名；MathJax 本地托管，Material 字体走系统字体栈，不拉 Google Fonts。
- **`mkdocs build --strict` 必须逐版全绿**：断链、缺文件、未纳入 nav 的页面在四个版本里都算失败。
- **不进站点的文件**：`license.md`、`README.md`、`SITE.md`、`periodic table of the elements.html`（只是 standalone 页的源）、
  `_backup/**`、`Translate from md to word/**`、`.venv/**`、`*.pdf`、`*.docx`。

## 已知局限

- **四版有共享内容重复打包**：`key-points`、`periodic-table`、AO2 框架、速查手册等在多个版本各有一份；
  每版也各带一份 2.1 MB 的 MathJax 与图片资源，所以 `site/` 约 34 MB（旧单站约 17 MB）。
  换来的是每个版本都能独立打开、独立搜索、互不影响；GitHub Pages 对仓库站点有 1 GB 软上限，目前远未触及。
- **搜索是按版本隔离的**：每版只索引本版页面，搜索索引分别为约 1.5 MB / 2.2 MB / 0.65 MB / 0.9 MB
  （旧单站约 4.4 MB）；在 Core 中文版里搜不到 Supplement 专属小节，想查完整内容请进 Supplement 版或对应专项页。
- **跨版本跳转靠页头最上方的版本切换条**：每页 front matter 带 `edition_links`（由 `build_docs.py` 生成相对链接），`overrides/main.html` 的 `announce` 块渲染「Core 中文 / Supplement 中文 / Core English / Supplement English」四个胶囊；目标版本存在同名页面就直达，不存在则退回该版首页。`tools/pages.json` 的 `editions[].nav` 不再包含「切换版本」标签，顶部标签因此缩短为 4 个；窄屏时切换条自动换行。
  本地 `mkdocs serve` 预览单个版本时，兄弟版本链接不会在本地解析。
- **旧地址跳转是 meta refresh，不是 HTTP 301**：GitHub Pages 静态托管无法给子路径配置自定义 301 响应头；
  跳转页带 `rel=canonical` 与 JS `location.replace`，搜索引擎与浏览器都能跟随，但不是服务端口径的永久重定向。
- **根入口页是 `build_site.py` 里的静态 HTML**：不参与 MkDocs 主题、搜索或 `hreflang`；改入口页样式要改 `tools/build_site.py` 的 `portal_html()`。
- **仓库里存在但站点上没有**：`license.md`、`README.md`、`SITE.md`、`periodic table of the elements.html`（源文件）、
  `_backup/**`、`Translate from md to word/**`、`*.pdf`、`*.docx`。
- **考纲 PDF 未随仓库分发**：本仓库没有 Cambridge 0620 的 syllabus PDF（不重发版权文件），`exclude_docs` 也把 `*.pdf` / `*.docx` 排掉。
- **数学在客户端渲染**：本地托管的 `tex-svg.js` 约 2.1 MB（gzip 后约 0.66 MB），随首次打开含公式的页面加载；公式多的页面在慢网络下会短暂看到 LaTeX 源码。
- **交互式周期表是"markdown 里塞 HTML"**：每个版本的 `extras/periodic-table-standalone.html` 自带 CSS，不受 Material 主题控制，也不参与中英/版本切换与 hreflang；只有 CSS `:hover` tooltip，触屏设备体验有限。
- **许可证正文不在站点里**：CC BY-NC-SA 4.0 全文在 `license.md`，只在仓库可读；站点页脚只写一行版权声明。
- **Core / Supplement 分版靠文件夹与独立构建**：`core/` 只保留 Core 条款，`supplement/` 为完整版；站点不提供页内"只看 Core"筛选，而是直接提供两套独立站点（中文一套、English 一套）。
- **首页卡片摘要由正文自动截取**：`$…$` 行内公式会被剥掉，个别卡片可能留下空档；要改需在源文件首段补一句概括性的话。
