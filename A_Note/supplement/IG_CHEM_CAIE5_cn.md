# Topic 5: Chemical Energetics — 化学能量学（深度扩展版 · 完整版）

> **小节号与考纲条款对照：** 本笔记的小节号为内部编号，按内容顺序编排，不一定等于考纲条款号；每节标题下的斜体标注也给出对应条款。Core 与 Supplement 的划分以 0620（2026–2028）考纲为准（Core 5.1.1–5.1.3；Supplement 5.1.4–5.1.8）。
>
> | 本节 | 考纲条款 |
> |---|---|
> | 5.1 开头（热能传递与温度判断） | 5.1.1–5.1.2（Core） |
> | 5.1.1 | 无独立条款（理解：化学键中的势能） |
> | 5.2.1 | 5.1.4（Supp） |
> | 5.3.1–5.3.3 | 5.1.3（Core）+ 5.1.6（Supp，画图与标注） |
> | 5.4.1 | 5.1.5（Supp） |
> | 5.4.2–5.4.3 | 5.1.5 / 5.1.7 的原理解释、催化剂拓展（非独立条款） |
> | 5.5.1–5.5.5 | 5.1.7–5.1.8（Supp） |
> | 5.6 | 选读应用（无条款） |
> | 5.7 | 章末总结 |

---

## 学习顺序

1. **Core · 由温度和途径图判断吸放热（5.1.1–3）。** 周围环境升温表示它得到了热能。放热反应图中，生成物能级低于反应物。
2. **Supplement · 焓变、活化能与画图标注（5.1.4–6）。** 放热反应的 ΔH 为负、吸热反应的 ΔH 为正；活化能是碰撞粒子发生反应所需的最低能量；画反应途径图时两支箭头都从反应物能级出发，ΔH 画到生成物能级，正反应活化能画到峰顶。
3. **Supplement · 断键吸热、成键放热与键能计算（5.1.7–8）。** 先配平，再用系数乘每个分子里的键数；断键吸收的能量减成键释放的能量，同一等式也能反求未知键能。

> **说明**：本笔记的小节号（如 5.1.1、5.4.1）是内部编号，不是考纲条款号；每节对应的考纲条款见标题下的斜体考纲标注。学习顺序中的（5.1.1–3）、（5.1.4–6）、（5.1.7–8）指考纲 5.1 的条款。

## 5.1 能量的本质与化学反应中的能量转化 (The Nature of Energy in Chemical Reactions)

**考纲陈述（Core 5.1.1–5.1.2）。** **放热反应**向周围环境传递热能，使环境温度**升高**；**吸热反应**从周围环境吸收热能，使环境温度**降低**。作答时写清热能传递方向和温度变化。
**Syllabus statements (Core 5.1.1–5.1.2).** An **exothermic reaction** transfers thermal energy to the surroundings, leading to an **increase** in the temperature of the surroundings. An **endothermic reaction** takes in thermal energy from the surroundings, leading to a **decrease** in the temperature of the surroundings.

**先从温度判断。** 反应杯中的混合液由 21°C 升至 28°C，说明反应向周围传递热能，是放热反应。若由 21°C 降至 16°C，说明反应从周围吸收热能，是吸热反应。

**Core 自测 / Practice.** 把镁条加入稀盐酸，烧杯外壁发热，溶液温度由 20°C 升至 35°C。(a) 判断该反应放热还是吸热；(b) 用热能传递方向解释温度变化；(c) 若另一反应使溶液温度由 20°C 降至 12°C，判断反应类型并说明环境温度变化。

<details class="note">
<summary>参考答案 / Answer</summary>
<p>(a) 放热反应。(b) 反应向周围环境传递热能，使环境温度（溶液温度）升高。(c) 吸热反应；反应从周围环境吸收热能，使环境温度降低。</p>
<p>(a) Exothermic. (b) The reaction transfers thermal energy to the surroundings, so the temperature of the surroundings (the solution) increases. (c) Endothermic; the reaction takes in thermal energy from the surroundings, so the temperature of the surroundings decreases.</p>
</details>

### 5.1.1 化学能：隐藏于化学键中的势能 (Chemical Energy: Potential Energy Hidden in Chemical Bonds)
*考纲 无独立条款：理解性内容*

化学反应中，原子的组合发生变化。可以比较反应物与生成物的能量，并用断键吸能和成键放能来解释差值。
In a chemical reaction, atoms are rearranged. Compare the energies of the reactants and products, then use the energy absorbed in breaking bonds and the energy released in forming bonds to explain the difference.
当我们说"化学键储存能量"时，需要建立正确的物理图景：
To build the correct physical picture, we must understand:
> **断键需要输入能量**（因为克服了原子间的静电吸引力）；
> **成键释放能量**（因为原子间引力做功，势能降低）。
> **Breaking bonds requires energy input** (overcoming electrostatic attraction between atoms);
> **Forming bonds releases energy** (electrostatic attraction does work, lowering potential energy).
这个看似反直觉的事实是理解一切化学能量变化的基石。
This seemingly counterintuitive fact is the foundation for understanding all chemical energy changes.

## 5.2 焓与焓变（Enthalpy and Enthalpy Change）

### 5.2.1 焓变的数学表达与符号约定 (Mathematical Expression and Sign Convention for Enthalpy Change)
*考纲 5.1.4（Supplement）*

**考纲定义（5.1.4）**：反应过程中热能的传递称为该反应的**焓变（enthalpy change，$\Delta H$）**；放热反应的 $\Delta H$ 为负，吸热反应的 $\Delta H$ 为正。
**Syllabus definition (5.1.4)**: the transfer of thermal energy during a reaction is called the **enthalpy change, $\Delta H$, of the reaction**. $\Delta H$ is negative for exothermic reactions and positive for endothermic reactions.
对于一个一般化学反应：
For a general chemical reaction:
$$\text{Reactants} \rightarrow \text{Products}$$
**拓展／推导（选读）**：若用 $H$ 表示焓（enthalpy，即恒压条件下的热含量），则反应的焓变可写成
**Extension / derivation (optional)**: if $H$ represents enthalpy (the heat content at constant pressure), the enthalpy change of the reaction can be written as
$$\Delta H = H_{\text{products}} - H_{\text{reactants}}$$
符号的物理含义：
The physical meaning of the sign:
$$\Delta H < 0 \quad (\text{焓减小}) \implies \text{系统向环境释放热量} \implies \text{放热反应 (exothermic)}$$
$$\Delta H > 0 \quad (\text{焓增大}) \implies \text{系统从环境吸收热量} \implies \text{吸热反应 (endothermic)}$$
这里需要特别强调符号约定的**物理直觉**：
The sign convention requires emphasis on **physical intuition**:

| | 放热反应 | 吸热反应 |
|--|---------|---------|
| $\Delta H$ 符号 | 负值 ($-$) | 正值 ($+$) |
| 能量流向 | 系统 → 环境 | 环境 → 系统 |
| 环境温度变化 | 升高 | 降低 |
| 反应物与生成物的焓关系 | $H_{\text{products}} < H_{\text{reactants}}$ | $H_{\text{products}} > H_{\text{reactants}}$ |

| | Exothermic | Endothermic |
|--|-----------|-------------|
| $\Delta H$ sign | Negative ($-$) | Positive ($+$) |
| Energy flow | System → Surroundings | Surroundings → System |
| Surroundings temperature change | Increases | Decreases |
| Enthalpy relationship | $H_{\text{products}} < H_{\text{reactants}}$ | $H_{\text{products}} > H_{\text{reactants}}$ |

**Supplement 自测 / Practice.** 某反应使环境温度升高。写出：(a) 该反应的 $\Delta H$ 符号；(b) 热能传递方向；(c) 用一句话说明符号与能量流向为何一致。

<details class="note">
<summary>参考答案 / Answer</summary>
<p>(a) 负值（$\Delta H < 0$）。(b) 系统（反应）→ 环境。(c) 放热反应向环境传递热能，系统的焓减小，所以 $\Delta H$ 为负。</p>
<p>(a) Negative ($\Delta H < 0$). (b) System (reaction) → surroundings. (c) An exothermic reaction transfers thermal energy to the surroundings, so the enthalpy of the system decreases and $\Delta H$ is negative.</p>
</details>

## 5.3 反应途径图（Reaction Pathway Diagrams）

### 5.3.1 反应坐标的物理意义 (Physical Meaning of the Reaction Coordinate)
*考纲 5.1.3（Core）*

**反应途径图**（也称**能量剖面图**）是理解反应能量学的核心可视化工具。其横轴为**反应坐标（reaction coordinate）**，表示反应从反应物到生成物的进程；纵轴为**焓（或势能）**。
**Reaction pathway diagrams** (also called **energy profile diagrams**) are the core visualisation tools for understanding reaction energetics. The horizontal axis represents the **reaction coordinate**, showing the progress of the reaction from reactants to products; the vertical axis represents **enthalpy (or potential energy)**.

### 5.3.2 放热反应的能量图 (Energy Diagram for Exothermic Reactions)
*考纲 5.1.3（Core）+ 5.1.6（Supplement）*

在放热反应的能量图中：
In the energy diagram for an exothermic reaction:
![放热反应途径：生成物低于反应物](../assets/images/topic5-exothermic-profile.png)

图中 R、P 仅作示意（R 表示反应物，P 表示生成物）：Eₐ 用（近）垂直的单向箭头从反应物能级向上量到峰顶；ΔH 用单向（只有一个箭头）的（近）垂直箭头从反应物能级向下画到生成物能级，不得斜画。**考试画图时，必须在反应物能级和生成物能级上写出题目给定的化学式（按配平方程，如 3H₂(g) + CO₂(g) 与 CH₃OH(g) + H₂O(g)），不能只写 “reactants / products” 字样**——本库 MS 明确拒收仅写 “reactants” 和 “products” 的标签。
R and P are schematic shorthand here (R = reactants, P = products). Draw Eₐ as a (near) vertical single upward arrow from the reactant level to the peak; draw ΔH as a single (near) vertical arrow (only one arrowhead) from the reactant level down to the product level — never diagonally. **In an exam you must write the given chemical formulae (from the balanced equation, e.g. 3H₂(g) + CO₂(g) and CH₃OH(g) + H₂O(g)) on the reactant and product lines — not the words "reactants" and "products"**; mark schemes reject those words as labels when formulae are asked for.
关键特征标记：
- **反应物（Reactants）**：反应起始的能量水平
- **生成物（Products）**：反应结束的能量水平（低于反应物）
- **活化能（Activation Energy, $E_a$）**：从反应物到能垒最高点所需的能量
- **焓变（$\Delta H$）**：生成物与反应物之间的能量差（负值）
- **能垒最高点（过渡态）**：反应路径中的能量最高点
Key features:
- **Reactants**: The energy level at the start of the reaction
- **Products**: The energy level at the end of the reaction (lower than reactants)
- **Activation Energy ($E_a$)** : The energy difference from the reactants to the top of the barrier
- **Enthalpy Change ($\Delta H$)** : The energy difference between products and reactants (negative)
- **Top of the barrier**: the highest point of the curve, where old bonds are partially broken and new bonds are partially formed

### 5.3.3 吸热反应的能量图 (Energy Diagram for Endothermic Reactions)
*考纲 5.1.3（Core）+ 5.1.6（Supplement）*

在吸热反应的能量图中：
In the energy diagram for an endothermic reaction:
![吸热反应途径：生成物高于反应物](../assets/images/topic5-endothermic-profile.png)

R、P 仅作示意（R 表示反应物，P 表示生成物）：Eₐ 用（近）垂直的单向箭头从反应物能级向上量到峰顶；ΔH 用单向（只有一个箭头）的（近）垂直箭头从反应物能级向上画到生成物能级。**考试画图时必须写出题目给定的化学式（按配平方程），不能只写 “reactants / products” 字样**。
R and P are schematic shorthand (R = reactants, P = products). Draw Eₐ as a (near) vertical single upward arrow from the reactant level to the peak; draw ΔH as a single (near) vertical arrow (only one arrowhead) from the reactant level up to the product level. **In an exam, write the given chemical formulae (from the balanced equation) on the reactant and product lines — the words "reactants / products" are not accepted.**
关键区别：
- 生成物能量水平**高于**反应物
- $\Delta H$ 为**正值**
- 能垒最高点仍是能量最高处
Key differences:
- The energy level of products is **higher** than that of reactants
- $\Delta H$ is **positive**
- The top of the barrier is still the highest energy point

> **考试提示（Paper 4 画图）**：必须在图中写出题目给定的**化学式**（按配平方程写在 reactant line 和 product line 上，不能只写 "reactants / products"）；需标注 $\Delta H$ 与 $E_a$，不必写“过渡态”这个名称。箭头画法有硬性要求：**$E_a$ 用向上箭头从反应物能级画到峰顶；$\Delta H$ 只能有一个箭头，从反应物能级画到生成物能级（放热向下、吸热向上）**；按 MS 要求，**两条线都必须是（近）垂直的直线，不得从反应物斜向生成物**，箭头起点与终点须分别落在对应能级上。
> **Exam note (Paper 4 diagram)**: write the **chemical formulae** given in the question on the reactant line and product line (from the balanced equation — not just "reactants / products"); label $\Delta H$ and $E_a$; the name "transition state" is not required. Arrow rules are strict: **$E_a$ is an upward arrow from the reactant energy level to the top of the hump; $\Delta H$ must have only one arrowhead and runs from the reactant energy level to the product energy level (downwards for exothermic, upwards for endothermic)**; mark schemes require **both lines to be (near) vertical — a diagonal arrow from reactants to products is rejected**, and the arrow must start and finish on the correct energy levels.

**补图自测。** 正反应 A → B 的 ΔH = −35 kJ/mol，Eₐ = 90 kJ/mol。在图上补 A、B、Eₐ 和 ΔH。

![未标注的反应能量图](../assets/images/topic5-blank-profile.png)

<details class="note">
<summary>参考答案</summary>
<p>A 在较高的左平台，B 在右平台。以 A 为 0，峰在 +90，B 在 −35。Eₐ 向上从 A 指到峰，ΔH 向下从 A 指到 B。</p>
</details>

**补图自测（吸热 / 逆反应）。** ① 对上述正反应 A → B（ΔH = −35 kJ/mol，Eₐ(正) = 90 kJ/mol），在同一图上画出逆反应 B → A 的 Eₐ 与 ΔH。② 吸热反应 C → D 的 ΔH = +40 kJ/mol、Eₐ(正) = 120 kJ/mol，画出并标注反应途径图（反应物、生成物、Eₐ、ΔH）。

<details class="note">
<summary>参考答案</summary>
<p>① 逆反应从 B 能级出发：ΔH(逆) = +35 kJ/mol（从 B 向上画到 A），Eₐ(逆) = 90 − (−35) = +125 kJ/mol（从 B 向上画到同一峰顶）。② 以 C 为 0，峰在 +120，D 在 +40（高于 C，吸热）；Eₐ 从 C 向上画到峰（+120），ΔH 从 C 向上画到 D（+40）。所有箭头（近）竖直、单向（ΔH 只一个箭头）。</p>
</details>

**陷阱自测（总放能 vs ΔH）。** 反应 N₂ + 3H₂ → 2NH₃ 的途径图给出：活化能 = +250 kJ/mol，从峰顶到生成物能级的“总释放能量” = −342 kJ/mol。求该反应的 ΔH。

<details class="note">
<summary>参考答案</summary>
<p>以反应物能级为 0，峰顶为 +250 kJ/mol；生成物能级 = 250 − 342 = −92 kJ/mol，故 ΔH = −92 kJ/mol（放热）。“总释放能量”342 kJ 是从峰顶量到生成物的能量，不是 ΔH；ΔH 必须从反应物能级量到生成物能级。</p>
</details>

## 5.4 活化能（Activation Energy）—— 反应发生的能量门槛 (Activation Energy — The Energy Threshold for Reactions)

### 5.4.1 活化能的本质定义 (The Essential Definition of Activation Energy)
*考纲 5.1.5（Supplement）*

**活化能（Activation Energy, $E_a$）** 是**碰撞粒子发生反应所需的最低能量**（the minimum energy that colliding particles must have to react）。
**Activation Energy ($E_a$)** is the **minimum energy that colliding particles must have to react**.
$$E_a = E_{\text{top of the barrier}} - E_{\text{reactants}}$$
**进一步解释（拓展理解）**：从动能的角度看，也可以说它是反应物分子为发生有效碰撞所必须具备的最低动能，即反应途径图中从反应物能级到峰顶的能量差。作答定义时应使用上面的考纲原句。
**Further explanation (extension)**: in terms of kinetic energy, it is the minimum kinetic energy that reactant molecules must possess for an effective collision — the energy difference from the reactant level to the top of the barrier in a pathway diagram. Use the syllabus wording above when asked to define the term.

**同一反应路径的逆向计算。** 逆反应从原生成物水平出发，峰顶仍在同一高度。因此 ΔH(逆) = −ΔH(正)，Eₐ(逆) = Eₐ(正) − ΔH(正)。上例的逆反应 ΔH 为 +35 kJ/mol，Eₐ 为 90 − (−35) = +125 kJ/mol。若题目要求带符号，两个值都写出正号。真题参照 0620/42 Feb–Mar 2026 Q4(c)(ii)。

**Supplement 自测 / Practice.** 用考纲原句写出活化能 $E_a$ 的定义，并说明在反应途径图上它是哪两个能级之间的能量差。

<details class="note">
<summary>参考答案 / Answer</summary>
<p>活化能是碰撞粒子发生反应所需的最低能量；在反应途径图上，它是从反应物能级到能垒最高点（峰顶）的能量差。</p>
<p>Activation energy is the minimum energy that colliding particles must have to react. On a pathway diagram it is the energy difference from the reactant level to the top of the energy barrier (peak).</p>
</details>

### 5.4.2 为什么需要活化能？ (Why is Activation Energy Necessary?)
*考纲 5.1.5 / 5.1.7（Supplement）*

这是化学中一个深刻的问题：如果放热反应在能量上是有利的（生成物能量更低），为什么反应不会自动发生？答案在于**动力学障碍（kinetic barrier）**。
This is one of the profound questions in chemistry: if an exothermic reaction is energetically favourable (products have lower energy), why doesn't the reaction happen spontaneously? The answer lies in the **kinetic barrier**.
考虑一个放热反应：
Consider an exothermic reaction:
$$\text{A} + \text{B} \rightarrow \text{C} + \text{D} \quad (\Delta H < 0)$$
断键吸能，成键放能。放热反应中，成键释放的能量大于断键吸收的能量。比较两项总量可求 ΔH，无法据此推断各键变化的先后。

Breaking bonds absorbs energy. Forming bonds releases energy. For an exothermic reaction, more energy is released than absorbed. These energy totals give ΔH without specifying the order of bond changes.

这就像把球推过一座小山：即使山另一侧的山谷更低（能量更低），球也必须先被推到山顶才能滚下来。**活化能就是这座“山”的高度。**
This is analogous to pushing a ball over a hill: even if the valley on the other side is lower (lower energy), the ball must first be pushed to the top of the hill before it can roll down. **Activation energy is the height of this "hill."**

### 5.4.3 催化剂与活化能的关系 (The Relationship Between Catalysts and Activation Energy)
*考纲 无独立条款：拓展／选读（关联 6.2 催化剂）*

**催化剂（Catalyst）** 的核心作用并非"提供能量"，而是**提供了一条不同的、具有更低活化能的反应路径**。

$$\text{Without catalyst:} \quad \text{Reactants} \xrightarrow{\text{high } E_a} \text{Products}$$

$$\text{With catalyst:} \quad \text{Reactants} \xrightarrow{\text{low } E_a'} \text{Products}$$

**拓展／选读（Extension / optional）**　催化剂提供活化能较低的途径，具体机制举例如下（属 Topic 6.2 内容，非 Topic 5 考纲要求）。
- 提供反应物分子吸附的表面，使分子在催化剂表面**定向排列**，增加有效碰撞概率
- 与反应物形成**中间体（intermediate）**，这些中间体后续分解所需的能量更低

**拓展／选读（Extension / optional）：催化剂的重要特性**（以下性质超出 Topic 5 考纲，属 Topic 6 内容）：
- 反应前后**化学性质和质量保持不变**
- 不改变反应的 $\Delta H$；**缩短达到平衡所需的时间，但不改变平衡位置和平衡常数**
- 对正反应和逆反应的催化作用**相同**（同时降低正逆反应的 $E_a$，加快正逆反应速率）
- 具有**选择性**——不同反应需要不同的催化剂

---

## 5.5 键能与焓变的微观解释（Bond Energies and Enthalpy Change） (Bond Energies and the Microscopic Explanation of Enthalpy Change)

### 5.5.1 键能的概念 (The Concept of Bond Energy)
*考纲 5.1.7 / 5.1.8（Supplement）*

**键能（Bond Energy）**，也称**键焓（Bond Enthalpy）**，定义为**在气态下，断裂 1 mol 某种化学键所需的能量**。单位为 kJ/mol。
**Bond Energy**, also called **Bond Enthalpy**, is defined as the **energy required to break 1 mole of a specific type of chemical bond in the gaseous state**. The unit is kJ/mol.
例如：
- $\text{H}—\text{H}$ 键能 = 436 kJ/mol
- $\text{Cl}—\text{Cl}$ 键能 = 243 kJ/mol
- $\text{H}—\text{Cl}$ 键能 = 431 kJ/mol
For example:
- H—H bond energy = 436 kJ/mol
- Cl—Cl bond energy = 243 kJ/mol
- H—Cl bond energy = 431 kJ/mol
这意味着：要使 1 mol 氢气分子中的 H—H 键完全断裂，需要**输入** 436 kJ 的能量。
This means: to completely break all H—H bonds in 1 mole of hydrogen gas, **436 kJ of energy must be input**.

### 5.5.2 平均键能（Mean Bond Enthalpy）
*考纲 无独立条款：理解性内容*

值得注意的是，同一种化学键在不同分子中的强度略有不同。例如：
It is worth noting that the same type of chemical bond has slightly different strengths in different molecules. For example:

| 分子 | C—H 键能 (kJ/mol) |
|------|-----------------|
| $\text{CH}_4$ | 416 |
| $\text{C}_2\text{H}_6$ | 412 |
| $\text{C}_6\text{H}_6$ | 410 |

| Molecule | C—H Bond Energy (kJ/mol) |
|----------|------------------------|
| $\text{CH}_4$ | 416 |
| $\text{C}_2\text{H}_6$ | 412 |
| $\text{C}_6\text{H}_6$ | 410 |
因此化学中常使用**平均键能（Mean Bond Enthalpy）**，它是同类型键在不同分子中键能的**平均值**。平均键能提供了近似计算的便利，但也意味着计算结果与精确实验值可能存在微小偏差。
Therefore, chemistry commonly uses **Mean Bond Enthalpy**, which is the **average** of bond energies of the same bond type across different molecules. Mean bond enthalpies provide convenience for approximate calculations, but this also means there may be minor discrepancies between calculated results and precise experimental values.

> **考试提示**：考试题面会**直接给出**平均键能，不会要求你自己求平均。

### 5.5.3 断键与成键的能量平衡 (The Energy Balance of Bond Breaking and Bond Formation)
*考纲 5.1.7（Supplement）*

这是化学能量的**最核心原理**，需要深刻理解：
This is the **most central principle** of chemical energy, and it requires deep understanding:
**断键（Bond Breaking）—— 吸热过程（Endothermic）**
**Bond Breaking — Endothermic Process**
$$ \text{H}—\text{H}(g) \rightarrow 2\text{H} \cdot (g) \quad \Delta H = +436 \text{ kJ/mol} $$
断键时，必须克服两个原子之间的静电吸引力，将电子对"拉开"。这一过程**需要输入能量**，因此焓变为**正值**。
When breaking a bond, the electrostatic attraction between two atoms must be overcome and the electron pair "pulled apart." This process **requires energy input**, so the enthalpy change is **positive**.
**成键（Bond Making）—— 放热过程（Exothermic）**
**Bond Formation — Exothermic Process**
$$ 2\text{H} \cdot (g) \rightarrow \text{H}—\text{H}(g) \quad \Delta H = -436 \text{ kJ/mol} $$
当两个原子靠近形成共价键时，原子核与共享电子对之间的静电吸引力做功，系统的势能**降低**，**释放能量**，因此焓变为**负值**。
When two atoms approach to form a covalent bond, the electrostatic attraction between the nuclei and the shared electron pair does work, lowering the system's potential energy and **releasing energy**. Therefore, the enthalpy change is **negative**.

### 5.5.4 化学反应的净焓变公式 (The Net Enthalpy Change Formula for Chemical Reactions)
*考纲 5.1.7 / 5.1.8（Supplement）*

对于一个化学反应，反应物中的化学键**断裂**，生成物中的化学键**形成**。反应的净焓变取决于这两个相反过程的总能量差：
For a chemical reaction, bonds in the reactants are **broken**, and bonds in the products are **formed**. The net enthalpy change of the reaction depends on the energy difference between these two opposing processes:
$$\Delta H = \sum E(\text{bonds broken}) - \sum E(\text{bonds formed})$$
其中：
- $\sum E(\text{bonds broken})$ = 断裂所有反应物化学键所需的总能量（正值，吸热）
- $\sum E(\text{bonds formed})$ = 生成物成键时释放的总能量。以正数代入，并从断键吸收量中减去
Where:
- $\sum E(\text{bonds broken})$ = total energy required to break all bonds in the reactants (positive, endothermic)
- The total energy released on bond formation is entered as a positive magnitude and subtracted in the equation for ΔH.
另一种常见的写法是：
Another common way of writing it:
$$\Delta H = \sum (\text{reactant bond energies}) - \sum (\text{product bond energies})$$
**逻辑推导**：
**Logical Derivation**:
我们可以将此过程视为一个两步骤的热力学循环：
We can view this process as a two-step thermodynamic cycle:
$$\text{Reactants} \xrightarrow{\text{Step 1: 断裂所有键}} \text{Individual Atoms} \xrightarrow{\text{Step 2: 形成新键}} \text{Products}$$
- Step 1 的焓变 $\Delta H_1 = +\sum E(\text{bonds broken})$（吸热）
- Step 2 的焓变 $\Delta H_2 = -\sum E(\text{bonds formed})$（放热）
- Step 1 enthalpy change $\Delta H_1 = +\sum E(\text{bonds broken})$ (endothermic)
- Step 2 enthalpy change $\Delta H_2 = -\sum E(\text{bonds formed})$ (exothermic)
两步相加即得总焓变（与路径无关）：
Adding the two steps gives the same overall change (the route taken does not matter),
$$\Delta H = \Delta H_1 + \Delta H_2 = \sum E(\text{bonds broken}) - \sum E(\text{bonds formed})$$

> **考试提示（Paper 4 键能计算）**：最终 $\Delta H$ 必须**同时带正负号与单位 kJ/mol**（负号表示放热，正号表示吸热）；题目写明 "include a sign" 时尤其不能漏。中间步骤（断键总能量、成键总能量）可只写正值、单位 kJ——MS 对中间步骤的正负号通常不计（ignore signs on M1/M2）——但最终答案缺符号或单位会丢分。

**反求一个键能（Supplement，真题参照）。**（0620/42 Oct–Nov 2023 Q5(c)）CCl₄(g) + 2H₂O(g) → CO₂(g) + 4HCl(g)，ΔH = −130 kJ/mol。已知键能：C–Cl 340、H–O 460、C=O 805 kJ/mol，求 H–Cl 键能。
断键总能量 = 4 × 340（CCl₄ 中 4 个 C–Cl）+ 4 × 460（2H₂O 中 4 个 H–O）= 1360 + 1840 = 3200 kJ/mol；成键总能量 = 2 × 805（CO₂ 中 2 个 C=O）+ 4x（4 个 H–Cl）= 1610 + 4x。由 ΔH = 断键 − 成键：−130 = 3200 − (1610 + 4x)，解得 4x = 1720，x = 430 kJ/mol。注意按配平系数数键：2 mol H₂O 含 4 mol H–O 键。

### 5.5.5 通过具体示例理解公式的物理直觉 (Understanding the Formula Through Physical Intuition)
*考纲 5.1.8（Supplement）*

**例题**：考虑氢气与氯气反应生成氯化氢：
**Worked example**: consider the reaction between hydrogen and chlorine to form hydrogen chloride:
$$\text{H}—\text{H}(g) + \text{Cl}—\text{Cl}(g) \rightarrow 2\text{H}—\text{Cl}(g)$$
**反应中断裂的键**：
- 1 mol H—H 键：$+436$ kJ
- 1 mol Cl—Cl 键：$+243$ kJ
- 断裂总能量：$436 + 243 = 679$ kJ
**Bonds broken in the reaction**:
- 1 mol H—H bond: $+436$ kJ
- 1 mol Cl—Cl bond: $+243$ kJ
- Total energy for bonds broken: $436 + 243 = 679$ kJ
**反应中形成的键**：
- 2 mol H—Cl 键：$2 \times 431 = 862$ kJ（释放的能量）
- 注意：成键释放能量，因此在公式中此项为负贡献
**Bonds formed in the reaction**:
- 2 mol H—Cl bonds: $2 \times 431 = 862$ kJ (energy released)
- Note: bond formation releases energy, so this term contributes negatively in the formula
$$\Delta H = 679 - 862 = -183 \text{ kJ/mol}$$
$\Delta H < 0$，因此该反应为**放热反应**。
$\Delta H < 0$, so this reaction is **exothermic**.
**物理直觉**：
- 输入 679 kJ 来破坏反应物中的旧键
- 形成新键时释放 862 kJ
- 净释放 $862 - 679 = 183$ kJ 的能量到环境中
**Physical intuition**:
- Input 679 kJ to break the old bonds in the reactants
- Forming new bonds releases 862 kJ
- Net release of $862 - 679 = 183$ kJ of energy to the surroundings

**多原子分子与配平系数算例（真题参照）。**（0620/43 Oct–Nov 2025 Q4(b)）C₂H₄(g) + Cl₂(g) → CH₂ClCH₂Cl(g)，已知键能：C=C 610、C–H 410、C–C 350、C–Cl 340、Cl–Cl 240 kJ/mol。
- 断键：1 个 C=C（610）+ 4 个 C–H（4 × 410 = 1640）+ 1 个 Cl–Cl（240）= 2490 kJ
- 成键：1 个 C–C（350）+ 2 个 C–Cl（2 × 340 = 680）+ 4 个 C–H（4 × 410 = 1640）= 2670 kJ
- $\Delta H = 2490 - 2670 = -180$ kJ/mol（放热）
必须先按结构式数清每种键的数目，再乘以（或计入）配平系数，不能只看分子式表面。

**Multi-atomic molecules and balancing coefficients (past-paper reference).** (0620/43 Oct–Nov 2025 Q4(b)) For C₂H₄(g) + Cl₂(g) → CH₂ClCH₂Cl(g), the given bond energies are C=C 610, C–H 410, C–C 350, C–Cl 340 and Cl–Cl 240 kJ/mol.
- Bonds broken: 1 C=C (610) + 4 C–H (4 × 410 = 1640) + 1 Cl–Cl (240) = 2490 kJ
- Bonds formed: 1 C–C (350) + 2 C–Cl (2 × 340 = 680) + 4 C–H (4 × 410 = 1640) = 2670 kJ
- $\Delta H = 2490 - 2670 = -180$ kJ/mol (exothermic)
Count every bond shown in the displayed structure before multiplying by (or applying) the balancing coefficients — do not just look at the molecular formula.

**反求一种键能。** H₂(g) + Br₂(g) → 2HBr(g)，取 ΔH = −103 kJ/mol、E(H–H) = 436 kJ/mol、E(Br–Br) = 193 kJ/mol。按配平方程，断一份 H–H 和一份 Br–Br，吸收 629 kJ；成键释放量为 629 − (−103) = 732 kJ。生成两份 H–Br 键，因此该键能是 732 ÷ 2 = **366 kJ/mol**。这里的 732 kJ 是按方程所写比例完全反应时的能量释放量。

**Supplement 自测 / Practice.** (a) 用断键吸热、成键放热解释为什么 $\text{H}_2 + \text{Cl}_2 \rightarrow 2\text{HCl}$ 是放热反应（$E(\text{H–H}) = 436$、$E(\text{Cl–Cl}) = 243$、$E(\text{H–Cl}) = 431$ kJ/mol）。(b) 已知 $E(\text{N}\equiv\text{N}) = 946$、$E(\text{H–H}) = 436$、$E(\text{N–H}) = 391$ kJ/mol，用键能计算 $\text{N}_2 + 3\text{H}_2 \rightarrow 2\text{NH}_3$ 的 $\Delta H$。

<details class="note">
<summary>参考答案 / Answer</summary>
<p>(a) 断键吸收 $436 + 243 = 679$ kJ；成键释放 $2 \times 431 = 862$ kJ。成键释放的能量大于断键吸收的能量，净释放 $183$ kJ，故为放热反应，$\Delta H = -183$ kJ/mol。</p>
<p>(b) 断键吸收 $946 + 3 \times 436 = 2254$ kJ；成键释放 $2 \times 3 \times 391 = 2346$ kJ；$\Delta H = 2254 - 2346 = -92$ kJ/mol（放热）。</p>
<p>(a) Bond breaking absorbs 436 + 243 = 679 kJ; bond forming releases 2 × 431 = 862 kJ. More energy is released than absorbed, so the reaction is exothermic with ΔH = −183 kJ/mol. (b) Bonds broken: 946 + 3 × 436 = 2254 kJ; bonds formed: 2 × 3 × 391 = 2346 kJ; ΔH = 2254 − 2346 = −92 kJ/mol (exothermic).</p>
</details>

## 5.6 选读 · 能量变化的应用 (The Macroscopic Impact and Applications of Energy Change)

### 5.6.1 放热反应的实际意义 (Practical Significance of Exothermic Reactions)
*考纲 无独立条款：拓展／选读（5.1.1 的应用）*

放热反应在工业和生活中有极其广泛的应用：
Exothermic reactions have extremely wide-ranging applications in industry and daily life:
- **燃烧反应**：提供热能、电能、机械能
  - 煤、石油、天然气的燃烧提供全球大部分能源
  - 火箭发射中氢氧燃烧产生巨大的推进力
- **Combustion reactions**: Providing thermal energy, electrical energy, and mechanical energy
  - Combustion of coal, oil, and natural gas supplies most of the world's energy
  - Hydrogen-oxygen combustion in rockets produces enormous thrust
- **中和反应**：工业废水处理中的中和放热
- **Neutralisation reactions**: Heat released during neutralisation in industrial wastewater treatment
- **氧化还原反应**：电池中化学能转化为电能
- **Redox reactions**: Conversion of chemical energy into electrical energy in batteries

### 5.6.2 吸热反应的实际意义 (Practical Significance of Endothermic Reactions)
*考纲 无独立条款：拓展／选读（5.1.2 的应用）*

吸热反应虽然自身需要持续输入能量，但同样至关重要：
Although endothermic reactions themselves require continuous energy input, they are equally crucial:
- **光合作用**：自然界最重要的吸热反应
  $$\text{6CO}_2 + \text{6H}_2\text{O} \xrightarrow{\text{光能}} \text{C}_6\text{H}_{12}\text{O}_6 + \text{6O}_2 \quad \Delta H > 0$$
- **Photosynthesis**: The most important endothermic reaction in nature
  $$\text{6CO}_2 + \text{6H}_2\text{O} \xrightarrow{\text{light energy}} \text{C}_6\text{H}_{12}\text{O}_6 + \text{6O}_2 \quad \Delta H > 0$$
- **热分解反应**：如碳酸钙分解
  $$\text{CaCO}_3 \xrightarrow{\Delta} \text{CaO} + \text{CO}_2 \quad \Delta H > 0$$
- **Thermal decomposition reactions**: E.g., decomposition of calcium carbonate
  $$\text{CaCO}_3 \xrightarrow{\Delta} \text{CaO} + \text{CO}_2 \quad \Delta H > 0$$
- **工业制冷**：某些吸热反应可用于化学制冷剂
- **Industrial refrigeration**: Certain endothermic reactions can be used in chemical refrigerants

## Paper 2 / Paper 4 题型对照 (Question Types)

> 依据 0620（2026–2028）学习目标归纳，是题型地图，不是真题；真题编号为本库（25 套 QP/MS）中可核实的示例。

| Paper 2（选择题） | Paper 4（结构题） |
| --- | --- |
| 由温度变化或热传递方向判断吸热/放热（0620/21 May–Jun 2026 Q1；0620/22 May–Jun 2025 Q13） | 由 ΔH 的符号判断放热（0620/42 Feb–Mar 2026 4(a)；0620/42 May–Jun 2026 5(c)(i)）；本库 P4 未见直接考“向环境传递热能”表述的题 |
| 读反应历程图（0620/21 May–Jun 2024 Q16；0620/22 Oct–Nov 2024 Q14） | 画出并标注反应历程图：写反应物/生成物化学式并标 ΔH、$E_a$（0620/42 Oct–Nov 2023 5(b)(iii)；0620/42 May–Jun 2026 5(c)(ii)） |
| 什么是活化能（0620/22 Feb–Mar 2026 Q12）；本库 P2 未见问 ΔH 符号的题 | 定义活化能（0620/42 Oct–Nov 2023 5(b)(iv)）；说出 ΔH 符号——本库 MS 仅见放热 “ΔH is negative” 的支撑 |
| 由键能计算（0620/21 May–Jun 2024 Q15；0620/22 May–Jun 2026 Q14） | 由键能计算 ΔH，含多原子/配平系数（0620/42 Oct–Nov 2023 Q5(c)；0620/43 Oct–Nov 2025 4(b)） |
| —（本库 P2 仅见判断哪个方程式吸热：0620/21 May–Jun 2026 Q15） | —（本库 P4 MS 未见“用断键吸热、成键放热解释 ΔH”的独立解释题） |

---


## 5.7 总结：化学能量学的核心思想框架 (Summary: The Core Conceptual Framework of Chemical Energetics)
理解化学能量学需要把握以下三个层次：
Understanding chemical energetics requires grasping the following three levels:

### 第一层：现象层（观察与描述）
*考纲 章末总结，无条款*

- 放热反应：环境温度升高，$\Delta H < 0$
- 吸热反应：环境温度降低，$\Delta H > 0$

### 第二层：微观层（解释与机制）
*考纲 章末总结，无条款*

- 断键吸热（克服静电引力，提升势能）
- 成键放热（静电引力做功，降低势能）
- 反应的净焓变 = 断裂键能之和 - 形成键能之和

### 第三层：动力学层（速率与障碍）
*考纲 章末总结，无条款*

- 活化能 $E_a$ 是反应发生的能量门槛
- 只有能量 $\geq E_a$ 的分子碰撞才能引发反应
- 催化剂通过提供更低 $E_a$ 的路径来加速反应
- 温度升高改变粒子的能量分布，具有足够能量发生反应的碰撞所占比例增加

这三个层次相互联系、层层递进，共同构成了化学能量学的完整理论体系。掌握它们的内在逻辑关系，是真正理解化学动力学的关键所在。

---
