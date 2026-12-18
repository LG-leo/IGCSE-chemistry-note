# IGCSE Chemistry 0620 (2026–2028) — Notes / 化学笔记

### 🌐 **在线阅读 / Read online**：<https://lg-leo.github.io/IGCSE-chemistry-note/> — 带章节导航、中英切换与全文搜索的网页版 / browsable web edition with sidebar navigation, a CN-EN switch and full-text search.

### [制作所有IG/AP类REPO流程文档](https://github.com/LG-leo/LG-leo/blob/main/self-study.md)

<!-- 许可证信息卡片 - 适用于 README.md -->
<div style="border:1px solid #ddd; padding:16px; border-radius:8px; background:#f9f9f9; max-width:500px;">
  <p><strong>📄 许可证</strong>  <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="license"><img src="https://i.creativecommons.org/l/by-nc-sa/4.0/88x31.png" alt="Creative Commons License" style="border-width:0; vertical-align:middle;"></a></p>
  <p>本作品（<strong>IGCSE Chemistry 0620 notes</strong>）由 <strong>Leo Yang</strong> 创作，采用 <strong>CC BY-NC-SA 4.0</strong> 国际许可证授权。</p>
  <p>📌 允许共享、改编，但必须署名、仅限非商业用途、并以相同许可证发布。</p>
  <p>🔗 作品链接：<a href="https://github.com/LG-leo/IGCSE-chemistry-note">/LG-leo/IGCSE-chemistry-note</a><br>
  👤 创作者主页：<a href="https://github.com/LG-leo">https://github.com/LG-leo</a><br>
  📅 创作年份：2026</p>
  <p><small>详细信息请阅读 <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">许可证全文</a> 或查看仓库中的 <code>license.md</code> 文件。</small></p>
</div>
- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories

---

## 这是什么 / What this is

Cambridge IGCSE Chemistry 0620（2026–2028 考纲）的**深度原理笔记 + 备考专项**，中英两版并行。
写法偏"为什么"而不是罗列事实：先讲清微观机理和公式是怎么来的，再落到考场上怎么用。
全文用了 4 800+ 处公式（`$…$` 行内、`$$…$$` 独立；实测以 `python tools/build_docs.py --check` 的输出为准，会随增补变动），网页版由本地托管 MathJax 渲染。

Deep-principles notes plus exam-skill drills for Cambridge IGCSE Chemistry 0620 (2026–2028 syllabus),
in parallel **Chinese and English** editions: mechanism first, then how it shows up in the exam paper.

阅读时值得知道的四件事：

- **编号与中英结构已统一**：12 个主题一律「H1 只给文件标题 → `## N.x` 主节 → `### N.x.y` 子节」，
  CN 版是「中文段 + 英文段」逐段对照，两版的 `##` 与 `###` 标题数**逐一相等**（主题 1、4 曾用 `# I.`／`# Part 1`
  与 `## 一、` 三套不同编号，已统一到本规则）。
  - **每个 `### N.x.y` 标题下一行都用斜体标注考纲归属**（如 `*考纲 2.3.4（Supplement）*` / `*Syllabus 2.3.4 (Supplement)*`）：
    `###` 的节号是笔记自己的编号，**与考纲条款号不必然相同**（主题 2/3/4 有成体系的偏移，个别节在考纲里没有对应条款）。
    查条款、判 Core/Supplement、核对"这条考纲要不要"都以这行标注为准；`CAIE_0620_Topic1-14_Audit.md`、`Topic1-4_Audit_2026-12-15.md` 里的条款号一律指考纲条款号。
  - **原先的 3 处单向缺块已补齐**（主题 1 的 `### 1.3.3` 硬脂酸测熔沸点、`### 1.5.4`/`1.11` 答题模板、
    主题 11 的 `### 11.8.7` 由聚合物反推重复单元）：现在 12 个主题两侧的带编号小节数**逐一相等**
    （T1 23/23、T6 18/18、T11 38/38），`####` 级也一致（T1 两侧均为 0）。
  - 主题 1 两份文件各有 **2 个 H1**，这是**有意保留的**：`# 📋 考纲综合整理 / Syllabus Overview` 会被构建脚本
    拆成独立的「总览」页（`tools/pages.json` 的 `extract` 标记），删成 `##` 会让 `--check` 直接报错。
  - → 「CN 比 EN 多讲」多为英文复述而非新增内容；**判断中英差异要按同编号小节逐条比，不要按行数比**。
- **12 个主题都有收尾节，但形态分三档**：`## ★ Topic N 核心思想总结` 出现在主题 2、6、7、8、10、11；
  其中 2、6、8、10 **以它收尾**，7、11 之后还接一节 `## Appendix: …关键实验操作指南`；
  主题 1 用 `## Concluding Thoughts`、主题 5 用 `## 5.7 总结：核心思想框架`；
  主题 3、4、9、12 与 7、11 一样以 `## Appendix: …` 收尾。没有一份是"直接结束"的。
- **每个主题末尾有一张「Paper 2 / Paper 4 题型对照」表**：左列是选择题会怎么问，右列是结构题要求你写什么
  （依据 0620 2026–2028 的学习目标归纳，是**题型地图**，不是真题）。12 个主题共 113 行，中英两侧逐行对应。
- **考试技巧不掺在正文里**，而是拆成单独的备考专项页：选择题陷阱、有机推断、Paper 6 模拟卷、
  答题语言（命令词与答题模板）、考点总清单。

---

## 目录结构 / Files

主题笔记按考纲层级分成两套，放在两个文件夹里：**`core/`** 是只含 Core 条款的 **Core 核心版**，
**`supplement/`** 是 Core + Supplement 全部内容的 **Supplement 完整版**。两个文件夹里的文件名相同
（`IG_CHEM_CAIE{n}_{cn,en}.md`）；根目录保留其余内容源（`IG_CHEM_EXAM_*`、`IG_CAIE_CHEMISTRY_*`、
`CAIE_*.md`、`periodic_table_IGCSE.md` 等）。`docs/` 下的网页由脚本生成（见下文"构建"）。

### 1. 十二个主题 / 12 topics

| Topic | 中文 | English | 文件（`core/` 与 `supplement/` 下同名，CN / EN） |
|---|---|---|---|
| 1 | 物质状态 | States of Matter | `IG_CHEM_CAIE1_cn.md` / `IG_CHEM_CAIE1_en.md` |
| 2 | 原子、元素与化合物 | Atoms, Elements and Compounds | `IG_CHEM_CAIE2_cn.md` / `IG_CHEM_CAIE2_en.md` |
| 3 | 化学计量学 | Stoichiometry | `IG_CHEM_CAIE3_cn.md` / `IG_CHEM_CAIE3_en.md` |
| 4 | 电化学 | Electrochemistry | `IG_CHEM_CAIE4_cn.md` / `IG_CHEM_CAIE4_en.md` |
| 5 | 化学能量学 | Chemical Energetics | `IG_CHEM_CAIE5_cn.md` / `IG_CHEM_CAIE5_en.md` |
| 6 | 化学反应 | Chemical Reactions | `IG_CHEM_CAIE6_cn.md` / `IG_CHEM_CAIE6_en.md` |
| 7 | 酸、碱与盐 | Acids, Bases and Salts | `IG_CHEM_CAIE7_cn.md` / `IG_CHEM_CAIE7_en.md` |
| 8 | 元素周期表 | The Periodic Table | `IG_CHEM_CAIE8_cn.md` / `IG_CHEM_CAIE8_en.md` |
| 9 | 金属 | Metals | `IG_CHEM_CAIE9_cn.md` / `IG_CHEM_CAIE9_en.md` |
| 10 | 环境化学 | Chemistry of the Environment | `IG_CHEM_CAIE10_cn.md` / `IG_CHEM_CAIE10_en.md` |
| 11 | 有机化学 | Organic Chemistry | `IG_CHEM_CAIE11_cn.md` / `IG_CHEM_CAIE11_en.md` |
| 12 | 实验技术与化学分析 | Experimental Techniques and Chemical Analysis | `IG_CHEM_CAIE12_cn.md` / `IG_CHEM_CAIE12_en.md` |

> 主题 1 的中英文件各自还含一段 **📋 考纲综合整理 — 全书总览 / 📋 Syllabus Overview**，
> 网页版会把它拆成独立页面（`考纲与总览`）。

### 2. 跨主题框架与速查手册 / Framework & handbook

| 内容 | 中文 | English |
|---|---|---|
| AO2 跨主题组合框架（题型联动指南） | `IG_CHEM_EXAM_AO2_cn.md` | `IG_CHEM_EXAM_AO2_en.md` |
| 考试速查手册（12 张表：核心公式、标准答法、关键方程式、离子鉴定、反应性序列、电解产物、颜色变化、命名规则…） | `IG_CHEM_EXAM_HANDBOOK_cn.md` | `IG_CHEM_EXAM_HANDBOOK_en.md` |

AO2 = *Handling information and problem-solving*。`IG_CHEM_EXAM_AO2_*` 按"桥梁类型"把跨主题组合题分成
16 类（计算、图表曲线、实验设计、工业决策、结构-性质-用途、离子检验逻辑树、周期表位置预测、
氧化还原、有机官能团…），每类给出真实组合和解题思路。例如「电解 + 化学计量」（Topic 4 + 3）：
由电极反应电子转移比例算产物物质的量。

### 3. 备考专项 / Exam-skill docs

| 用途 | 文件 |
|---|---|
| 考点总清单（双语 Key Points checklist，356 行） | `IG_CAIE_CHEMISTRY_KEY_POINT.md` |
| 选择题陷阱 50 题（Paper 1/2） | `IG_CAIE_CHEMISTRY_MCQ_TRAPS_cn.md` / `IG_CAIE_CHEMISTRY_MCQ_TRAPS_en.md` |
| 有机推断专项（未知化合物策略 + 练习） | `IG_CAIE_CHEMISTRY_ORGANIC_DEDUCTION_cn.md` / `IG_CAIE_CHEMISTRY_ORGANIC_DEDUCTION_en.md` |
| Paper 6 模拟卷（完整试卷 + Mark Scheme） | `IG_CAIE_CHEMISTRY_P6_MOCK_cn.md` / `IG_CAIE_CHEMISTRY_P6_MOCK_en.md` |
| 答题语言（命令词 · 答题模板 · Mark Scheme 措辞） | `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md` / `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_en.md` |
| AO2 structured question 例题与解析 | `CAIE_AO2.md` / `CAIE_AO2_EN.md` |

> `KEY_POINT` 与 `EXAM_LANGUAGE_bilingual` 本身即双语；其余为 CN / EN 成对文件（共 9 个文件）。

### 4. 考纲摘要与元素周期表 / Syllabus summary & periodic table

| 内容 | 文件 | 网页版 |
|---|---|---|
| 0620 考纲浓缩整理（按主题） | `CAIE_(CN)summerize_syllabus.md` | `/extras/condensed-cn/` |
| Condensed syllabus (by topic) | `CAIE_(EN)summerize_syllabus.md` | `/extras/condensed-en/` |
| 双语考点版元素周期表（只列 0620 涉及的常见元素与考点） | `periodic_table_IGCSE.md` | `/extras/periodic-table/` |
| 单文件交互式元素周期表（72 个元素格，鼠标悬停出常用性质 tooltip；一个 markdown 文件内嵌一整段 HTML，可单独打开） | `periodic table of the elements.html` | `/extras/periodic-table-standalone.html` |

> `periodic table of the elements.html` 的文件名容易误会：它本身仍是 markdown，
> 内部用一段 HTML 代码块装了一张自包含、无外部依赖的周期表，所以能像普通笔记一样被构建和索引。

## 本地构建 / Build locally

站点用 **MkDocs Material** 生成，与姊妹仓库 [`IGCSE-Biology_CUP_CAIE-Note`](https://github.com/LG-leo/IGCSE-Biology_CUP_CAIE-Note) 同一套做法。

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python tools/build_docs.py          # 生成 docs/ 下的页面 + 重写 mkdocs.yml 的 nav
mkdocs build --strict               # 产出 site/
mkdocs serve                        # 本地预览 http://127.0.0.1:8000
```

需要 Python 3.9+。`python tools/build_docs.py --check` 只校验、不写文件；
`mkdocs build --strict` 会把任何断链、缺文件或未进 nav 的页面当成错误——CI 就是用这条命令把关的。

**`docs/` 是生成产物，不要手改。** 改内容请改 `core/`、`supplement/` 或根目录对应的源 `.md`，然后重新运行 `build_docs.py`；
`docs/cn/`、`docs/en/`、`docs/extras/`、`docs/assets/` 以及 `site/` 均已 gitignore。

## 部署 / Deployment

首次上线需要手工做两件事（本仓库目前**还没配**，详见 [`SITE.md`](SITE.md) 的"部署（操作步骤）"）：

1. GitHub Pages 设置为 **Source = Deploy from a branch → Branch = `gh-pages` / `(root)`**；
2. 确认 `.github/workflows/build-deploy.yml` 会被触发。

之后每次 push 到 `main`，workflow 会依次执行 `pip install -r requirements.txt` →
`python tools/build_docs.py --check` → `python tools/build_docs.py` → `mkdocs build --strict`，
再用 `peaceiris/actions-gh-pages` 把 `site/` 推到 **`gh-pages`** 分支（`force_orphan`，不污染主分支历史）。

维护细节（目录职责、构建期硬约束、已知局限）见 [`SITE.md`](SITE.md)。

---

## 怎么用 / How to use

- **先看网页版**：侧栏分「中文笔记 / English Notes / 备考专项」三组；中英笔记各有 **Core 核心版**（`cn/core/`、`en/core/`）与 **Supplement 完整版**（`cn/`、`en/`）两套，同号 Topic 的中英两页互相指向（页面 head 带 `hreflang`）；搜索框按 jieba 分词，中英都能搜。
- **考前一周**：`IG_CAIE_CHEMISTRY_KEY_POINT.md` 过一遍清单，配合 `IG_CHEM_EXAM_HANDBOOK_*` 速查手册。
- **背元素**：网页版 `/extras/periodic-table/` 是按 0620 考点裁过的双语周期表（60 个元素，可打印）；要看单个元素的常用性质就开 `/extras/periodic-table-standalone.html`（鼠标悬停在元素格上出 tooltip，触屏设备体验有限）。
- **刷题前**：`IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md` 背命令词（*state / describe / explain / suggest / deduce*）——答题语言不对，知识点对也拿不到分。
- **Paper 6**：`IG_CAIE_CHEMISTRY_P6_MOCK_*` 掐表做整卷，对照 Mark Scheme 评分点自评。
- **综合题卡住**：回 `IG_CHEM_EXAM_AO2_*` 查"这个考点通常和哪些主题联动"。

> 笔记里 `$$…$$` / `$…$` 数学公式在网页版由本地 MathJax 渲染（不走 CDN，国内可正常显示）；
> 在 GitHub 上直接看 `.md` 时公式是 LaTeX 源码，属正常现象。

## 说明 / Notes

- 内容对齐 Cambridge IGCSE Chemistry **0620（2026–2028）** 考纲。每个 `### N.x.y` 标题下一行用斜体标注对应考纲条款
  及其 Core / Supplement 归属；主题笔记据此拆成 `core/`（Core 核心版）与 `supplement/`（Supplement 完整版）
  两套，网页版两套都提供。正文**不用**「衔接说明」之类的引用块标注超纲取舍——该类说明已按统一口径清除。
- 各主题的收尾小节分两类（6 个「★ 核心思想总结」/ 6 个「总结性思考·总结·附：实验操作指南」），属历史累积差异，不做二次改写。
- 发现错误或遗漏，欢迎开 issue 或直接 PR。

## License

Free for educational use, **not** for commercial resale. 详见 [`license.md`](license.md)（CC BY-NC-SA 4.0）。

**Good luck with your IGCSE Chemistry examination!** 祝你考出理想的成绩。
