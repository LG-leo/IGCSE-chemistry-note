## Cambridge IGCSE Chemistry 0620 — 从零讲起的化学教材（Core 精要版）

> **小节号与收录范围：** 小节号为内部编号，每节标题下的斜体标注写出对应的 0620 考纲条款；完整的“小节—条款”对照表见 `supplement/IG_CHEM_CAIE3_cn.md` 开头。本 Core 版与 Supplement 完整版共用同一套小节号，只收录 Core 条款，因此以下小节不收录（属 Supplement，见完整版）：**3.1.3（实验式定义，Supp 3.1.5）、3.1.4（由离子电荷或图示推离子式，Supp 3.1.6）、3.3.1–3.3.4（摩尔与气体摩尔体积，Supp 3.3.2–3.3.4）、3.3.6–3.3.13（化学计量计算、滴定、实验式与分子式计算、产率与纯度等，Supp 3.3.5–3.3.8）**。§3.1.5 只保留 Core 3.1.4 部分，§3.1.6 只保留系数的微观含义。编号跳号属正常。附录 A、B 的摩尔计算为 Supplement 拓展（3.3.7 的应用），Core 只要求理解实验步骤与恒重判断。

---

# TOPIC 3: Stoichiometry — 化学计量学（从零讲起 · Core 精要版）

Core 版只做本层的六件事：读懂化学式，把文字方程式配平成带状态符号的方程式，用相对原子质量与相对分子质量，做一次"系数 × 相对质量"的简单比例计算，认出浓度的两个单位，并读懂两个实验的操作。它不涉及摩尔、气体摩尔体积、滴定、产率与纯度——那些属于 Supplement。

The Core edition does six things only: read a formula, turn a word equation into a balanced one with state symbols, use relative atomic and molecular masses, do a simple "coefficient × relative mass" proportion, recognise the two units of concentration, and follow two experiments. It involves no mole, no molar gas volume, no titration, no yield or purity — those belong to the Supplement.

## 本章导读

**这一章要回答的问题**

1. 一个化学式里写着哪些信息？为什么几个字母和下标就能说清一种物质的组成？
2. 氢气为什么写成 H₂，氧化镁为什么写成 MgO？那些下标是怎么定出来的？
3. 写一条化学方程式时，凭什么只能改系数、不能改下标？状态符号又要写在哪？
4. 原子那么轻，化学家用什么"尺子"去比较它们的质量？$A_r$ 和 $M_r$ 为什么都不带单位？
5. 不学摩尔，只靠"系数 × 相对质量"，能算出 2.4 g 镁烧成多少氧化镁吗？

In English: this chapter asks what a formula tells you, where the subscripts of H₂ and MgO come from, why an equation may be rebalanced but never rewritten, what ruler $A_r$ and $M_r$ use (and why they have no unit), and what "coefficient × relative mass" can do without the mole. It assumes Topic 2 (atoms, elements, compounds, ionic charge) and simple ratio and percentage work. After it you can write formulae, balance equations with state symbols, calculate $A_r$ and $M_r$, scale a mass ratio, and recognise g/dm³ and mol/dm³. Follow §3.1, then §3.2, then §3.3.5, and finish with the question-type table and the one-page summary.

---

## 3.1 Formulae — 化学式

### 3.1.1 化学式告诉我们的信息 (What a Chemical Formula Tells You)
*考纲 3.1.1 / 3.1.3（Core）*

**引入。** 看到 CO₂，你也能猜到它是"一个碳、两个氧"；但为什么不是"一个氧、两个碳"？下标 2 写在氧后面，又是不是说明这种物质里的氧是氧分子？要认真回答这两个问题，得先把一个式子能承载的信息分层看清楚。

**Introduction.** Seeing CO₂ you can guess it means one carbon and two oxygens — but why not one oxygen and two carbons? And does the subscript 2 after O mean the oxygen in this substance is a molecule of oxygen? To answer these two questions properly, you first need to separate the layers of information that a single formula can carry.

**直觉。** 一个式子是"压缩包"：解压出来有组成、有数目、有时还有连接方式的信息。看 NaCl，你能读出钠和氯，读不出"分子"，因为晶格里的离子不断重复、没有边界；看 C₂H₅OH，你不仅能数原子，还能看出有一个 –OH 连在乙基上。压缩包的分辨率取决于你把式写得多细。

**Intuition.** A formula is a compressed file: unpack it and you find composition, counts, and sometimes a hint about connection. From NaCl you read sodium and chlorine but no molecule, because the ions repeat endlessly with no boundary. From C₂H₅OH you can count atoms *and* see an –OH attached to an ethyl group. How finely you write the formula decides how much you can unpack.

**正式表述。** 化学式描述物质的组成，它承载以下信息：
A chemical formula describes the composition of a substance. It carries the following information:

- **定性信息**：该物质由哪些元素组成
- **定量信息**：各元素的原子数目之比
- **结构线索**：某些情况下暗示原子间的连接方式
- **电荷信息**：对于离子化合物，体现整体电中性

- **Qualitative information**: Which elements constitute the substance
- **Quantitative information**: The ratio of the number of atoms of each element
- **Structural clues**: In certain cases, hints at how atoms are connected
- **Charge information**: For ionic compounds, reflects overall electrical neutrality

本节介绍**分子式**（Core 3.1.2）。
This section introduces **molecular formulae** (Core 3.1.2).

**拆开讲。** 读一个式子时按下面四步走，每一步只回答一个问题：

**Step by step.** Read a formula in four steps, each answering exactly one question:

1. **有哪些元素？** 数出不同的元素符号，这是定性信息。
2. **各有多少？** 读下标（没写下标就是 1），这是定量信息。
3. **它是分子还是一整片结构？** 分子的物质写分子式；离子晶体、巨型共价结构写最简比（NaCl、SiO₂）。
4. **离子化合物的电荷加起来为零吗？** 把各离子的电荷乘以个数再加起来，必须等于零。Core 只要求会核对，不必自己用离子电荷推式（那是 Supplement 3.1.6 的内容）。

**本章常用化学式举例**：
双原子元素：$\text{H}_2$、$\text{O}_2$、$\text{N}_2$，以及常见卤素单质 $\text{F}_2$、$\text{Cl}_2$、$\text{Br}_2$、$\text{I}_2$。
Diatomic elements include H₂, O₂, N₂, F₂, Cl₂, Br₂ and I₂.

| 物质 Substance | 化学式 Formula |
|---|---|
| 水 water | $\text{H}_2\text{O}$ |
| 二氧化碳 carbon dioxide | $\text{CO}_2$ |
| 甲烷 methane | $\text{CH}_4$ |
| 乙醇 ethanol | C₂H₆O 给出原子数；C₂H₅OH 还表示羟基与乙基相连。C₂H₆O gives the atom counts. C₂H₅OH also shows the –OH group bonded to the ethyl group. [结构式 / Structural formulae, Supplement 11.1.7](https://www.cambridgeinternational.org/Images/697205-2026-2028-syllabus.pdf#page=31) |
| 氨 ammonia | $\text{NH}_3$ |
| 盐酸 hydrochloric acid | $\text{HCl}$（气体 HCl(g) 与水溶液 HCl(aq) 的区别见 §3.1.5） |
| 硫酸 sulfuric acid | $\text{H}_2\text{SO}_4$ |
| 硝酸 nitric acid | $\text{HNO}_3$ |
| 氢氧化钠 sodium hydroxide | $\text{NaOH}$ |
| 氯化钠 sodium chloride | $\text{NaCl}$ |
| 碳酸钙 calcium carbonate | $\text{CaCO}_3$ |
| 硫酸铜(II) copper(II) sulfate | $\text{CuSO}_4$ |

**常见离子 Common ions**：

| 离子 Ion | 符号 Symbol |
|---|---|
| 钠 sodium | $\text{Na}^+$ |
| 钾 potassium | $\text{K}^+$ |
| 钙 calcium | $\text{Ca}^{2+}$ |
| 镁 magnesium | $\text{Mg}^{2+}$ |
| 锌 zinc | $\text{Zn}^{2+}$ |
| 铅(II) lead(II) | $\text{Pb}^{2+}$ |
| 铝 aluminium | $\text{Al}^{3+}$ |
| 铵 ammonium | $\text{NH}_4^+$ |
| 铁(II) iron(II) | $\text{Fe}^{2+}$ |
| 铁(III) iron(III) | $\text{Fe}^{3+}$ |
| 铜(II) copper(II) | $\text{Cu}^{2+}$ |
| 氯离子 chloride | $\text{Cl}^-$ |
| 溴离子 bromide | $\text{Br}^-$ |
| 碘离子 iodide | $\text{I}^-$ |
| 氧化物离子 oxide | $\text{O}^{2-}$ |
| 硝酸根 nitrate | $\text{NO}_3^-$ |
| 硫酸根 sulfate | $\text{SO}_4^{2-}$ |
| 碳酸根 carbonate | $\text{CO}_3^{2-}$ |
| 氢氧根 hydroxide | $\text{OH}^-$ |

**考纲化学式复习索引（Core 3.1.1，高频常见物质，仍非完整清单）。** 要会写的是官方 subject content（pp. 12–39）中点名的元素与化合物。用下列条款定位；复习每章时同时检查该章列出的物质。元素符号核对官方周期表；需要区分原子符号与元素单质的分子式。

**Syllabus formula index (Core 3.1.1, selected entries).** The requirement covers elements and compounds named in the official subject content, pp. 12–39, not just this table. Check the named examples as you revise each topic. Distinguish an element symbol from the formula of its elemental substance.

| 名称（考纲原文） | 化学式 | 出处专题 |
|---|---|---|
| aluminium oxide | $\text{Al}_2\text{O}_3$ | [7.2](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE7_cn.md#723-两性氧化物酸碱的双重人格-amphoteric-oxides--the-dual-personality-of-acid-base-behavior) / 9.6 |
| calcium oxide | $\text{CaO}$ | [7.2](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE7_cn.md#72-氧化物的分类元素性质的体现-classification-of-oxides--a-manifestation-of-elemental-properties) / 9.6 / 10.3 |
| calcium carbonate | $\text{CaCO}_3$ | 9.6 |
| carbon dioxide | $\text{CO}_2$ | 7.2 / 10.3 |
| carbon monoxide | $\text{CO}$ | 10.3 |
| sulfur dioxide | $\text{SO}_2$ | 10.3 |
| sulfur trioxide | $\text{SO}_3$ | 6.3.4（Contact process） |
| vanadium(V) oxide | V₂O₅ | 6.3.4 |
| potassium manganate(VII) | KMnO₄ | 6.4 / 12.5 |
| sodium chloride（含「concentrated aqueous sodium chloride」） | $\text{NaCl}$ | 4.1 |
| sodium hydroxide | $\text{NaOH}$ | 12.5 |
| barium nitrate | $\text{Ba(NO}_3)_2$ | 12.5 |
| silver nitrate | $\text{AgNO}_3$ | 12.5 |
| potassium iodide | $\text{KI}$ | 6.4.5 |
| iron(III) oxide；hydrated iron(III) oxide | Fe₂O₃；锈的课程简式 Fe₂O₃·xH₂O（x 不固定） | 9.5 / 9.6 |
| cryolite | Na₃AlF₆ | 9.6 |
| lead(II) bromide | $\text{PbBr}_2$ | 4.1 |
| silicon(IV) oxide | $\text{SiO}_2$ | 2.6 |
| copper(II) sulfate | CuSO₄ | 4.1 / 6.3 / 10.1 |
| 五水合硫酸铜 copper(II) sulfate pentahydrate | CuSO₄·5H₂O | [7.3](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE7_cn.md#734-结晶水与含水盐的深度分析-deep-analysis-of-water-of-crystallisation-and-hydrated-salts) / 10.1 |
| cobalt(II) chloride | CoCl₂ | 6.3 / 10.1 |
| 六水合氯化钴 cobalt(II) chloride hexahydrate | CoCl₂·6H₂O | [7.3](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE7_cn.md#734-结晶水与含水盐的深度分析-deep-analysis-of-water-of-crystallisation-and-hydrated-salts) / 10.1 |
| 葡萄糖 glucose | C₆H₁₂O₆ | [10.3](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE10_cn.md#1036-光合作用碳循环的关键环节-photosynthesis--the-key-link-in-the-carbon-cycle) |
| ethane；ethene；but-1-ene | C₂H₆；C₂H₄；C₄H₈ | 11.2 / 11.4–5 |
| ethanoic acid | 分子式 C₂H₄O₂；缩写结构式 CH₃COOH | 7.1 / 11.2 / 11.7 |
| ammonia | $\text{NH}_3$ | 6.3.4 / 7.1 / 10.2 |
| methane | $\text{CH}_4$ | 11.2 / 11.3 / 11.4 |
| calcium hydroxide | $\text{Ca(OH)}_2$ | 7.1 / 7.2 / 12.5 |
| magnesium carbonate | $\text{MgCO}_3$ | 7.1 / 9.6 |
| copper(II) carbonate | $\text{CuCO}_3$ | 7.1 / 7.2 / 9.6 |

**补查路径／Where to continue.** Topic 2 §§2.5–2.6（指定点叉图与结构）、Topic 4 §4.1（电解质）、Topic 5 §5.1（能量例）、Topic 6 §§6.3–6.4（工业与氧化还原）、Topic 7 §§7.1–7.3（酸碱盐与氧化物）、Topic 8 §§8.2–8.5（各族例）、Topic 9 §§9.4–9.6（反应、腐蚀与矿物）、Topic 10 §§10.1–10.3（水、肥料与空气）、Topic 11 §§11.1–11.8（指定有机物，从名称连到分子式／结构式）、Topic 12 §12.5（检验试剂与气体）。范围最终以官方各条款为准，题面给陌生物种时按题给信息。

**Core 3.1.3｜由模型或图示推化学式。** 先辨认一个分子，再数原子。H–O–H 有两个 H 和一个 O，分子式是 H₂O。下标 1 省略，保留一个分子的实际原子数。
**Core 3.1.3 · From a model or diagram.** Identify one molecule before counting. H–O–H has two H atoms and one O atom, giving H₂O. Omit a subscript of 1 and keep the actual counts in a molecular formula.

**例题 1（图示计数）。** 每组相连的粒子表示一个分子，@ 为碳原子，o 为氢原子，N 为氮原子，O 为氧原子。任选一组，写出分子式。思路：先确认"一个分子"的边界，再逐个数原子，最后按 C、H 的顺序写式。

**Example 1 (counting a model).** Each connected cluster represents one molecule, with @ for carbon, o for hydrogen, N for nitrogen and O for oxygen. Choose one cluster and deduce its molecular formula. Reasoning: fix the boundary of one molecule first, then count the atoms one by one, and write C before H.

~~~text
    A          B          C
    o          o
    |          |
o - @ - o  o - N - o  o - O - o
    |
    o
~~~

<details class="note">
<summary>参考答案 / Answer</summary>
<p>A 组有一个碳原子、四个氢原子，分子式为 CH₄；B 组有一个氮原子、三个氢原子，分子式为 NH₃；C 组有一个氧原子、两个氢原子，分子式为 H₂O。分子式保留实际原子数。Cluster A contains one carbon and four hydrogen atoms, giving CH₄. Cluster B contains one nitrogen and three hydrogen atoms, giving NH₃. Cluster C contains one oxygen and two hydrogen atoms, giving H₂O. A molecular formula retains the actual atom counts.</p>
</details>

**Core 自测。** 写出氢、氧、氯各自的元素符号和气态单质的分子式。把「氢气 + 氯气 → 氯化氢」写成配平的符号方程式。

**Core practice.** Give the symbols and elemental gas formulae for hydrogen, oxygen and chlorine. Convert “hydrogen + chlorine → hydrogen chloride” to a balanced symbol equation.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>元素符号 / Symbols: H, O, Cl. 气态单质 / Elemental gases: H₂, O₂, Cl₂. H₂(g) + Cl₂(g) → 2HCl(g).</p>
</details>

**易错：** 把图示里的"相连"当成"算两次"。数分子时，一条连线只说明两个原子相连，不改变原子的数目；把 CH₄ 数成"四个氢加四条键"就是典型错误。另一常见错误是把下标 1 写出来（写 H₂O₁ 或 H₁O）。

**Watch out:** do not count a bond as a second atom. In a molecule a line only shows which atoms are joined; it does not change the count, and reading CH₄ as "four hydrogens plus four bonds" is the classic slip. Another common error is writing a subscript of 1 (H₂O₁ or H₁O).

### 3.1.2 分子式 (Molecular Formula)
*考纲 3.1.2（Core）*

**引入。** 如果我说"这种气体含碳和氧"，你可能是二氧化碳，也可能是一氧化碳，还有可能是别的。要说得更准，就得给出每个分子里各有多少原子——这正是一个分子式要干的事。

**Introduction.** Saying "this gas contains carbon and oxygen" leaves you with carbon dioxide, carbon monoxide, or something else. To be precise you have to give the number of atoms of each kind in one molecule, and that is exactly what a molecular formula does.

**直觉。** 分子式像一个"单张收据"：只写一个独立分子中有多少件货。所以它成立的前提是这种物质真的由一个个独立分子组成。玻璃、食盐、沙子都不是这样——它们是一整片结构，你挑不出"一个分子"，也就写不出分子式。

**Intuition.** A molecular formula is a receipt for a single unit: it counts what is inside one independent molecule. Its precondition is therefore that the substance really consists of discrete molecules. Glass, table salt and sand are not like that — they are continuous structures, so you cannot pick out "one molecule" and there is no molecular formula to write.

**正式表述。** **定义**：分子式表示一个分子中**各种原子的实际种类和具体数目**。
**Definition**: A molecular formula indicates the **actual types and exact numbers of different atoms** in one molecule of a substance.

分子式的本质是回答这样一个问题："这个分子的一个独立单元中，每种原子各有多少个？"
The molecular formula answers the fundamental question: "In a single independent unit of this molecule, how many atoms of each type are present?"

例如，若某分子的分子式为 $\text{C}_2\text{H}_6\text{O}$，它告诉你的是：

- 该分子由 C、H、O 三种元素构成
- 一个分子中含有 2 个 C 原子、6 个 H 原子、1 个 O 原子

For example, if a molecule has the molecular formula $\text{C}_2\text{H}_6\text{O}$, it tells you:

- The molecule is composed of three elements: C, H, and O
- One molecule contains 2 carbon atoms, 6 hydrogen atoms, and 1 oxygen atom

**拆开讲。** 判断一个式子能不能叫分子式，按三步：

**Step by step.** To decide whether a formula may be called a molecular formula, use three steps:

1. 这种物质是分子型的吗？共价分子（H₂O、CH₄、C₂H₆O）可以；食盐这样的离子晶体（NaCl）和巨型共价结构（SiO₂）不可以。
2. 下标给的是"一个分子里的实际个数"吗？是，则为分子式。
3. 有没有更细的写法？有（如 C₂H₅OH）时，那叫缩写结构式，它除了个数还告诉你连接方式。

分子式的**前提条件是物质以独立分子形式存在**。对于以分子形式存在的共价化合物（如水 $\text{H}_2\text{O}$、甲烷 $\text{CH}_4$、乙醇 $\text{C}_2\text{H}_6\text{O}$；注意 $\text{C}_2\text{H}_5\text{OH}$ 是缩写结构式，不是分子式），分子式精确描述了每个分子的原子构成。
For a substance made of discrete molecules, the molecular formula gives the number of atoms of each element in one molecule. Ethanol has molecular formula $\text{C}_2\text{H}_6\text{O}$ and condensed structural formula $\text{C}_2\text{H}_5\text{OH}$.

**Core 自测。** 判断正误并改正：①「H₂O 的分子式说明一个水分子含 2 个 H 原子和 1 个 O 原子」；②「氯化钠的分子式是 NaCl」；③「C₂H₅OH 是乙醇的分子式」。

<details class="note">
<summary>参考答案</summary>
<p>①正确：分子式给出一个分子中各元素原子的种类和实际数目。②错误：NaCl 是离子化合物，没有独立分子，NaCl 是化学式（相对式量 58.5 对应一个式单位），不叫分子式。③错误：C₂H₅OH 是缩写结构式，乙醇的分子式是 C₂H₆O。</p>
</details>

**Core practice.** True or false? Correct each false statement. (1) The molecular formula H₂O shows that one water molecule contains two H atoms and one O atom. (2) The molecular formula of sodium chloride is NaCl. (3) C₂H₅OH is the molecular formula of ethanol.

<details class="note">
<summary>Answer</summary>
<p>(1) True — a molecular formula gives the actual type and number of atoms in one molecule. (2) False — NaCl is ionic with no discrete molecules; NaCl is its chemical formula, and 58.5 is the relative formula mass of one formula unit. (3) False — C₂H₅OH is a condensed structural formula; the molecular formula of ethanol is C₂H₆O.</p>
</details>

**易错：** 把 C₂H₅OH 当成分子式。它确实数出了正确的原子总数，但它的写法是在强调结构与连接，属于缩写结构式；凡问 molecular formula 都应写 C₂H₆O。另一错误是"分子式必须最简"——分子式记的是一个分子的**实际**数目，H₂O₂ 不能写成 HO。

**Watch out:** do not call C₂H₅OH a molecular formula. It happens to contain the right number of atoms, but its purpose is to show how the groups are joined, so it is a condensed structural formula; where a molecular formula is asked for, write C₂H₆O. The reverse error is insisting that a molecular formula must be simplest: H₂O₂ must not be written HO.

### 3.1.5 化学方程式的信息层次 (The Information Hierarchy of Chemical Equations)
*考纲 3.1.4（Core）*

**引入。** 「镁在氧气里烧成白色粉末」这句话，小学生也能听懂，但它回答不了"烧 2.4 g 镁要用多少氧气"。要让这句话能算，必须把它写成 2Mg(s) + O₂(g) → 2MgO(s)。同一件事写成一行符号，信息量和刚才那句完全不一样。

**Introduction.** "Magnesium burns in oxygen to a white powder" is a sentence a child understands, yet it cannot tell you how much oxygen 2.4 g of magnesium needs. To make it calculable you must write 2Mg(s) + O₂(g) → 2MgO(s). The same event written in symbols carries quite different information.

**直觉。** 一条方程式像一份合同：左边是投入，右边是产出，箭头是"经过反应"，系数是"份数"。合同有四层精细度——只写名、写式、配平、加状态。层次越高，能回答的问题越多。注意这里的"份数"只表示粒子的个数比，不表示克数（换算克数是 §3.2.4 的事）。

**Intuition.** An equation is a contract: inputs on the left, outputs on the right, the arrow is the reaction, and the coefficients say how many portions. The contract comes in four levels of detail — names only, formulae, balanced, with states. The higher the level, the more questions it can answer. Note that a "portion" counts particles, not grams; turning it into grams is the job of §3.2.4.

**正式表述。** **Core｜从文字方程式到配平。** 镁 + 氧气 → 氧化镁。先写 Mg(s) + O₂(g) → MgO(s)。右边 MgO 前加 2，再在左边 Mg 前加 2，得 2Mg(s) + O₂(g) → 2MgO(s)。只改系数，不改下标。(l) 是液态／熔融，(aq) 是溶在水里。所以 HCl(g) 是氯化氢气体，HCl(aq) 是盐酸。

**Core — From words to a balanced equation.** Magnesium + oxygen → magnesium oxide. Start with Mg(s) + O₂(g) → MgO(s). Put 2 before MgO and then before Mg. Change coefficients, not subscripts. Use (l) for liquid or molten material and (aq) for a substance dissolved in water; HCl(g) and HCl(aq) are different descriptions.

化学方程式是化学反应的**符号化语言**，它在不同层次上传递信息：
A chemical equation is a **symbolic language** for representing chemical reactions, conveying information at progressively deeper levels:

**拆开讲。** 四层信息，逐层加上去：

**Step by step.** Four levels of information, added one at a time:

1. **第一层 — 文字方程式 (Word Equation)**：仅仅列出反应物和生成物的名称，用箭头指示反应方向。这是最粗糙的描述方式，不提供任何定量信息。格式为：

$$\text{Reactant A} + \text{Reactant B} \rightarrow \text{Product C} + \text{Product D}$$

2. **第二层 — 符号方程式 (Symbol Equation)**：用化学式替换名称，包含各物质的化学组成信息，但尚未配平。Chemical names are replaced by chemical formulae. This provides information about the chemical composition of each substance but has not yet been balanced.
3. **第三层 — 配平的符号方程式 (Balanced Symbol Equation)**：在化学式前添加**系数 (Coefficients)**，使得反应前后**每种原子的总数相等**。这是**质量守恒定律 (Law of Conservation of Mass)** 的直接数学体现：

$$\sum (\text{atoms of each element in reactants}) = \sum (\text{atoms of each element in products})$$

4. **第四层 — 完整方程式（含状态符号）**：把状态符号写进方程式。

**第四层 — 完整方程式（含状态符号）**：在每个化学式后标注**状态符号 (State Symbols)**：
**Level 4 — Complete Equation with State Symbols**: **State symbols** are added after each chemical formula:

- $(s)$ — solid（固体）
- $(l)$ — liquid（液体）
- $(g)$ — gas（气体）
- $(aq)$ — aqueous solution（水溶液）

- $(s)$ — solid
- $(l)$ — liquid
- $(g)$ — gas
- $(aq)$ — aqueous solution

状态符号是考纲要求。题干或该题评分要求写状态符号时，应按实际条件写对；其他情况下不要假定单有状态符号就另给一分。可参考 `0620_s26_ms_42` 的化学方程式通用说明，具体按该题核对。

State symbols are a syllabus skill. Include the correct symbols when the question or its mark scheme requires them; do not assume they are always a separately awarded mark. Follow the instruction and the scheme for the particular item.

**拆开讲｜由已知信息推方程式**：

**Step by step — deducing an equation from given information**:

1. 写出反应物与生成物的化学式
2. 在各化学式前添加系数使方程式配平
3. 按题目给出的信息补上状态符号——$(s)$、$(l)$、$(g)$、$(aq)$

1. Write the reactants and products with their formulae
2. Balance the equation by putting coefficients in front of the formulae
3. Add the state symbols — $(s)$, $(l)$, $(g)$, $(aq)$ — given in the information

**例题 1。** 加热固体碳酸钙，生成固体氧化钙和二氧化碳气体。写出带状态符号的方程式。思路：先写式，再点数配平，最后按"加热固体、生成气体"补状态。

**Example 1.** Heating solid calcium carbonate gives solid calcium oxide and carbon dioxide gas. Write the equation with state symbols. Reasoning: write the formulae, count atoms to balance, then add states from "solid heated, gas formed".

<details class="note">
<summary>参考答案 / Answer</summary>
<p>化学式：$\text{CaCO}_3 \rightarrow \text{CaO} + \text{CO}_2$（两边已配平：Ca 1、C 1、O 3）。补状态：$\text{CaCO}_3(s) \rightarrow \text{CaO}(s) + \text{CO}_2(g)$。Ca 1, C 1 and O 3 on both sides, so no coefficients are needed.</p>
</details>

**Core 自测。** 氢气在氧气中燃烧生成液态水。写配平后的方程式及状态符号，并指出方程式右侧有多少个氢原子。

<details class="note">
<summary>参考答案</summary>
<p>2H₂(g) + O₂(g) → 2H₂O(l)。右侧的系数 2 乘以下标 2，共有 4 个氢原子。</p>
</details>

**Core 自测｜方程式和状态符号 / Equations and state symbols.**

1. 锌与稀硫酸反应，生成硫酸锌溶液和氢气。先写文字方程式，再写配平的符号方程式及状态。Zinc reacts with dilute sulfuric acid to form zinc sulfate solution and hydrogen. Write the word equation and then the balanced symbol equation with states.
2. 硝酸银和氯化钠的水溶液混合后生成氯化银沉淀，硝酸钠留在溶液中。补全状态符号。Dissolved silver nitrate and sodium chloride form a silver chloride precipitate. Sodium nitrate stays dissolved. Add states to AgNO₃(…) + NaCl(…) → AgCl(…) + NaNO₃(…).
3. 把 4Mg + 2O₂ → 4MgO 的系数约为最简整数。Reduce the coefficients to the smallest whole numbers.

<details class="note">
<summary>参考答案 / Answers</summary>
<p>1. 锌 + 硫酸 → 硫酸锌 + 氢气。Zinc + sulfuric acid → zinc sulfate + hydrogen. Zn(s) + H₂SO₄(aq) → ZnSO₄(aq) + H₂(g).</p>
<p>2. AgNO₃(aq) + NaCl(aq) → AgCl(s) + NaNO₃(aq)。沉淀是固体。The precipitate is a solid.</p>
<p>3. 全部系数除以 2。Divide all coefficients by 2 to give 2Mg + O₂ → 2MgO.</p>
</details>

2026 年 5–6 月 Paper 42 的通用评分说明接受化学上正确的倍数或分数系数，具体题另有要求时按该题执行。The general guidance accepts chemically correct multiples or fractions unless the item specifies otherwise. [评分细则 / Mark scheme](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s26_ms_42.pdf#page=4)

**易错：** 配平时改下标。把 O₂ 改成 O 来"配平"会改变物质本身。第二个高频错误是状态符号写错位置或漏写：符号写在化学式后面、括号里、小写；"(aq)" 不是 "(AQ)"，也不是 "(l)"。第三个是把 (aq) 和 (l) 混用——硫酸铜溶液要写 (aq)，熔融的才写 (l)。

**Watch out:** balancing by changing subscripts. Turning O₂ into O to "make it balance" changes the substance itself. The second frequent error is a misplaced or missing state symbol: it goes after the formula, in brackets, in lower case; "(aq)" is not "(AQ)" and not "(l)". The third is confusing (aq) with (l): a copper(II) sulfate solution is (aq), and only a molten substance is (l).

### 3.1.6 化学方程式中系数的含义 (The Dual Meaning of Coefficients in Chemical Equations)
*考纲 3.1.4（Core）*

**引入。** 2H₂ + O₂ → 2H₂O 里的三个数字，数的是分子还是克？在 Core 层次，它数的是**粒子**：两个氢气分子与一个氧气分子反应，生成两个水分子。克数的换算要靠相对质量（§3.2.4），而"摩尔比"的说法属于 Supplement，Core 不作要求。

**Introduction.** Do the numbers in 2H₂ + O₂ → 2H₂O count molecules or grams? At Core level they count **particles**: two hydrogen molecules react with one oxygen molecule to give two water molecules. Converting to grams needs relative mass (§3.2.4), and the "mole ratio" wording belongs to the Supplement and is not required at Core.

**直觉。** 系数像"配比"。家里做饭，一份米配两份水；这里是"两份氢气配一份氧气"。配比说的是份数之间的关系，与每份有多重无关。类比失效处：化学反应里的"份"必须同时适用于所有物质，不能只给氢气乘以 2。

**Intuition.** A coefficient behaves like a mixing ratio: one measure of rice to two of water becomes here "two measures of hydrogen to one of oxygen". A ratio speaks about the number of measures, not how heavy each one is. Where the analogy fails: in a reaction the "measure" must apply to every substance at once; you cannot multiply hydrogen by 2 alone.

**正式表述。** 化学方程式中的系数具有**微观含义**：反应中原子/分子/离子之间的数目比。
Coefficients in a chemical equation carry a **microscopic meaning**: the ratio of the number of atoms/molecules/ions involved in the reaction.

**拆开讲。** 把系数读成"份数"，按三步：

**Step by step.** Reading a coefficient as a number of portions, in three steps:

1. 先确认方程式已配平（两边每种原子数相等）。
2. 在式中读出各物质的系数，写成**最简整数**（4Mg + 2O₂ → 4MgO 应写成 2Mg + O₂ → 2MgO）。
3. 说出"几份对几份"：2Mg + O₂ → 2MgO 是 2 份镁对 1 份氧气对 2 份氧化镁。

**例题 1。** 在 2Mg + O₂ → 2MgO 中，如果 4 个镁原子完全反应，会消耗几个氧分子、生成几个氧化镁粒子？思路：把系数读成个数，再同比放大。

**Example 1.** In 2Mg + O₂ → 2MgO, if 4 magnesium atoms react completely, how many oxygen molecules are used and how many magnesium oxide particles form? Reasoning: read the coefficients as counts, then scale up in the same ratio.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>系数比 2:1:2，4 个 Mg 原子是"2 份"的两倍，所以消耗 2 个 O₂ 分子，生成 4 个 MgO。The 2:1:2 ratio doubles to give two O₂ molecules and four MgO.</p>
</details>

**易错：** 把系数读成质量。2Mg + O₂ → 2MgO 中的 2 不是"2 g"。另一错误是以为系数可以写成分数或任意倍数就不必化简——答卷上应写最简整数比（题目特别给出其他条件时按题目）。

**Watch out:** reading a coefficient as a mass. The 2 in 2Mg + O₂ → 2MgO is not "2 g". Another error is leaving an unbalanced multiple in place: write the smallest whole-number ratio in your answer unless the question states otherwise.

## 3.2 Relative Masses — 相对质量 (Relative Masses of Atoms and Molecules)

### 3.2.1 为什么需要"相对质量"？ (Why Do We Need "Relative Mass"?)
*考纲 3.2.1（Core）*

**引入。** 你要说明一个原子的质量是多少，用克就要写成 10⁻²³ 开头的一串小数。这样的数字既不好记，也没法比较。化学家真正想要的问题是：镁原子是碳原子的几倍重？

**Introduction.** To state the mass of one atom in grams you end up with a string of decimals starting at 10⁻²³. Such numbers are hard to remember and hard to compare. The question chemists really wanted to ask was: how many times heavier is a magnesium atom than a carbon atom?

**直觉。** 你和朋友比身高，不说"我一米七、他一米六"，也可以说"我比他高一点"。只要大家用同一把尺子，比出来的数就够用了。化学家选的"尺子"是碳-12 原子质量的十二分之一。类比失效的地方在于：身高有单位（米），相对质量故意不要单位，因为它只是比值。

**Intuition.** Instead of saying "I am 1.7 m and he is 1.6 m", you can say "I am a little taller than him". One shared ruler gives you a usable number. The ruler chemists chose is one twelfth of the mass of a carbon-12 atom. Where the analogy fails: height has a unit, and relative mass deliberately has none, because it is only a ratio.

**正式表述。** 原子是极其微小的粒子，其绝对质量太小，直接用于日常化学计算极为不便。因此，化学家选择了一个**参照标准**，建立了一个**相对标度**。
Atoms are extraordinarily tiny particles, and their absolute masses are far too small to be used conveniently in chemical calculations. Chemists therefore chose a **reference standard** and built up a **relative scale**.

**拆开讲。** 这个标度有三条约定：

**Step by step.** This scale rests on three conventions:

1. **参照标准**：用碳-12 原子质量的 1/12 作为基准。
2. **只报倍数**：每种原子的相对质量都是"比基准重多少倍"，所以没有单位。
3. **同一个基准供所有人用**：正因为基准统一，两个不同原子的相对质量才能直接相除、相加（§3.2.2、§3.2.3 的算法都建立在这上面）。

**例题 1。** 一个 Mg 原子的质量是 3.99 × 10⁻²³ g，一个 ¹²C 原子是 1.99 × 10⁻²³ g。求镁的 $A_r$。思路：$A_r$ 是"与 1/12 个碳-12 相比"，所以先把碳的质量除以 12 作基准。

**Example 1.** One Mg atom has mass 3.99 × 10⁻²³ g and one ¹²C atom has mass 1.99 × 10⁻²³ g. Find $A_r$ for magnesium. Reasoning: $A_r$ compares a mass with one twelfth of a carbon-12 atom, so divide the carbon mass by 12 to get the reference.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>基准 = 1.99 × 10⁻²³ ÷ 12 = 1.66 × 10⁻²⁴ g，故 $A_r(\text{Mg}) = 3.99 \times 10^{-23} \div 1.66 \times 10^{-24} = 24.0$，无单位。The reference is 1.66 × 10⁻²⁴ g, so $A_r(\text{Mg}) = 24.0$ with no unit.</p>
</details>

**易错：** 以为"相对质量小就说明原子真的轻"是一个测量结论——它只是比值；也不要以为相对质量可以拿来报"多少克"。比的是彼此，不是克数。

**Watch out:** treating a relative mass as a measured absolute mass. It is only a ratio, so it compares atoms with each other and never gives grams.

### 3.2.2 相对原子质量 (Relative Atomic Mass, $A_r$)
*考纲 3.2.1（Core）*

**引入。** 你在周期表上看到氯的 $A_r$ 是 35.5。可氯原子只有 35 和 37 两种吗？为什么是 35.5 这个"中间数"？

**Introduction.** On the periodic table chlorine has $A_r$ = 35.5. But chlorine atoms come as 35 and 37 only — so why is the value 35.5, a number in between?

**直觉。** 因为自然界里气体氯不是只有一种原子：约 75% 是 ³⁵Cl，约 25% 是 ³⁷Cl。相对原子质量是"按数量加权后的平均"。类比：一个班 75% 的同学身高 1.6 m、25% 是 1.8 m，班里平均身高就是 1.65 m。类比失效的地方：原子不会"平均"，只是数据上取加权平均；而且同位素质量用的是相对同位素质量，不是精确的绝对质量。

**Intuition.** Natural chlorine is not one kind of atom: about 75% is ³⁵Cl and about 25% is ³⁷Cl. The relative atomic mass is that weighted average. Analogy: if 75% of a class is 1.6 m tall and 25% is 1.8 m, the class average is 1.65 m. Where the analogy fails: atoms are not "averaged" physically; the weighted average is a bookkeeping device, and the isotope masses used are relative isotopic masses, not absolute masses.

**正式表述。** **定义。** 元素的相对原子质量 $A_r$ 是该元素各同位素按丰度加权得到的平均原子质量与一个碳-12 原子质量的十二分之一的比值。
**Definition.** An element’s relative atomic mass, $A_r$, is the abundance-weighted average mass of its isotopes compared with one twelfth of the mass of one carbon-12 atom.

$$A_r \text{ of an element} = \frac{\text{the average mass of one atom of the element}}{\frac{1}{12} \times \text{the mass of one atom of }^{12}\text{C}}$$

**这一定义的四个关键内涵**：
**Four critical aspects of this definition**:

**（1）参照标准／Reference.** 答题用碳-12 原子质量的 1/12 作比较基准。Use one twelfth of the mass of a carbon-12 atom as the reference.

**（2）加权平均／Weighted average（Supplement 2.3.4 计算）。** Aᵣ 是相对同位素质量的加权平均，不是有质量单位的量。$m_i$ 是无单位相对同位素质量；如丰度是 75%，百分数数值 $p_i$ 取 75，小数丰度 $f_i$ 取 0.75。题给质量数近似时才代质量数。

Aᵣ is a weighted average of dimensionless relative isotopic masses $m_i$. For an abundance of 75% set the percentage number $p_i$ to 75 or the fraction $f_i$ to 0.75. Use a mass number only as a stated approximation.

$$A_r = \frac{\sum_i m_i p_i}{100} = \sum_i m_i f_i$$

**（3）$A_r$ 是无量纲量**：因为它是两个质量的比值，单位"约去"了。但在本课程的精度下，$A_r$ 的数值等于"1 mol 该元素原子的质量（以克为单位）"。
**(3) $A_r$ is Dimensionless**: Because it is a ratio of two masses, the units "cancel out." However, **numerically**, the $A_r$ value is equal at this precision to "the mass (in grams) of 1 mole of atoms of that element" — this coincidence is the cornerstone of the mole concept.

**（4）质量数／Mass number.** 单一同位素的质量数（质子数＋中子数）可作粗略的相对同位素质量近似；不能把它当作这个元素的加权 Aᵣ。The mass number may approximate the relative mass of a specified isotope, not the element's weighted Aᵣ.

**拆开讲。** Core 层次要会做两件事：说出基准，和把丰度代进加权平均（公式已在上面给出）。

**Step by step.** At Core you must do two things: state the reference, and substitute abundances into the weighted average given above.

1. 写出定义里的分母：碳-12 原子质量的 1/12。
2. 把每种同位素的相对同位素质量（题给质量数就代质量数）乘以它的丰度。
3. 逐项相加；用百分数时再除以 100，用小数时直接得结果。
4. 结果不带单位，位数按题目要求。

**Core 自测。** 填空：元素的 Aᵣ 是该元素各同位素的____质量与一个 $^{12}\mathrm{C}$ 原子质量的____之比；Aᵣ____（有／无）单位。若 Cl 的 Aᵣ = 35.5，求 Cl₂ 的 Mᵣ。

<details class="note">
<summary>参考答案</summary>
<p>加权平均（平均）；1/12；无。Mᵣ(Cl₂) = 2 × 35.5 = 71，同样无单位。</p>
</details>

**Core practice.** Fill in the blanks: the Aᵣ of an element is the ______ mass of its isotopes compared with ______ of the mass of one $^{12}\mathrm{C}$ atom. Aᵣ has ______ units. If Aᵣ(Cl) = 35.5, find Mᵣ(Cl₂).

<details class="note">
<summary>Answer</summary>
<p>Weighted average (average); one twelfth (1/12); no. Mᵣ(Cl₂) = 2 × 35.5 = 71, also unitless.</p>
</details>

**易错：** 把质量数当成元素的 $A_r$。镁的质量数是 24，$A_r$ 也接近 24，这是巧合；氯有 35 和 37 两种同位素，谁都不是 35.5。另一错误是把丰度的小数与百分数混用（一项写 0.75、一项写 75，却都除以 100）。

**Watch out:** confusing a mass number with an element's $A_r$. For magnesium the mass number 24 and $A_r$ ≈ 24 happen to agree; chlorine has isotopes of 35 and 37 and neither is 35.5. Another error is mixing fraction and percentage abundances, using 0.75 in one term and 75 in another and dividing them all by 100.

### 3.2.3 相对分子质量 (Relative Molecular Mass, $M_r$)
*考纲 3.2.2（Core）*

**引入。** 如果 $A_r$ 是"一个原子有多重"，那么 H₂O 这个分子的相对质量怎么来？不可能再查一次表——周期表里没有"水"这一行。

**Introduction.** If $A_r$ tells you how heavy one atom is, where does the relative mass of the H₂O molecule come from? You cannot look it up: there is no "water" row in the periodic table.

**直觉。** 分子就是原子的组合，所以它的相对质量是各部分之和——2 × 1 + 16 = 18。加法之所以成立，是因为相对质量本来就是"相对于同一把尺子的倍数"，倍数可以直接相加。类比失效的地方：NaCl 也按 23 + 35.5 = 58.5 加，但它里面没有分子，"相对分子质量"这个名字在这里并不准确，正确的叫法是相对式量。

**Intuition.** A molecule is a combination of atoms, so its relative mass is the sum of the parts: 2 × 1 + 16 = 18. The addition works because relative masses are multiples of one shared ruler, and multiples can be added. Where the analogy fails: NaCl also adds up as 23 + 35.5 = 58.5, yet it contains no molecules, so the name "relative molecular mass" is not accurate there; the correct name is relative formula mass.

**正式表述。** **定义**：
**Definition**:

$$M_r \text{ of a molecule} = \sum A_r \text{(of all atoms in the molecule)}$$

这是一个**加和性原理 (Additivity Principle)** 的直接应用：整体的相对质量等于各部分相对质量之和。
This is a direct application of the **Additivity Principle**: the total relative mass of a whole equals the sum of the relative masses of its parts.

例如元素 Cl 的 Aᵣ 为 35.5，Cl₂ 的 Mᵣ 为 71，NaCl 的相对式量为 58.5，均无单位。
For example, Aᵣ(Cl) = 35.5, Mᵣ(Cl₂) = 71 and the relative formula mass of NaCl is 58.5. These numbers are unitless.

**重要概念区分**：
**Important Conceptual Distinctions**:

- **相对分子质量 ($M_r$)**：严格用于**以共价键结合并以独立分子形式存在**的物质。如 $\text{H}_2\text{O}$、$\text{CO}_2$、$\text{CH}_4$。
- **相对式量 (Relative Formula Mass, 也记作 $M_r$)**：用于**不以独立分子形式存在**的物质，如离子化合物 ($\text{NaCl}$、$\text{MgO}$)、巨型共价结构 ($\text{SiO}_2$) 等非分子物质（金属单质通常直接用 $A_r$）。计算方式相同（累加各原子的 $A_r$），但术语上不称"相对分子质量"因为该物质中没有独立的分子实体。

- **Relative Molecular Mass ($M_r$)**: Strictly applies to substances that **exist as discrete molecules** held together by covalent bonds. Examples: $\text{H}_2\text{O}$, $\text{CO}_2$, $\text{CH}_4$.
- **Relative Formula Mass (also denoted $M_r$)**: Used for substances that **do not exist as discrete molecules**, such as ionic compounds ($\text{NaCl}$, $\text{MgO}$), metals, and giant covalent structures ($\text{SiO}_2$). The calculation method is identical (summing the $A_r$ of all constituent atoms), but the term "molecular" is avoided because no discrete molecular entities exist in the substance.

**拆开讲。** 算一个式子的相对质量，按三步：

**Step by step.** Three steps give the relative mass of a formula:

1. 把式子里每种元素的原子个数数出来；括号里的下标要乘到整个基团上（Ca(OH)₂ 有两个 OH）。
2. 查每种元素的 $A_r$（用题目给的值）。
3. 逐个相乘再相加，结果不写单位。

**Core 自测。** 用 Ca = 40、N = 14、O = 16 求 Ca(NO₃)₂ 的相对式量。Find the relative formula mass of Ca(NO₃)₂.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>Mᵣ = 40 + 2 × (14 + 3 × 16) = 164，无单位 / unitless.</p>
</details>

**易错：** 忘记括号。Ca(OH)₂ 若算成 40 + 16 + 1 = 57，就漏了一个 OH。另一高频错误是把下标与系数混起来：2H₂O 的 2 是系数，不影响 $M_r$；$M_r$ 只看一个式单位。

**Watch out:** forgetting the bracket. Computing Ca(OH)₂ as 40 + 16 + 1 = 57 loses one OH group. Another frequent error is mixing a coefficient with a subscript: the 2 in 2H₂O is a coefficient and does not change $M_r$, which refers to one formula unit only.

### 3.2.4 反应质量的简单比例计算（Core 层级） (Simple Proportional Calculations of Reacting Masses (Core Level))
*考纲 3.2.3（Core，不涉及摩尔概念）*

**引入。** 你已经会算 $M_r$ 了。现在给你 2.4 g 镁和足量的氧，问能生成多少氧化镁。不用摩尔，能不能算出来？

**Introduction.** You can now work out an $M_r$. Given 2.4 g of magnesium and plenty of oxygen, how much magnesium oxide forms — without using the mole at all?

**直觉。** 能。2Mg + O₂ → 2MgO 的系数比是 2:2，也就是"2 份 Mg 对 2 份 MgO"。1 份 Mg 有 24 个质量单位，1 份 MgO 有 40 个。所以质量比是 2 × 24 : 2 × 40 = 48:80。给它 2.4 g，就把三项同时缩成 1/20。类比：配方里"3 杯面配 1 杯水"，做一半就全减半。类比失效的地方：这里的"份"不能随便改，必须是配平方程式的系数乘以相对质量。

**Intuition.** Yes. In 2Mg + O₂ → 2MgO the coefficient ratio is 2:2, two portions of Mg to two portions of MgO. One portion of Mg has 24 mass units and one portion of MgO has 40, so the mass ratio is 2 × 24 : 2 × 40 = 48 : 80. Give it 2.4 g and you scale all three terms by 1/20. Analogy: a recipe of three cups of flour to one of water can be halved. Where the analogy fails: the "portion" here must be the coefficient times the relative mass; it cannot be invented.

**正式表述。** 在不引入摩尔概念的情况下，可以利用**质量守恒定律**和**相对质量**直接进行简单比例计算。
Without introducing the mole concept, simple proportional calculations can be performed using the **Law of Conservation of Mass** and **relative masses**.

核心思想是：化学方程式中各物质的系数比 = 各物质的**微粒数之比**。如果已知某反应物的质量，可以通过 $A_r$ 或 $M_r$ 换算成"份数"，再利用系数比推算其他物质的质量。
The core idea is: the ratio of coefficients in a chemical equation equals the **ratio of the numbers of particles** of each substance. If the mass of one reactant is known, it can be converted into a "number of portions" using $A_r$ or $M_r$, and then the coefficient ratio can be used to calculate the masses of other substances.

这一量纲分析的基础是：
The basis of this dimensional analysis is:

$$\text{(relative mass of A)} \times \text{(coefficient of A)} \propto \text{(actual mass of A)}$$

这种比例关系本质上源于**道尔顿的原子论**（拓展／选读，考纲外背景；Extension, optional）：化学反应是原子重新组合的过程，原子本身不灭，每种原子的质量在反应前后保持不变。
This proportional relationship originates from **Dalton's Atomic Theory** (Extension, optional; background beyond the syllabus): chemical reactions involve the rearrangement of atoms; atoms themselves are indestructible, and the mass of each type of atom remains unchanged before and after the reaction.

**拆开讲。** 三个步骤：

**Step by step.** Three steps:

1. 写出配平方程式，确认系数。
2. 算"系数 × 相对质量"，得到各物质的质量比。
3. 用比例的缩放，把已知质量的倍数用到要求的物质上。

**例题 1。** 从 $2\text{H}_2 + \text{O}_2 \rightarrow 2\text{H}_2\text{O}$ 求三种物质的反应质量比。思路：系数乘各自的相对分子质量，逐项列成表。

**Example 1.** Find the reacting mass ratio of the three substances in $2\text{H}_2 + \text{O}_2 \rightarrow 2\text{H}_2\text{O}$. Reasoning: multiply each coefficient by its relative molecular mass and tabulate the results.

| 质量比 / Mass ratio | H₂ | O₂ | H₂O |
|---|---:|---:|---:|
| 系数 × 相对分子质量 / Coefficient × relative molecular mass | 2 × 2 = 4 | 1 × 32 = 32 | 2 × 18 = 36 |

**Core 自测。** MgCO₃(s) → MgO(s) + CO₂(g)。生成 5.0 g MgO 需要多少 MgCO₃？两者相对式量分别为 84 和 40。Find the mass of MgCO₃ needed to form 5.0 g MgO. [Oct/Nov 2019 0620/23 Q9](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w19_qp_23.pdf#page=4)

<details class="note">
<summary>参考答案 / Answer</summary>
<p>系数比 1:1，质量比 84:40。1:1 coefficients give a mass ratio of 84:40. m(MgCO₃) = 5.0 × 84 ÷ 40 = 10.5 g，为原题选项值。</p>
</details>

**天平读数 / Mass on a balance.** Topic 6 的实验中，CO₂ 逸出锥形瓶，天平所称的烧瓶及其内容物的质量减小。核算总质量时要计入逸出的 CO₂。The balance reading falls as CO₂ leaves the flask. Include the escaped CO₂ in the total mass. [Topic 6 装置 B](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE6_cn.md#L136)

**易错：** 用"物质相对分子质量之比"代替"系数 × 相对质量之比"。在 MgCO₃ → MgO + CO₂ 中系数都是 1，用哪个都对；但在 2Mg + O₂ → 2MgO 中若只拿 24:40 去比，就会漏掉 MgO 前的 2。另一错误是把天平读数当成"反应物总质量"——气体逸出后读数变小，质量守恒要求把逸出的 CO₂ 也算进生成物。

**Watch out:** using the ratio of relative molecular masses instead of the ratio of coefficient × relative mass. Where every coefficient is 1, as in MgCO₃ → MgO + CO₂, either ratio works; in 2Mg + O₂ → 2MgO a bare 24:40 would miss the 2 in front of MgO. Another error is reading the balance as the total mass of the reactants: once gas escapes the reading falls, and conservation of mass requires you to count the escaped CO₂ as part of the products.

## 3.3 The Mole and the Avogadro Constant — 摩尔与阿伏伽德罗常数

**考纲 3.3**　Core 要求识别浓度单位 g/dm³ 与 mol/dm³。其余摩尔换算和化学计量计算属于 Supplement。

### 3.3.5 溶液浓度：两种表达方式及其换算 (Concentration of Solutions: Two Expressions and Their Conversion)
*考纲 3.3.1（Core）*

**引入。** 两杯糖水一样甜吗？光说"放了 10 g 糖"不够——还得知道是多少水。浓度就是"每单位体积里有多少溶质"的说法，而 Core 只要求你认出它的两个单位。

**Introduction.** Are two cups of sugary water equally sweet? Saying "10 g of sugar was added" is not enough without knowing how much water. Concentration says how much solute sits in a unit volume of solution, and at Core you only have to recognise its two units.

**直觉。** 浓度像"每升多少钱"的标价：体积是分母，溶质是分子。同一杯溶液有两种标法——按质量（g/dm³）和按物质的量（mol/dm³）。类比失效处：分母是**溶液**的体积，不是溶剂的体积；"每 dm³ 溶液"不等于"每 100 g 水"。

**Intuition.** Concentration is a price per litre: volume in the denominator, solute in the numerator. The same solution can be priced by mass (g/dm³) or by amount (mol/dm³). Where it fails: the denominator is the volume of the *solution*, not of the solvent; "per dm³ of solution" is not "per 100 g of water".

**正式表述。** 浓度描述一定体积的溶液中含有多少溶质。
Concentration describes how much solute is dissolved in a given volume of solution.

**（1）质量浓度 (Concentration in g/dm³)**：单位 $\text{g/dm}^3$，表示每 1 dm³ 溶液中含溶质的质量（g）。
**(1) Mass Concentration (g/dm³)**: the unit $\text{g/dm}^3$ gives the solute mass in grams per 1 dm³ of solution.

**（2）物质的量浓度 (Concentration in mol/dm³)**：单位 $\text{mol/dm}^3$，表示每 1 dm³ 溶液中含溶质的物质的量（mol）。
**(2) Molar Concentration (mol/dm³)**: the unit $\text{mol/dm}^3$ gives the amount of solute in moles per 1 dm³ of solution.

**关于 dm³ 和 cm³**：$1 \text{ dm}^3 = 1 \text{ L}$（升），$1 \text{ dm}^3 = 1000 \text{ cm}^3$；在许多情境下你会看到 $\text{mol/L}$，它在数值上等同于 $\text{mol/dm}^3$。
**On dm³ and cm³**: $1 \text{ dm}^3 = 1 \text{ L}$ (litre) and $1 \text{ dm}^3 = 1000 \text{ cm}^3$; $\text{mol/L}$ is numerically identical to $\text{mol/dm}^3$.

**拆开讲。** 认单位的四步：

**Step by step.** Four steps for recognising a unit:

1. 看斜杠后面是什么：**/dm³** 表示"每 1 dm³ 溶液"。
2. 看斜杠前面是什么：g 是质量，mol 是物质的量——这正是两个单位的唯一区别。
3. 排除 kg、cm³、g/L 等写法：Core 只认 g/dm³ 与 mol/dm³。
4. 检查体积单位是 dm³：若题目给 cm³，除以 1000 换算（$250\text{ cm}^3 = 0.250\text{ dm}^3$）。

**Core 自测 / Practice.** g、mol、cm³、g/dm³ 和 mol/dm³ 中，哪两个可作浓度单位？Which two can be units of concentration?

<details class="note">
<summary>参考答案 / Answer</summary>
<p>g/dm³ 表示单位体积溶液所含溶质的质量，mol/dm³ 表示单位体积溶液所含溶质的物质的量。g/dm³ gives the solute mass per unit volume of solution. mol/dm³ gives the moles of solute per unit volume.</p>
</details>

**Core 自测。** 解释 g/dm³ 与 mol/dm³ 中“/dm³”的含义。What does “/dm³” mean in each unit?

<details class="note">
<summary>参考答案 / Answer</summary>
<p>g/dm³：每 1 dm³（1 L）溶液中含溶质的质量（g）。mol/dm³：每 1 dm³ 溶液中含溶质的物质的量（mol）。两者都是“每单位体积溶液”，不是每单位体积溶剂。Both express the amount per 1 dm³ of solution, not per dm³ of solvent.</p>
</details>

**易错：** 把 250 cm³ 直接当成 250 代进"每 dm³"，结果大 1000 倍；以及把溶液的体积当成水的体积（"加水到 250 cm³"≠"加水 250 cm³"）。另外，mol/dm³ 不是物质的量的单位，它描述的是浓度。

**Watch out:** substituting 250 cm³ as 250 into a "per dm³" statement, which is a thousand times too large; and taking the volume of water for the volume of solution ("made up to 250 cm³" is not "250 cm³ of water added"). Also, mol/dm³ is not a unit of amount of substance: it describes a concentration.

## Paper 2 / Paper 4 题型对照（Core 题型）

> 本表只列 Core 题型（Core 3.1.1–3.1.4、3.2.1–3.2.3、3.3.1）。Supplement 题型（离子方程式、实验式、摩尔与气体体积、限量试剂、产率与纯度、滴定、结晶水等）见完整版 `supplement/IG_CHEM_CAIE3_cn.md` 的题型表。

| Paper 2（选择题） | Paper 4（结构题） |
| --- | --- |
| 识别分子式、相对原子质量与相对分子质量的定义，或计算 $M_r$（Core 3.1.2、3.2.1–2；本库 P2 见 May/June 2026 0620/22 Q9 的 $A_r$/$M_r$ 定义辨析） | 说明 $A_r$ 的比较基准、计算 $M_r$（Core 3.2.1–2；本库 P4 如 Oct/Nov 2025 0620/43 Q1(c)(i)、Oct/Nov 2024 0620/41 Q4(a)(iii)） |
| 由模型或图示中的原子数目推出化学式（Core 3.1.3；本库 P2 未见） | 从粒子图数出各元素原子数并写化学式（Core 3.1.3；本库 P4 未见） |
| 选出配平的方程式（Core 3.1.4；本库 P2 如 May/June 2025 0620/22 Q8）；选出正确的状态符号（本库 2023–2026 P2 未见，按考纲保留） | 由文字方程式写配平符号方程式、补状态符号（Core 3.1.4；本库 P4 如 `0620_w25_qp_42` Q1(b) 命名并配状态；完整书写方程式以正文自测补练） |
| 用系数 × 相对质量建立比例并求反应质量（Core 3.2.3；◻ 外部引用 Oct/Nov 2019 0620/23 Q9，本库未收录，无法核验） | 由配平方程式的系数与相对质量做简单比例计算（Core 3.2.3；本库 17 套 P4 反应质量题均用摩尔，库内未见纯质量比题，按考纲保留） |
| 识别浓度单位 g/dm³ 与 mol/dm³（Core 3.3.1；本库 P2 仅见 mol/dm³ 计算，如 May/June 2025 0620/22 Q9，单位识别题未见） | 在题给数据中辨认浓度单位（Core 3.3.1；浓度计算属 Supplement 3.3.5，Core 不要求） |
| 写出考纲点名元素的符号与化合物化学式（Core 3.1.1） | 写出考纲点名物质的化学式（Core 3.1.1） |

> 表中「本库」指库内 25 套真题（6 套 P2、1 套 P3、17 套 P4、1 套 P6）；「未见」仅表示该库未检出，不代表历年从未考过或今后不考。

**Paper 1 / Paper 3（Core）题型指引。** 本库未收 Paper 1，Paper 3 仅 1 套，未据此核验 Topic 3 题型。Core 卷只考上述 8 条 Core 目标，常见问法为：写指定物质化学式；判断分子式、相对式量的说法；数粒子图原子写式；配平并补状态符号；$A_r$、$M_r$ 定义与 $M_r$ 计算；用质量比求反应质量；辨认 g/dm³ 与 mol/dm³。摩尔、实验式、离子方程式、限量试剂和滴定计算不属于 Core 要求。

## 一页背诵版（Core）

- 化学式给出元素种类和原子个数比；**分子式**给出**一个分子**中各元素原子的实际数目。
- 由粒子图写分子式：先分清一个分子，再数原子；下标 1 不写。
- 写方程式：先写化学式，再改系数使各元素原子数相等，最后按题给补 $(s)$、$(l)$、$(g)$、$(aq)$；只改系数，不改下标。
- $A_r$ 是该元素各同位素的（按丰度）平均质量与 $^{12}\mathrm{C}$ 原子质量 1/12 的比值；无单位。
- $M_r$ = 分子中各原子的 $A_r$ 之和；离子化合物与巨型结构用“相对式量”，算法相同。
- 反应质量比 = 系数 × 相对质量；Core 计算不用摩尔。
- 浓度单位：g/dm³（每 dm³ 溶液含溶质质量）与 mol/dm³（每 dm³ 溶液含溶质物质的量）；1 dm³ = 1000 cm³。

**综合自测。** ①2Mg + O₂ → 2MgO 中，如果生成 0.80 g MgO（$M_r = 40$），需要多少镁（$A_r = 24$）？②把 250 cm³ 溶液写成 dm³，并说出 g/dm³ 中"/dm³"的含义。

<details class="note">
<summary>参考答案</summary>
<p>①质量比 2 × 24 : 2 × 40 = 48:80，故 m(Mg) = 0.80 × 48 ÷ 80 = 0.48 g。②250 cm³ = 0.250 dm³；g/dm³ 表示每 1 dm³ 溶液含溶质的质量（g）。The mass ratio 48:80 gives 0.48 g of magnesium; 250 cm³ is 0.250 dm³, and g/dm³ is the solute mass per 1 dm³ of solution.</p>
</details>

---

## 附：化学计量学关键实验操作指南（Supplement 拓展）

**AO3／English counterpart.** 以下中文操作与例题可到独立英文版的 Appendix A（氧化镁）、B（结晶水）和 C（电解水）逐节对照；操作以学校实验室的指导为准。Use the corresponding Appendix A–C in the English edition for the parallel worked examples.

**Core 范围提示。** 附录 A、B 的定量计算使用摩尔（Supplement 3.3.7 的应用），不属于 Core 要求；Core 考生只需理解实验步骤、恒重判断与误差分析，摩尔计算可跳过，完整讲解见 `supplement/IG_CHEM_CAIE3_cn.md` 的对应附录。**Mole calculations in Appendices A and B are Supplement extension (an application of 3.3.7) and are not required for Core; Core candidates need only the procedure, the constant-mass test and the error analysis.**

### A. 实验式的测定——氧化镁的合成（Supplement 3.3.7 应用）

每次称量应保持坩埚盖的使用一致。

**实验目的**：用样品增重估计参与反应的氧，求 MgO 的实验式。称量的样品从空气获得了氧，所以样品本身会增重；质量守恒须把参加反应的气体也计入。

**反应**：$2\text{Mg}(s) + \text{O}_2(g) \rightarrow 2\text{MgO}(s)$

**装置**：带盖坩埚、泥三角、三脚架、本生灯、天平、坩埚钳。每次称量用同一坩埚与盖，按教师指示使用热器材。

**详细步骤**：

| 步序 | 操作 | 记录/现象 |
|------|------|---------|
| 1 | 用干净的坩埚钳夹取空坩埚并连盖一起称量质量 $m_1$ | 例如 20.00 g |
| 2 | 先除去镁条表面的氧化膜，再将清洁后的镁条卷成螺旋状放入坩埚，连盖称量 $m_2$ | $m_{\text{Mg}} = m_2 - m_1$。原有氧化膜会使之后测得的增重偏小 |
| 3 | 将坩埚放在泥三角上，用本生灯强火加热 | 镁燃烧发出**耀眼白光** |
| 4 | 用坩埚钳夹住坩埚盖，稍盖住坩埚口（留缝进空气） | 防止氧化镁粉末逸出 |
| 5 | 观察发光何时结束。按教师指示反复加热、冷却至室温、称量 | 连续两次冷却后的质量应在天平精度内一致 |
| 6 | 记录最终恒重为 $m_3$ | $m_{\text{MgO}} = m_3 - m_1$ |

**数据记录与计算示例**：

| 测量值 | 数据 |
|--------|------|
| 空坩埚及盖质量 $m_1$ | 20.00 g |
| 坩埚 + 盖 + 镁条质量 $m_2$ | 20.36 g |
| 镁的质量 $m_{\text{Mg}} = m_2 - m_1$ | 0.36 g |
| 坩埚 + 盖 + 氧化镁质量 $m_3$ | 20.60 g |
| 氧化镁质量 $m_{\text{MgO}} = m_3 - m_1$ | 0.60 g |
| 氧的质量 $m_{\text{O}} = m_{\text{MgO}} - m_{\text{Mg}}$ | 0.24 g |

**实验式推导**：

$$n_{\text{Mg}} = \frac{0.36}{24} = 0.015 \text{ mol}$$
$$n_{\text{O}} = \frac{0.24}{16} = 0.015 \text{ mol}$$
$$\text{摩尔比 Mg : O} = 0.015 : 0.015 = 1 : 1$$
$$\text{实验式} = \text{MgO}$$

**误差分析**：

| 误差来源 | 影响 | 改进方法 |
|---------|------|---------|
| 镁条表面的氧化膜未打磨 | $m_{\text{Mg}}$ 偏大（已存在的氧化膜被计入初始质量，后续增重偏小）→ 算出的 $n(\text{O})$ 偏小 → **Mg : O 比偏高，实验式看起来 Mg 偏多** | 用砂纸打磨镁条至光亮 |
| 部分氧化镁逸散 | 测得增重偏小，按该增重算的 O 偏少，表观 Mg:O 偏高 | 使用同一带盖装置，遵循教师操作要求 |
| 镁与空气中的 N₂ 形成氮化物 | 与等量 Mg 完全成 MgO 的预期相比增重较少，且增重包含氮，不能全归给 O；按全是 MgO 算，表观 Mg:O 偏高 | 把氮化物列为方法限制，不把增重当实测氧含量 |
| 反应不完全 | 未反应的 Mg 增重少，表观 Mg:O 偏高 | 按指导反复加热、冷却、称量至恒重 |

### B. 水合硫酸铜中结晶水含量的测定（Supplement 3.3.7 + 7.3.5 应用）

**结晶水（water of crystallisation）**是水合盐晶体结构中的水分子。$\text{CuSO}_4 \cdot x\text{H}_2\text{O}$ 中的 $x$ 表示每个 CuSO₄ 式单位对应的水分子数。完全失去结晶水后得到无水 CuSO₄。[下例 / Worked calculation](#hydrate-calculation) 用失去的水与无水盐的物质的量之比求 $x$，假定失去的质量均为水。
In the hydrated salt, $x$ is the number of water molecules per CuSO₄ formula unit. The calculation divides the amount of water lost by the amount of anhydrous CuSO₄.

**反应**：$\text{CuSO}_4 \cdot x\text{H}_2\text{O}(s) \xrightarrow{\Delta} \text{CuSO}_4(s) + x\text{H}_2\text{O}(g)$

**装置**：坩埚、泥三角、本生灯、天平、干燥器

**步骤**：

1. 称量空坩埚质量 $m_1$
2. 加入约 3-5 g 蓝色 $\text{CuSO}_4 \cdot x\text{H}_2\text{O}$ 晶体，称量总质量 $m_2$
3. 用小火缓慢加热（蓝色晶体 → 白色粉末），注意防止溅出
4. 完全变白后放入干燥器中冷却至室温（防止无水 $\text{CuSO}_4$ 吸收空气中的水分）
5. 称量总质量 $m_3$
6. 反复加热、冷却、称量，直到连续两次读数在天平精度范围内相同。以最后一次恒重作为 m₃。

**示例｜从原始称量求 x。**

| 称量 | 质量 / g |
|---|---:|
| 空坩埚 | 18.540 |
| 坩埚及水合盐 | 23.530 |
| 第一次加热、冷却后 | 21.780 |
| 第二次加热、冷却后 | 21.730 |
| 第三次加热、冷却后 | 21.730 |

取恒重 21.730 g。无水 CuSO₄ 质量为 3.190 g，失水 1.800 g。按 0620 官方周期表（Cu＝64、S＝32、O＝16），M(CuSO₄)＝160 g/mol，M(H₂O)＝18 g/mol。由 (1.800 ÷ 18) ÷ (3.190 ÷ 160) 得 x≈5.02；在只失水且称量有实验误差的模型下，最接近整数 5，故写 CuSO₄·5H₂O。若题目给不同 Aᵣ，按题给值。

**计算**：

- $m_{\text{晶体}} = m_2 - m_1$
- $m_{\text{无水CuSO}_4} = m_3 - m_1$
- $m_{\text{H}_2\text{O}} = m_{\text{晶体}} - m_{\text{无水CuSO}_4}$
- $x = \frac{n_{\text{H}_2\text{O}}}{n_{\text{CuSO}_4}} = \frac{m_{\text{H}_2\text{O}}/18}{m_{\text{无水CuSO}_4}/160}$（本例表值；题给值优先）

**常见误差**：

- 加热不充分，结晶水未完全失去 → $m_{\text{无水}}$ 偏大 → $x$ 偏小
- 冷却时未放入干燥器，无水 $\text{CuSO}_4$ 吸收空气中的水分 → $m_{\text{无水}}$ 偏大 → $x$ 偏小
- 加热过猛导致 $\text{CuSO}_4$ 分解（生成 $\text{CuO}$ 和 $\text{SO}_3$）→ $m_{\text{无水}}$ 偏小 → $x$ 偏大
- 加热时溅出固体 → 测得的无水盐质量偏小，按差值算出的失水量偏大 → $x$ 偏大。Spattering lowers the measured anhydrous mass and raises the apparent loss of water, so $x$ is too large.

**变式。** 某水合盐加热后只失水。冷却称量得无水盐 0.805 g，质量比初始水合盐少 0.630 g。无水盐 Mᵣ = 161。如何确认恒重，x 为多少？

<details class="note">
<summary>参考答案</summary>
<p>再加热、冷却、称量，直到连续读数一致。盐为 0.805 ÷ 161 = 0.00500 mol，水为 0.630 ÷ 18.0 = 0.0350 mol，x = 7。</p>
</details>

**Supplement 自测 / Practice.** 0.454 g NiSO₄·xH₂O 失去结晶水后剩下 0.310 g 无水 NiSO₄。用题给相对质量 NiSO₄ = 155、H₂O = 18 求 $x$。Find $x$ from the hydrated and anhydrous masses. [Oct/Nov 2023 0620/43 Q4(c)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w23_qp_43.pdf#page=8)

<details class="note">
<summary>参考答案 / Answer</summary>
<p>失水质量 / Water lost = 0.454 − 0.310 = 0.144 g。n(H₂O) = 0.144 ÷ 18 = 0.00800 mol，n(NiSO₄) = 0.310 ÷ 155 = 0.00200 mol，x = 0.00800 ÷ 0.00200 = 4。</p>
</details>

### C. 关于电解水的说明

Topic 4 的电解水实验可用气体检验确认生成氢和氧。在同温同压下，理想气体体积比 2:1 等于物质的量比，再结合两种气体的摩尔质量可得元素质量比 1:8。实测时分别讨论气样检验、体积测量及误差。

---

**综合自测｜结晶水（Core 只读步骤）。** 为什么完全变白后要把坩埚放进干燥器冷却，而不是放在空气中冷却？

<details class="note">
<summary>参考答案</summary>
<p>无水硫酸铜会重新吸收空气中的水分，使测得的无水盐质量偏大。放在干燥器中冷却可以避免这一点。Anhydrous copper(II) sulfate would take up water from the air again, making the measured anhydrous mass too large; a desiccator prevents this.</p>
</details>

---
