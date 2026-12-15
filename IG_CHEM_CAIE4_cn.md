# Topic 4: Electrochemistry — 深度原理扩展

---

## 4.1 电解（Electrolysis）

---

### 4.1.1 电解的本质定义与底层原理
*考纲 4.1.1 / 4.1.2（Core）*

#### 什么是电解？ (What is Electrolysis?)
**电解 (Electrolysis)** 的定义为：通过**电流**的作用，迫使 ionic compound（离子化合物）在其熔融状态或水溶液中发生**化学分解**的过程。
**Electrolysis** is defined as: the process in which an **ionic compound**, when molten or in aqueous solution, undergoes **chemical decomposition** by the passage of an **electric current**.
这一定义中蕴含了三个关键要素：
This definition embodies three key elements:
1. **电流的存在**——外部电源提供能量
2. **离子化合物的存在**——提供可自由移动的带电粒子
3. **分解的发生**——化学键被打断，物质发生根本性转化
1. **Presence of an electric current** — an external power source provides energy
2. **Presence of an ionic compound** — providing freely moving charged particles
3. **Occurrence of decomposition** — chemical bonds are broken, substances undergo fundamental transformation

~~~text
                 DC supply
                 (+)   (−)
                  |     |
                anode  cathode
             +----|-----|----+
             |  electrolyte |
             +--------------+
~~~

**Core｜先认装置和两极。** 直流电源正端接阳极，负端接阴极。两极浸在电解质中。熔融盐和盐的水溶液都可由可移动的离子导电。

#### 外加电源如何驱动电解 (How an External Power Supply Drives Electrolysis)

外电源提供电能，维持两极间的电势差，使电极上的化学反应持续进行。

For a non-spontaneous electrochemical reaction, this means that without external energy input the reaction **will not occur**. Electrolysis works precisely by injecting **electrical energy** to overcome this thermodynamic barrier, forcing the reaction to proceed in the "unnatural" direction.

Understood from an energy perspective:

$$\text{Electric Energy Input} \xrightarrow{\text{converts to}} \text{Chemical Energy (stored in products)}$$

This is why electrolysis is a process that **converts electrical energy into chemical energy**.

#### 电解池的核心组件剖析 (In-Depth Analysis of the Core Components of an Electrolytic Cell)
一个完整的电解池由以下**三个必不可少的组成部分**构成：
A complete electrolytic cell consists of the following **three indispensable components**:
**(a) 电源（Power Supply / DC Source）**
电源提供**直流电 (Direct Current, DC)**（**拓展**：考纲 4.1.1 只说 "by the passage of an electric current"）。交流电会使两极极性周期反转、产物在两极交替产生，所以实验室与工业电解都用直流电。
The power supply provides **Direct Current (DC)**. This is critically important — alternating current (AC) would reverse the polarity of the electrodes periodically, making stable electrolysis impossible.
电源的作用是在两个电极之间建立**电势差 (Potential Difference)**，单位为伏特 (V)。这个电势差必须**足够大以驱动**电解反应，否则电解无法进行。
The power supply establishes a **potential difference** between the two electrodes, measured in volts (V). This potential difference must be **large enough to drive** the electrolysis reaction; otherwise, electrolysis cannot proceed.
**(b) 电极（Electrodes）**
电极是浸入电解质中的**导体**，通常为**石墨（碳）**或**铂**——两者均为**惰性电极（Inert Electrodes）**——在本课程条件下它们不提供离子（区别于 Cu 阳极），只提供电子转移的界面；**但并不绝对不反应**：石墨阳极产氧时会被氧化出少量 CO₂（见本章附录）。
Electrodes are **conductors** immersed in the electrolyte, typically made of **graphite (carbon)** or **platinum** — both are **inert electrodes**, meaning they themselves do not participate in the chemical reaction, but merely provide the interface for electron transfer.
**两极的定义与命名**：
**Definitions and polarities of the two electrodes**:

| 电极 | 极性 | 发生的反应 | 电子流向 |
|------|------|-----------|---------|
| **阳极 (Anode)** | **正极 (+)** | **氧化 (Oxidation)** | 电子**离开**阳极，流入外电路 |
| **阴极 (Cathode)** | **负极 (-)** | **还原 (Reduction)** | 电子**进入**阴极，来自外电路 |

| Electrode | Polarity | Reaction Occurring | Electron Flow |
|-----------|----------|-------------------|---------------|
| **Anode** | **Positive (+)** | **Oxidation** | Electrons **leave** the anode, flowing into the external circuit |
| **Cathode** | **Negative (-)** | **Reduction** | Electrons **enter** the cathode, coming from the external circuit |
**一个重要记忆口诀**：在电解池中，**正极连正极，负极连负极**——电源的正极连接电解池的阳极（正极），电源的负极连接电解池的阴极（负极）。
**An important mnemonic**: In an electrolytic cell, **positive connects to positive, negative connects to negative** — the positive terminal of the power supply connects to the anode (positive) of the electrolytic cell, and the negative terminal of the power supply connects to the cathode (negative).
**(c) 电解质（Electrolyte）**
电解质是能够传导离子电流并发生电解的熔体或溶液。例如稀硫酸提供可移动离子，水也参与电极反应。
The electrolyte is the molten or aqueous substance that conducts through mobile ions and undergoes electrolysis. In dilute sulfuric acid the acid supplies mobile ions and water participates in the electrode reactions.

熔融态 vs 水溶液态的电解质区别：
Differences between molten state and aqueous state electrolytes:

| 状态 | 离子来源 | 特点 |
|------|---------|------|
| **熔融态 (Molten)** | 纯离子化合物受热熔化 | 仅有该化合物的离子存在，无 $\text{H}^+$ 和 $\text{OH}^-$ |
| **水溶液态 (Aqueous)** | 离子化合物溶解于水 | 水或溶液中的 H⁺、OH⁻ 也可能参与电极反应 |

| State | Source of Ions | Characteristics |
|-------|---------------|-----------------|
| **Molten** | Pure ionic compound heated until melted | Only the ions of that compound are present; no $\text{H}^+$ and $\text{OH}^-$ |
| **Aqueous** | Ionic compound dissolved in water | Water or the H⁺ or OH⁻ in solution may also participate at the electrodes |

**Core｜认产物，再描述现象。** 从熔融 PbBr₂ 开始。Pb²⁺ 向阴极移动，形成铅。Br⁻ 向阳极移动，形成 Br₂。下表三组均使用惰性电极（石墨或铂）。

| 电解质 | 阴极产物与可见现象 | 阳极产物与可见现象 |
|---|---|---|
| 熔融 PbBr₂ | 铅，有光泽的**灰色固体**（MS: `grey solid`） | 溴，红棕色蒸气 |
| 浓 NaCl 水溶液 | 氢气，无色气泡 | 氯气，黄绿色气体 |
| 稀 H₂SO₄ | 氢气，无色气泡 | 氧气，无色气泡 |

> 上表每一格的"现象"都要用给分表的原词：`bubbles`（`0620_s25_ms_42` 3(b)(iii) 这一个词独占 1 分）、`(pale) yellow-green`（`0620_m26_ms_42` 3(a)(ii)）、`(shiny) grey solid`、`pink solid`。完整对照表见 `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md` C.11。

**Core｜电镀。** 待镀物件作阴极，电解液提供镀层金属的阳离子。采用可溶阳极时，阳极是镀层金属。电镀可改善外观或增强耐腐蚀性，具体接线见 §4.1.8。

### 4.1.2 电解过程中电荷传递的完整路径
*考纲 4.1.8（Supplement）*

这是理解电解的**核心机制**。电解的电荷传递是一个**闭合的完整回路**，可观察到三种同时进行的电荷转移方式：

#### 外电路中的电子流动（金属导体）

~~~text
                          DC source
                       (+)         (−)
                        ^           |
                     e− |        e− v
                      anode       cathode
                        |           |
                  +-----|-----------|-----+
                  | anions <--   --> cations
                  |       electrolyte    |
                  +-----------------------+
~~~

阳极的电子沿导线流向电源正端，电源负端经另一根导线把电子送入阴极。电解质内部由可移动的离子传递电荷。

#### 电极界面的电子得失（氧化与还原）

这是电解中**化学变化**实际发生的地方。

**在阳极（Anode）——氧化反应**：

阳极发生失去电子的过程，称为氧化。参与反应的可以是电解质中的物种，也可以是阳极材料，例如硫酸铜溶液中的铜阳极。

例如惰性阳极上的氯离子：2Cl⁻ → Cl₂ + 2e⁻。

电子通过相应导线进入电源正端。

**在阴极（Cathode）——还原反应**：

阴极发生获得电子的过程，称为还原。参与反应的可能是阳离子或水。

例如阴极上的铜离子：Cu²⁺ + 2e⁻ → Cu。

#### 电解质内部的离子迁移

在熔融或水溶液电解质中，离子进行**定向移动**：

- **阳离子 (Cations, +)**：向**阴极**移动（因为阴极带负电，异性相吸）
- **阴离子 (Anions, -)**：向**阳极**移动（因为阳极带正电）

这一离子迁移形成了电解质内部的**离子电流 (Ionic Current)**，使整个电路闭合。

#### 完整回路的统一描述

导线中电子流动、电极处电子得失和电解质中离子迁移同时发生。

---

**Supplement 自测｜换一侧接线。** 确认 X、Y 各是哪一极，然后标出两段导线里的电子及熔体中的 Na⁺、Cl⁻ 各自的方向。

~~~text
                 DC supply
                 (−)   (+)
                  |     |
                  X     Y
             +----|-----|----+
             |  molten NaCl |
             +--------------+
~~~

<details class="note">
<summary>参考答案</summary>
<p>X 接负端，是阴极；Y 接正端，是阳极。电子沿一段导线从电源负端到 X，沿另一段从 Y 到电源正端。Na⁺ 向 X，Cl⁻ 向 Y。这三处的电荷传递同时发生。</p>
</details>

### 4.1.3 阳极与阴极反应的产物规律与适用条件
*考纲 4.1.3 / 4.1.4（Core）*

先查看电解质是熔融物还是水溶液，再确认电极材料。以下规则先按惰性电极讨论。若给铜阳极和 CuSO₄ 水溶液，先考虑铜阳极自身的氧化，见 4.1.7。


#### 阴极产物规律 (Cathode Product Rules)
在阴极发生还原反应。哪些离子能获得电子取决于**获得电子的难易程度**，即**该离子在反应性序列中的位置（越不活泼的金属阳离子越易得电子）**。
Which ions gain electrons depends on their **position in the Reactivity Series** (less reactive metal cations gain electrons more easily),
**一般规律**：
**General rule**:
水溶液阴极：$$\text{M}^{n+}(aq) + ne^- \rightarrow \text{M}(s) \qquad \text{或} \qquad 2\text{H}^+(aq) + 2e^- \rightarrow \text{H}_2(g)$$
熔融态阴极**只有**前一条：$$\text{M}^{n+}(l) + ne^- \rightarrow \text{M}(l)$$

> 第二式**仅限水溶液**：熔融 NaCl 的阴极产物是 Na，不是 H₂（`0620_m26_ms_42` 3(d)(ii) M1 = sodium）。
即：在阴极，要么析出**金属**，要么析出**氢气**。
That is: at the cathode, either a **metal** is deposited or **hydrogen gas** is evolved.

#### 阳极产物规律 (Anode Product Rules)
在阳极发生氧化反应。哪些阴离子能失去电子同样取决于其**失去电子的难易程度**。
Oxidation occurs at the anode. Which anions lose electrons depends on their **tendency to lose electrons**.
**一般规律**：
**General rule**:
$$2\text{X}^- \rightarrow \text{X}_2 + 2e^- \quad (\text{X} = \text{Cl, Br, I}) \qquad 4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2(g) + 4e^-$$
例如在惰性阳极，2Br⁻ → Br₂ + 2e⁻。在某些水溶液中阳极生成 O₂。**浓度决定卤素还是氧气**：浓卤化物溶液 → 卤素；稀溶液 → 水/OH⁻ 被氧化出 O₂（`0620_s26_ms_41` 5(a)(iv) 的 M2 接受 `(the solution is) dilute`）。
即：在阳极，要么析出**非金属单质**（如卤素），要么析出**氧气**。
That is: at the anode, either a **non-metal element** (such as a halogen) is evolved or **oxygen gas** is evolved.

### 4.1.4 熔融态电解——最简情况的理论分析
*考纲 4.1.3(a) / 4.1.5（Core）+ 4.1.11（Supplement）*

#### 为什么熔融态最简单？ (Why is the Molten State the Simplest?)
当离子化合物以熔融态存在时，电解质中**只有一种阳离子和一种阴离子**，不存在竞争性离子。因此产物预测是**最直接的**：
When an ionic compound exists in the molten state, the electrolyte contains **only one type of cation and one type of anion** — there are no competing ions. Therefore, product prediction is **most straightforward**:
例如用惰性电极电解熔融氯化镁：
For example, predict the products of molten magnesium chloride with inert electrodes:
$$\text{阴极还原: } \text{Mg}^{2+}(l) + 2e^- \rightarrow \text{Mg}$$
$$\text{阳极氧化: } 2\text{Cl}^{-}(l) \rightarrow \text{Cl}_2(g) + 2e^-$$

#### 熔融态电解的深层原理 (Deep Principles of Molten Electrolysis)
熔融态的离子化合物已不存在晶格结构，离子间的静电吸引力已被热能克服，离子可以**自由移动**，因此接通电源后离子即可定向迁移而导电。
In the molten state, the ionic compound's crystal lattice has been broken down, the electrostatic attraction between ions has been overcome by thermal energy, and the ions can **move freely**, so they can carry charge through the melt once a voltage is applied.

#### 电极反应的本质——半方程（Ionic Half-Equations） (The Nature of Electrode Reactions — Ionic Half-Equations)

**写式顺序。** 先写反应物和真实产物，再配平原子，最后加电子配平净电荷。以 Br₂ 为例，左边要有 2Br⁻，总电荷为 −2，右边写 Br₂ + 2e⁻。Pb²⁺ 变为 Pb 时左边加 2e⁻，两边电荷均为零。

> **给分结构（2–3 分怎么来的）**：M1 = 题面给的物种 + 电子写在正确一侧（`0620_w23_ms_42` 4(b)(ii)：`M1 any negative Cl species losing electron(s)`；`0620_s24_ms_41` 3(c)(ii)：`M1 H⁺ + e⁻ on left hand side`）；M2 = 整式配平正确；M3 = 电荷/原子都对。**状态符号不写不扣分**：`IGNORE state symbols`（`0620_s26_ms_41` 5(a)(iii)），除非题目明写 Include state symbols。另外该份 MS 还写了 `ALLOW multiples`（系数可同倍放大）与 `SALVAGE MARK ALLOW 1 mark for 2H⁺ → H₂ − 2e⁻`（写反了仍可救 1 分）。

每个电极上发生的反应可以用**离子半方程**表示。这类方程必须满足：
Reactions occurring at each electrode can be represented by **ionic half-equations**. These equations must satisfy:
1. **质量守恒**：方程两端原子种类和数量相等
2. **电荷守恒**：方程两端总电荷数相等
3. **电子数量的显式表达**
1. **Conservation of mass**: equal numbers and types of atoms on both sides
2. **Conservation of charge**: equal total charge on both sides
3. **Explicit expression of electron count**
**半方程的一般形式**：
**General forms of half-equations**:
阴极（还原半方程）：
Cathode (reduction half-equation):
$$\text{Ox} + ne^- \rightarrow \text{Red}$$
阳极（氧化半方程）：
Anode (oxidation half-equation):
$$\text{Red} \rightarrow \text{Ox} + ne^-$$
这里 Ox 代表氧化态（Oxidised form），Red 代表还原态（Reduced form）。
Here, Ox represents the oxidised form and Red represents the reduced form.

**Core 自测｜换成氧化物。** 用惰性电极电解熔融 ZnO。分别写两极产物。

<details class="note">
<summary>参考答案</summary>
<p>阴极得到锌，阳极得到氧气。可先找出 Zn²⁺ 和 O²⁻。写半方程时，从 Zn 和 O₂ 出发，按原子数和净电荷配平。</p>
</details>

### 4.1.5 水溶液态电解——竞争反应的深层原理
*考纲 4.1.3(b)(c)（Core）+ 4.1.10（Supplement）*

**作题流程。** 判断熔融或水溶液 → 看电极材料 → 分别列两极可反应的物种 → 按浓度和金属相对氢的活泼性判断 → 检查方程式和现象。金属反应性序列见 Topic 9 §9.4。


#### 为什么水溶液更复杂？ (Why is Aqueous Electrolysis More Complex?)
当离子化合物溶于水后，电解质中除了该化合物提供的阳离子和阴离子外，还有**来自水自身的离子**：
When an ionic compound dissolves in water, besides the cations and anions provided by the compound itself, the electrolyte also contains **ions from water**:
$$\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq)$$
水可以直接在电极上反应。酸性溶液中的 H⁺ 和碱性溶液中的 OH⁻ 也能分别参与电极反应。
Water can react directly at electrodes. H⁺ in acidic solution and OH⁻ in alkaline solution can also take part in the electrode reactions.

#### 阴极放电顺序的原理 (The Principle of Cathode Discharge Order)
阴极可能还原金属离子，也可能生成氢气。**生成氢气时默认写 H⁺ 得电子**：$2\text{H}^+ + 2e^- \rightarrow \text{H}_2$。
> 给分表口径：`0620_s24_ms_41` 3(c)(ii) 的 M1 就是 `H⁺ + e⁻ on left hand side`（`0620_s25_ms_22` Q11 的答案也是 H⁺ 式）。写水式 `2H₂O + 2e⁻ → H₂ + 2OH⁻` 只在**题面已给 H₂O/OH⁻ 物种**或**该卷明确允许**时用（`0620_s26_ms_41` 5(a)(iii) 是以 `Special case` 字样接受的）。不要把它当成"中性溶液的标准写法"。

Reduction at the cathode may deposit a metal or produce hydrogen. **When hydrogen is formed, write H⁺ gaining electrons by default**: $2\text{H}^+ + 2e^- \rightarrow \text{H}_2$.
> Mark-scheme wording: `0620_s24_ms_41` 3(c)(ii) M1 is literally `H⁺ + e⁻ on left hand side`. The water version `2H₂O + 2e⁻ → H₂ + 2OH⁻` is used only when the question has already given H₂O/OH⁻ **or** that paper explicitly allows it (`0620_s26_ms_41` 5(a)(iii) accepts it as a `Special case`).
定性分析可以从**反应性系列 (Reactivity Series)** 推导：
A qualitative analysis can be derived from the **Reactivity Series**:
$$\text{反应性越强的金属，其阳离子越难获得电子}$$
这是因为高度活泼的金属（如 K, Na）原子极易失去电子形成阳离子，其逆过程——阳离子重新获得电子——则相应地**极其困难**。
This is because highly reactive metals (such as K, Na) lose electrons very easily to form cations; the reverse process — the cation regaining electrons — is correspondingly **extremely difficult**.
**关键结论**：
**Key conclusions**:
- 按课程模型，铜、银等比氢不活泼的金属，其离子可在阴极还原并析出金属。
- 若水溶液中的金属离子对应钠、钾、钙、镁等比氢活泼的金属，阴极通常生成氢气，金属离子仍留在溶液中。
- In the course model, ions of metals less reactive than hydrogen, such as copper or silver, can be reduced to the metal at the cathode.
- When the aqueous solution contains ions of a metal more reactive than hydrogen, such as sodium, potassium, calcium or magnesium, hydrogen is typically formed and the metal ions remain in solution.

#### 阳极放电顺序的原理 (The Principle of Anode Discharge Order)
在阳极，各种阴离子竞争失去电子。**谁更容易失去电子，谁就先放电**。
At the anode, various anions compete to lose electrons. **Whichever can lose electrons more easily discharges first**.
对于含氧阴离子的情况（如 $\text{SO}_4^{2-}, \text{NO}_3^-$），这些离子的结构非常**稳定**，极难被氧化。因此，在本课程涉及的惰性电极条件下，阳极通常由水或 $\text{OH}^-$ 的氧化生成氧气：
For oxyanions (such as $\text{SO}_4^{2-}, \text{NO}_3^-$), their structures are very **stable** and extremely difficult to oxidise. In the course examples with inert electrodes, oxygen forms through the oxidation of water or $\text{OH}^-$:
$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$
**惰性阳极的产物 (Anode products with inert electrodes)**
**关键结论**：
**Key conclusions**:
- 惰性阳极电解浓 NaCl 溶液得到氯气，按大纲模型电解稀 NaCl 溶液得到氧气。
- 含氧阴离子（$\text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}$ 等）很难放电，在这些惰性阳极的例子中生成氧气。
- Concentrated aqueous NaCl gives chlorine at an inert anode. Dilute aqueous NaCl gives oxygen in the syllabus model.
- Oxyanions ($\text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}$ etc.) are very difficult to discharge, and oxygen forms at the inert anode in these examples.


#### 同一种盐的三种条件

三组均用惰性电极。先判断形态，再判断两极产物。

| NaCl 的形态 | 阴极 | 阳极 |
|---|---|---|
| 熔融 | Na | Cl₂ |
| 稀水溶液 | H₂ | O₂ |
| 浓水溶液 | H₂ | Cl₂ |

常用课程例中，Na、K、Mg 比氢活泼，Cu、Ag 比氢不活泼。NaCl 从熔融变成水溶液后，水可以在阴极还原，产物变为 H₂。对比稀、浓 NaCl 水溶液，阴极产物相同，阳极产物随浓度改变。

**半方程与溶液条件。** 阴极生成氢气时，酸性体系可写 2H⁺ + 2e⁻ → H₂。若要表示中性或碱性溶液中水被还原，并说明 OH⁻ 怎样产生，写 2H₂O + 2e⁻ → H₂ + 2OH⁻。阳极生成氧气常写 4OH⁻ → 2H₂O + O₂ + 4e⁻，酸性条件下也可用 2H₂O → O₂ + 4H⁺ + 4e⁻ 表示，便于与酸性阴极式相加。两种阳极写法可通过两侧同加 H⁺，用 H⁺ + OH⁻ → H₂O 并约去水互相转换。作答时使用题设给定的物种和条件。**默认优先级**：阴极 $2\text{H}^+ + 2e^- \rightarrow \text{H}_2$；阳极 $4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2 + 4e^-$（见 §4.1.6）。

**Supplement 自测。** 按课程模型，用石墨电极电解稀 KCl 水溶液和浓 KBr 水溶液。分别预测两极产物，并为稀 KCl 的阳极写出以 OH⁻ 表示的半方程。

<details class="note">
<summary>参考答案</summary>
<p>稀 KCl：阴极 H₂，阳极 O₂；4OH⁻ → 2H₂O + O₂ + 4e⁻。浓 KBr：阴极 H₂，阳极 Br₂。两种溶液中 K⁺ 均留在溶液中。</p>
</details>

### 4.1.6 典型电解体系的理论深度解析
*考纲 4.1.3（Core）+ 4.1.9（Supplement）*

#### 熔融 PbBr₂ 电解的理论分析 (Molten PbBr₂ Electrolysis)
**电解质**：纯熔融 $\text{PbBr}_2$
**Electrolyte**: pure molten $\text{PbBr}_2$
**存在的离子**：$\text{Pb}^{2+}$（阳离子）和 $\text{Br}^-$（阴离子）
**Ions present**: $\text{Pb}^{2+}$ (cation) and $\text{Br}^-$ (anion)
**阴极反应**——$\text{Pb}^{2+}$ 获得电子被还原为铅单质：
**Cathode reaction** — $\text{Pb}^{2+}$ gains electrons and is reduced to lead metal:
$$\text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l)$$
**观察现象**：阴极析出**有光泽的灰色固体**（答题写 `(shiny) grey solid`）。
> `0620_w23_ms_42` 4biv 的给分点就是 `(shiny) grey AND solid`。虽然反应温度高于铅的熔点、电极附近可能见到银灰色液滴，**答题栏不要写 molten / liquid**。半方程里铅写 $\text{Pb}(l)$ 是另一回事（那描述的是电解温度下的相态）。

**Observation**: a **shiny grey solid** deposits at the cathode (answer `(shiny) grey solid`).
> `0620_w23_ms_42` 4biv accepts exactly `(shiny) grey AND solid`. Even though the melt is above lead's melting point, do **not** write molten/liquid in the answer line.
**阳极反应**——$\text{Br}^-$ 失去电子被氧化为溴分子：
**Anode reaction** — $\text{Br}^-$ loses electrons and is oxidised to bromine molecules:
$$2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^-$$
**观察现象**：阳极产生**红棕色有毒气体**（溴蒸气）。
**Observation**: a red-brown toxic gas (bromine vapour) is produced at the anode.
**总反应方程**：
**Overall equation**:
$$\text{PbBr}_2(l) \xrightarrow{\text{electrolysis}} \text{Pb}(l) + \text{Br}_2(g)$$
这是一个典型的**无竞争**电解案例，产物完全可预测。
This is a typical **competition-free** electrolysis case; the products are completely predictable.

#### 浓 NaCl 水溶液电解的理论分析 (Concentrated NaCl Solution Electrolysis)
**电解质**：浓 $\text{NaCl}(aq)$
**Electrolyte**: concentrated $\text{NaCl}(aq)$
**存在的离子**：
- 来自 NaCl：$\text{Na}^+$、$\text{Cl}^-$
- 来自水：$\text{H}^+$、$\text{OH}^-$
**Ions present**:
- From NaCl: $\text{Na}^+$, $\text{Cl}^-$
- From water: $\text{H}^+$, $\text{OH}^-$
**阴极候选反应**：钠离子析出金属，或水还原生成氢气。
**Cathode candidates**: reduction of Na⁺ or reduction of water
根据反应性系列，$\text{Na}$ 远在 $\text{H}$ 之上，所以阴极还原水并生成氢气。
According to the reactivity series, Na is far above H, so water is reduced to hydrogen at the cathode.
**阴极实际反应**：
**Actual cathode reaction**:
$$2\text{H}_2\text{O}(l) + 2e^- \rightarrow \text{H}_2(g) + 2\text{OH}^-(aq)$$
**观察现象**：阴极产生**无色气泡**（氢气）。
**Observation**: colourless bubbles (hydrogen) at the cathode.
**阳极竞争**：$\text{Cl}^-$ vs $\text{OH}^-$
**Anode competition**: $\text{Cl}^-$ vs $\text{OH}^-$
在题设的浓盐水和惰性电极条件下，氯离子在阳极氧化。
In the course model for concentrated brine with inert electrodes, chloride is oxidised at the anode.
**阳极实际反应**：
**Actual anode reaction**:
$$2\text{Cl}^-(aq) \rightarrow \text{Cl}_2(g) + 2e^-$$
**观察现象**：阳极产生**黄绿色气体**（氯气）。
**Observation**: yellow-green gas (chlorine) at the anode.
**剩余溶液**：阴极还原水时生成 OH⁻，Na⁺ 留在溶液中。在分隔两极产物的模型中，可收集氢氧化钠溶液。将两半方程相加并消去电子，得到下式。
**Remaining solution**: Water reduction produces OH⁻ at the cathode, and Na⁺ remains in solution. In a cell with the anode and cathode products separated, sodium hydroxide solution can be collected. Add the half-equations and cancel the electrons to obtain the overall equation.
**总反应**：
**Overall equation**:
$$2\text{NaCl}(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} \text{H}_2(g) + \text{Cl}_2(g) + 2\text{NaOH}(aq)$$

#### 稀 H₂SO₄ 水溶液电解的理论分析 (Dilute H₂SO₄ Solution Electrolysis)
**电解质**：稀 $\text{H}_2\text{SO}_4(aq)$
**Electrolyte**: dilute $\text{H}_2\text{SO}_4(aq)$
**存在的离子**：
- 来自 H₂SO₄：$\text{H}^+$、$\text{SO}_4^{2-}$
- 来自水：$\text{H}^+$、$\text{OH}^-$
**Ions present**:
- From H₂SO₄: $\text{H}^+$, $\text{SO}_4^{2-}$
- From water: $\text{H}^+$, $\text{OH}^-$
**阴极反应**：$\text{H}^+$ 获得电子还原为氢气：
**Cathode reaction**: $\text{H}^+$ gains electrons and is reduced to hydrogen:
$$2\text{H}^+(aq) + 2e^- \rightarrow \text{H}_2(g)$$
**阳极反应**：水被氧化，生成氧气和 H⁺。在酸性条件下，用下式方便与阴极式相加。
**Anode reaction**: Water is oxidised to oxygen and H⁺. This form is convenient for adding the half-equations in acidic solution.
$$2\text{H}_2\text{O}(l) \rightarrow \text{O}_2(g) + 4\text{H}^+(aq) + 4e^-$$
**观察现象**：阴极产生氢气气泡，阳极产生氧气气泡。气体体积比为 $2:1$（$\text{H}_2:\text{O}_2$），与水的组成一致。
**Observation**: hydrogen bubbles at the cathode, oxygen bubbles at the anode. The gas volume ratio is $2:1$ ($\text{H}_2:\text{O}_2$), consistent with the composition of water.
阴极半方程乘 2 后与阳极式相加，消去 4e⁻ 与 4H⁺。同温同压收集气体时，系数比给出体积比。

**总反应**：
**Overall equation**:
$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$
值得注意的是，这个总方程中 **$\text{H}_2\text{SO}_4$ 实际上并未被消耗** ，它仅仅起到了**增强溶液电导率**的作用（纯水因离子浓度极低而几乎不导电）。
Note that in this overall equation **$\text{H}_2\text{SO}_4$ is not actually consumed** — it only serves to **increase the conductivity** of the solution (pure water conducts almost no electricity because of its extremely low ion concentration).

#### CuSO₄ 水溶液电解的理论分析（惰性电极） (CuSO₄ Solution Electrolysis (Inert Electrodes))
**电解质**：$\text{CuSO}_4(aq)$
**Electrolyte**: $\text{CuSO}_4(aq)$
**存在的离子**：
- 来自 CuSO₄：$\text{Cu}^{2+}$、$\text{SO}_4^{2-}$
- 来自水：$\text{H}^+$、$\text{OH}^-$
**Ions present**:
- From CuSO₄: $\text{Cu}^{2+}$, $\text{SO}_4^{2-}$
- From water: $\text{H}^+$, $\text{OH}^-$
**阴极竞争**：$\text{Cu}^{2+}$ vs $\text{H}^+$
**Cathode competition**: $\text{Cu}^{2+}$ vs $\text{H}^+$
$\text{Cu}$ 在反应性系列中位于 $\text{H}$ 之下，因此 $\text{Cu}^{2+}$ 比 $\text{H}^+$ 更容易获得电子，优先放电。
Cu lies below H in the reactivity series, so $\text{Cu}^{2+}$ gains electrons more easily than $\text{H}^+$ and discharges first.
**阴极实际反应**：
**Actual cathode reaction**:
$$\text{Cu}^{2+}(aq) + 2e^- \rightarrow \text{Cu}(s)$$
**观察现象**：阴极表面析出**粉红色（pink）铜固体**，溶液蓝色逐渐变浅。
> 给分表用词是 **pink**（`0620_w24_ms_41` 3(e)(iv) = `pink AND solid`；`0620_w24_qp_43` 表 2.1 题面写作 `pink-brown solid`）。不要写 purple-red（本笔记附录旧版就写错）——要写"pink / pink-brown **solid**"。

**Observation**: a **pink solid** of copper deposits on the cathode; the blue colour of the solution gradually fades.
> The scheme wording is **pink** (`0620_w24_ms_41` 3(e)(iv) = `pink AND solid`; the question paper `0620_w24_qp_43` itself writes `pink-brown solid`). Avoid purple-red.
**阳极竞争**：$\text{SO}_4^{2-}$ vs $\text{OH}^-$
**Anode competition**: $\text{SO}_4^{2-}$ vs $\text{OH}^-$
硫酸根在这些条件下作为旁观离子，**OH⁻（来自水）在惰性阳极被氧化**。
Sulfate is a spectator ion in these conditions; **OH⁻ from water is oxidised at the inert anode**.
**阳极实际反应（考试写这条）**：
**Actual anode reaction (write this one)**:
$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$
> **给分表口径**：`0620_s25_ms_42` 3(b)(iv) 的三分按此式给——M1 = `any negatively charged OH species losing electrons`，或 `H₂O + O₂ as only products on RHS`；`0620_w24_ms_43` 2(b)(ii) 的 M1 也是 `OH⁻ AND e⁻`。写 H⁺ 式时 M1 的 OH⁻ 条件不满足。**本体系默认写 OH⁻ 式。**

仅在**题面已给 H⁺ 物种**、或要把阴阳两极配成酸性总式时，才改用下面这条等价式：
Only switch to the equivalent form below if the question has already given H⁺ **or** you need an acidic overall equation:
$$2\text{H}_2\text{O}(l) \rightarrow \text{O}_2(g) + 4\text{H}^+(aq) + 4e^-$$
**观察现象**：阳极产生**无色气泡**（氧气）。给分措辞：**bubbles**（`0620_s25_ms_42` 3(b)(iii) 这一个词独占 1 分）。
**Observation**: colourless bubbles (oxygen) at the anode. Mark point: **bubbles**.
将阴极式乘 2 后与阳极式相加，约去 4e⁻。阳极消耗 OH⁻（相当于生成 H⁺），因此酸性增强。

**总反应**：
**Overall equation**:
$$2\text{CuSO}_4(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{Cu}(s) + \text{O}_2(g) + 2\text{H}_2\text{SO}_4(aq)$$
注意：溶液中逐渐形成 $\text{H}_2\text{SO}_4$，导致溶液酸性增强。
Note: $\text{H}_2\text{SO}_4$ gradually forms in the solution, so the solution becomes more acidic.

### 4.1.7 活性电极与惰性电极的核心区别
*考纲 4.1.9（Supplement）*

| CuSO₄ 水溶液 | 阴极 | 阳极 | 溶液 |
|---|---|---|---|
| 两根石墨电极 | **粉红色铜**沉积（MS: `pink AND solid`），质量增加 | 氧气气泡 | 蓝色逐渐变浅 |
| 两根铜电极 | 铜沉积，质量增加 | 铜溶解，质量减少 | 理想情况下蓝色近似不变 |

使用铜电极时，每传递 2 mol 电子，阳极溶出 1 mol 铜，阴极沉积 1 mol 铜。


#### 惰性电极（Inert Electrodes）
惰性电极**不参与化学反应**，仅提供电子交换的表面。典型材料：
Inert electrodes **do not participate in chemical reactions**; they only provide a surface for electron exchange. Typical materials:
- **石墨/碳 (Graphite/Carbon)**：层状结构，可导电，在本章例题中通常视为惰性
- **铂 (Platinum)**：贵金属，极稳定，可反复使用，但成本高昂
- **Graphite / carbon**: layered structure, conducts electricity, commonly treated as inert in the course examples
- **Platinum**: noble metal, extremely stable, reusable, but expensive
在惰性电极下，阳极产物来自**电解质的阴离子**或**水中的 $\text{OH}^-$**。
With inert electrodes, the anode product comes from the **electrolyte's anions** or **water's $\text{OH}^-$**.

#### 活性电极（Active Electrodes）——以铜电极为例 (Active Electrodes — The Copper Electrode Example)
活性电极**本身参与化学反应**。最典型的例子是用**铜电极**电解 $\text{CuSO}_4$ 溶液。
Active electrodes **themselves participate in chemical reactions**. The most typical example is electrolysing $\text{CuSO}_4$ solution with **copper electrodes**.
**电极变化情况**：
**What happens at each electrode**:
**阴极**：与惰性电极一样，$\text{Cu}^{2+}$ 获得电子析出铜：
**Cathode**: as with inert electrodes, $\text{Cu}^{2+}$ gains electrons and deposits copper:
$$\text{Cu}^{2+}(aq) + 2e^- \rightarrow \text{Cu}(s)$$
阴极质量**增加**。
The cathode mass **increases**.
**阳极**：铜电极本身发生**氧化**，而不是溶液中的阴离子放电：
**Anode**: the copper electrode itself is **oxidised**, rather than the anions in solution discharging:
$$\text{Cu}(s) \rightarrow \text{Cu}^{2+}(aq) + 2e^-$$
阳极质量**减少**（铜逐渐溶解进入溶液）。
The anode mass **decreases** (copper gradually dissolves into the solution).
**核心原理**：
**Core principle**:
当使用活性金属（如 Cu）做阳极时，金属本身失去电子的倾向**远大于**阴离子放电的倾向。因此，阳极金属**主动溶解**进入溶液，形成了离子。
When an active metal (such as Cu) is used as the anode, the metal's own tendency to lose electrons is **far greater** than that of the anions to discharge. Therefore, the anode metal **actively dissolves** into the solution, supplying ions.
**Important conclusion**: with active electrodes, the **metal electrode itself is consumed** at the anode, while the concentration of metal ions in solution **stays approximately constant in this model** (the $\text{Cu}^{2+}$ dissolving from the anode exactly replenishes the $\text{Cu}^{2+}$ deposited at the cathode). This is the principle behind copper plating with a soluble copper anode.
**重要结论**：当使用活性电极时，阳极的**金属电极本身被消耗**，而溶液中的金属离子浓度在这一铜电极模型中**近似保持不变**（因为从阳极溶解的 $\text{Cu}^{2+}$ 刚好补充了在阴极析出的 $\text{Cu}^{2+}$）。这是可溶铜阳极用于镀铜的依据。

**自测｜只更换一个电极（Supplement）。** 电解 CuSO₄ 水溶液。第一组使用石墨阳极和铜阴极；第二组把阳极换成铜，其余相同。指出两组阴极的共同现象，预测阳极和溶液各有什么差异，并为两种阳极各写一个半方程。

<details class="note">
<summary>参考答案</summary>
<p>两组阴极都会沉积铜，质量增加。由于阴极本身是铜，可通过比较实验前后的质量确认。第一组石墨阳极产生氧气，半方程为 2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻。Cu²⁺ 减少，溶液蓝色变浅。第二组铜阳极质量减少，半方程为 Cu(s) → Cu²⁺(aq) + 2e⁻。理想情况下，阳极补充的 Cu²⁺ 抵消阴极消耗的 Cu²⁺，溶液蓝色基本不变。</p>
</details>

### 4.1.8 电镀（Electroplating）的完整理论
*考纲 4.1.6 / 4.1.7（Core）*

#### 电镀的目的与原理 (The Purpose and Principle of Electroplating)
**电镀 (Electroplating)** 是利用电解在一种金属物体表面镀上一层**另一种金属薄层**的工艺。
**Electroplating** is a process that uses electrolysis to coat the surface of one metal object with a **thin layer of another metal**.
**目的**：
1. **改善外观**（如镀金、镀银，使其更美观）
2. **提高抗腐蚀性**（如镀铬、镀锌，保护基底金属不被氧化）
3. **增强耐磨性**（如镀铬，增加表面硬度）——**拓展**：考纲 4.1.6 只列"改善外观 + 耐腐蚀"两条，答题以那两条为主
**Purposes**:
1. **Improve appearance** (e.g. gold- or silver-plating for decoration)
2. **Improve corrosion resistance** (e.g. chromium- or zinc-plating to protect the base metal from oxidation)
3. **Increase wear resistance** (e.g. chromium-plating for a harder surface)

#### 电镀池的构造 (The Construction of an Electroplating Cell)

**镀铜示例。** 待镀钢片接电源负端作阴极，铜片接正端作阳极，电解液含 Cu²⁺，如硫酸铜溶液。下表适用于采用可溶金属阳极的课程装置。

电镀池是一个**特殊的电解池**，其设计高度针对性地利用了活性电极的原理：
An electroplating cell is a **special electrolytic cell** whose design exploits the principle of active electrodes:

| 组件 | 材料 | 作用 |
|------|------|------|
| 阴极 | **待镀物体**（如铁勺、钢制品） | 镀层金属在其表面沉积 |
| 阳极 | **镀层金属**（纯金属，如 Cu 或 Ag） | 不断溶解，补充溶液中的金属离子 |
| 电解质 | **镀层金属的可溶性盐溶液** | 提供镀层金属的阳离子 |

| Component | Material | Role |
|------|------|------|
| Cathode | **The object to be plated** (e.g. iron spoon, steel article) | The coating metal deposits on its surface |
| Anode | **The coating metal** (pure metal, e.g. Cu or Ag) | Continuously dissolves, replenishing the metal ions in solution |
| Electrolyte | **A soluble salt solution of the coating metal** | Supplies the cations of the coating metal |

#### 电镀的微观过程 (The Microscopic Process of Electroplating)
**阳极过程**（镀层金属溶解）：
**Anode process** (coating metal dissolves):
$$\text{M}(s) \rightarrow \text{M}^{n+}(aq) + ne^-$$
阳极的镀层金属原子失去电子，变为阳离子进入溶液。
The anode's coating metal atoms lose electrons and enter the solution as cations.
**阴极过程**（镀层金属沉积）：
**Cathode process** (coating metal deposits):
$$\text{M}^{n+}(aq) + ne^- \rightarrow \text{M}(s)$$
溶液中的 $\text{M}^{n+}$ 在待镀物体表面获得电子，还原为金属原子，均匀沉积形成镀层。
The $\text{M}^{n+}$ ions in solution gain electrons on the surface of the object being plated, being reduced to metal atoms that deposit uniformly as the coating.

**Core 自测｜换镀层。** 给铜匙镀银。在使用可溶阳极的装置中，选出阳极材料、阴极物件和一种合适的电解液。

<details class="note">
<summary>参考答案</summary>
<p>银片接电源正端作阳极，铜匙接负端作阴极，电解液提供 Ag⁺，例如硝酸银水溶液。</p>
</details>

### 4.1.9 电极反应与氧化还原的深度联系
*考纲 4.1.11（Supplement）；「共轭氧化还原对」属拓展*

#### 电解中的氧化与还原 (Oxidation and Reduction in Electrolysis)
电解的每个电极上发生的反应与氧化还原概念精细对应：
The reactions at each electrode of an electrolytic cell correspond precisely to the redox concepts:

| | 阳极 (Anode, +) | 阴极 (Cathode, -) |
|---|---|---|
| **反应类型** | **氧化 (Oxidation)** | **还原 (Reduction)** |
| **电子行为** | 失去电子 | 获得电子 |
| **氧化数变化** | 氧化数**增加** | 氧化数**降低** |

| | Anode (+) | Cathode (−) |
|---|---|---|
| **Reaction type** | **Oxidation** | **Reduction** |
| **Electron behaviour** | Loses electrons | Gains electrons |
| **Oxidation number change** | Oxidation number **increases** | Oxidation number **decreases** |

#### 共轭氧化还原对 (Conjugate Redox Pairs)

**选读。** 氧化数的完整方法见 Topic 6 §6.4。例如 Cu²⁺ 得电子变为 Cu，氧化数由 +2 降至 0。

**（拓展，A-level 内容，0620 不作要求）** 每个半反应都涉及一个**共轭氧化还原对 (Conjugate Redox Pair)**：
Each half-reaction involves a **conjugate redox pair**:
$$\text{Ox} + ne^- \rightleftharpoons \text{Red}$$
例如：
For example:
$$\text{Cu}^{2+} + 2e^- \rightleftharpoons \text{Cu}$$
$$\text{--- 氧化还原对: Cu}^{2+} \text{ (氧化态 Oxidised form)}, \text{Cu} \text{ (还原态 Reduced form)}$$
$$2\text{Cl}^- \rightleftharpoons \text{Cl}_2 + 2e^-$$
$$\text{--- 氧化还原对: Cl}_2 \text{ (氧化态 Oxidised form)}, \text{Cl}^- \text{ (还原态 Reduced form)}$$

## 4.2 氢氧燃料电池 (Hydrogen-Oxygen Fuel Cell)

---

### 4.2.1 燃料电池的根本原理——从化学能到电能的直接转化
*考纲 4.2.1（Core）*

氢氧燃料电池使用氢气和氧气发电，水是唯一的化学产物。电解水的逆反应关系指两个装置的总反应。

~~~text
             e− ----------[ load ]---------->
        (−) anode                       cathode (+)
    H2 ----> |    ion-conducting medium     | <---- O2
             |                               | ----> H2O
~~~
图示为酸性质子交换膜燃料电池。阳极氧化，阴极还原；这种命名也用于电解池。


#### 燃料电池 vs 电解池：可逆关系 (Fuel Cells vs. Electrolytic Cells: A Reversible Relationship)
电解池和燃料电池在能量转化方向上互为**逆过程**：
$$\text{电解池: } \text{Electrical Energy} \rightarrow \text{Chemical Energy}$$
$$\text{燃料电池: } \text{Chemical Energy} \rightarrow \text{Electrical Energy}$$
$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$

#### 氢氧燃料电池的总体反应 (The Overall Reaction of a Hydrogen-Oxygen Fuel Cell)
氢氧燃料电池的**总反应**极其简洁——本质上就是**电解水的逆过程**，只是以受控的方式进行：
The **overall reaction** of a hydrogen-oxygen fuel cell is remarkably simple — it is essentially the **reverse of the electrolysis of water**, carried out in a controlled manner:
$$\boxed{2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(l)}$$
但这看似简单的总反应背后，在燃料电池内部被分解为两个空间上分离的半反应，电子被迫通过外电路，从而**产生可用的电流**。
But behind this seemingly simple overall reaction, inside the fuel cell it is separated into two spatially distinct half-reactions, forcing electrons to travel through the external circuit, thereby **generating a usable electric current**.

### 4.2.2 燃料电池 vs 汽油发动机——多维度深度比较
*考纲 4.2.2（Supplement）*

**Supplement 自测。** 对比氢氧燃料电池和汽油发动机，各给一项燃料电池的优势和劣势。若氢由化石燃料制得，哪条结论仍然成立？

<details class="note">
<summary>参考答案</summary>
<p>燃料电池使用端的化学产物只有水，无直接 CO₂ 排放。氢气难储运，或加氢站覆盖较少。化石燃料制氢可能排放 CO₂，但电池使用端仍只产生水。</p>
</details>

#### 能量效率比较 (Energy Efficiency Comparison)
**汽油发动机**：
**Gasoline/Petrol Engine**:
汽油发动机是基于**热机 (Heat Engine)** 循环的，燃料中很大一部分能量以废热形式排出：
Gasoline engines operate on a **heat engine** cycle, so a large part of the fuel's energy is lost as waste heat:
**燃料电池**：
**Fuel Cell**:
燃料电池直接将化学能转化为电能，**不经过热能这一中间步骤**，因此废热损失小得多。
Fuel cells convert chemical energy directly into electrical energy, **bypassing the intermediate thermal energy step**, so they waste far less energy as heat.

#### 环境影响比较 (Environmental Impact Comparison)

| 方面 | 汽油发动机 | 氢氧燃料电池 |
|------|-----------|-------------|
| **直接产物** | $\text{CO}_2, \text{H}_2\text{O}, \text{NO}_x, \text{CO}$, 未燃烃类 | **仅有 $\text{H}_2\text{O}$** |
| **温室气体** | 大量 $\text{CO}_2$ 排放 | 使用端无直接 CO₂ 排放 |
| **使用端空气污染物** | $\text{NO}_x$、$\text{CO}$（有毒）、微粒 | **零** |
| **使用端酸雨相关排放** | $\text{NO}_x$ 和 $\text{SO}_2$（若含硫燃料） | **零** |

| Aspect | Petrol Engine | Hydrogen-Oxygen Fuel Cell |
|--------|---------------|---------------------------|
| **Direct products** | $\text{CO}_2, \text{H}_2\text{O}, \text{NO}_x, \text{CO}$, unburned hydrocarbons | **$\text{H}_2\text{O}$ only** |
| **Greenhouse gases** | Large amounts of $\text{CO}_2$ emitted | No direct CO₂ emissions at point of use |
| **Air pollutants at point of use** | $\text{NO}_x$ (photochemical smog), $\text{CO}$ (toxic), particulates | **Zero** |
| **Acid-rain emissions at point of use** | $\text{NO}_x$ and $\text{SO}_2$ (if sulfur-containing fuel) | **Zero** |

#### 实际应用中的挑战 (Practical Application Challenges)
**燃料电池的劣势**：
**Disadvantages of Fuel Cells**:
1. **氢气储存与运输的困难**
1. **Difficulty in hydrogen storage and transport**
   氢气在室温常压下密度很低（2 ÷ 24 ≈ 0.083 g dm⁻³），储存方式包括
   - **高压压缩**
   - **低温液化**（-253°C）
   - **金属氢化物储存**
    Hydrogen has low density at r.t.p. (2 ÷ 24 ≈ 0.083 g dm⁻³). Storage options include
    - **Cryogenic liquefaction** (-253°C)
    - **Metal hydride storage**
   这些储存方式各有额外的设备、质量或能耗成本。
    Storage imposes design and cost trade-offs, including added mass or energy use.
2. **氢气生产的能源成本**
2. **Energy cost of hydrogen production**
   目前大部分工业氢气来自**天然气重整**（steam methane reforming）：
    Currently, most industrial hydrogen comes from **steam methane reforming** (natural gas reforming):
   $$\text{CH}_4 + \text{H}_2\text{O} \rightarrow \text{CO} + 3\text{H}_2$$（**背景知识，非考纲要求**：25 套卷从未要求书写重整方程；劣势题的可得分点是下面的储氢与加氢站那几条）
   蒸汽重整消耗化石燃料，后续水煤气变换使 CO 与水蒸气生成更多氢气和 $\text{CO}_2$。使用低排放电力电解水可以生产低排放氢气，但电解水需要电能——全流程排放取决于电力来源等因素。
    Steam reforming uses fossil fuel. Subsequent water-gas shift converts CO and steam into more hydrogen and $\text{CO}_2$. Electrolysis powered by low-carbon electricity can produce low-emissions hydrogen — life-cycle emissions depend in part on how that electricity is generated.
3. **催化剂成本**
3. **Catalyst cost**
   铂 (Pt) 催化剂极其昂贵，且易被 $\text{CO}$ 中毒（如果氢气中含有 $\text{CO}$ 杂质）。
    Platinum (Pt) catalysts are extremely expensive and are easily poisoned by $\text{CO}$ (if the hydrogen contains $\text{CO}$ impurities).
4. **基础设施缺乏**——加氢站稀少，补能与续航受网点限制（MS 用词：`fewer (hydrogen) filling stations`，`0620_w24_ms_41` 5(a)(ii)）。同一份 MS 还接受 `hydrogen needs to be stored at high pressure`、`hydrogen hard to store`、`heavy tanks needed to store hydrogen`、`less efficient`——这几条就是劣势题的现成答案。
4. **Lack of infrastructure** — few hydrogen refuelling stations, which limits where the vehicles can be used (MS wording: `fewer (hydrogen) filling stations`, `0620_w24_ms_41` 5(a)(ii)). The same scheme also accepts `hydrogen needs to be stored at high pressure`, `hydrogen hard to store`, `heavy tanks needed to store hydrogen` and `less efficient`.
**汽油发动机的劣势**：不可再生、污染物排放、效率低、化石燃料耗竭。
**Disadvantages of Petrol Engines**: Non-renewable, pollutant emissions, low efficiency, depletion of fossil fuels.

### 4.2.3 电解与燃料电池的深层统一视角
*考纲 无独立条款：理解性内容*

#### 电解池与燃料电池的对称性 (The Symmetry Between Electrolytic Cells and Fuel Cells)

| 特性 | 电解池 | 燃料电池 |
|------|--------|---------|
| **能量转化** | 电能 → 化学能 | 化学能 → 电能 |
| **反应自发性** | 非自发 | 自发 |
| **电极极性** | 阳极 (+), 阴极 (-) | 阳极 (-), 阴极 (+) |
| **阳极反应** | 氧化，例如电解硫酸铜溶液时铜阳极发生 Cu → Cu²⁺ + 2e⁻ | 燃料氧化 |
| **阴极反应** | 阳离子或水还原 | 还原（氧气还原） |
| **外加电源** | 需要 | 不需要（本身就是电源） |

### 4.2.4 电解与电化学的核心总结
*考纲 章末总结，无条款*

电解和燃料电池是电化学的一体两面，统一于**电子在电极界面转移**这一根本过程：

$$\boxed{\text{电化学核心} \rightarrow \text{电子在电极与离子之间的转移}}$$

#### 五大核心概念清单

1. **电解的本质**：电能驱动非自发化学反应，实现物质分解
2. **电荷同时在三处传递**：导线中电子移动，电极界面得失电子，电解质内离子迁移
3. **预测产物**：先看电解质形态和电极材料，再按两极分别考虑金属反应性及卤化物浓度
4. **电极材料的角色**：惰性电极仅提供界面，活性电极参与反应（阳极溶解）
5. **燃料电池**：总反应与电解水相反，化学能直接转化为电能，产物只有水

#### 电化学的能量转化统一框架

$$
\begin{aligned}
\text{电解池 (Electrolytic Cell)} &: \quad \text{电能} \rightarrow \text{化学能} \\
\text{燃料电池 (Fuel Cell)} &: \quad \text{化学能} \rightarrow \text{电能} \\
\text{电镀池 (Electroplating Cell)} &: \quad \text{电能} + \text{阳极金属} \xrightarrow{\text{沉积}} \text{阴极镀层}
\end{aligned}
$$

这三种电化学装置构成了完整的电化学体系，它们共享相同的物理化学原理——**在电极界面发生电子转移**——只是应用方向和能量转化形式不同而已。

## Paper 2 / Paper 4 题型对照 (Question Types)

> 依据 0620（2026–2028）学习目标归纳，是题型地图，不是真题。

| Paper 2（选择题） | Paper 4（结构题） |
| --- | --- |
| 定义电解；阳极、阴极、电解质 | 描述电荷转移：导线中的电子、电极上的得失、电解质中的离子迁移 |
| 预测熔融二元化合物的产物 | 熔融 PbBr₂ 的电解：产物与现象 |
| 预测水溶液的产物（稀与浓的卤化物） | 浓 NaCl（卤水）与稀 H₂SO₄ 用惰性电极：产物与现象 |
| 阴极得金属或氢气，阳极得非金属 | CuSO₄ 溶液用碳电极与用铜电极的电解 |
| 电镀：为什么要电镀 | 描述如何给金属物件电镀，以及电镀的目的 |
| 氢氧燃料电池：唯一产物是水 | 氢氧燃料电池与汽油发动机相比的优缺点 |
| — | 写出阳极与阴极的离子半反应式 |

---


---

## 附：电化学关键实验操作指南

### A. 电解硫酸铜溶液实验

**实验目的**：观察电解 $\text{CuSO}_4$ 溶液时阴阳极的变化，验证放电顺序规律。

**装置**：直流电源、导线、石墨电极（惰性）×2、250 mL 烧杯、$\text{CuSO}_4(aq)$（约 0.5 mol/dm³）、鳄鱼夹

**步骤与观察**：

| 步骤 | 操作 | 现象 | 原理 |
|------|------|------|------|
| 1 | 将两石墨电极插入 $\text{CuSO}_4$ 溶液，接通直流电源（约 6V），在通电时收集阳极气体样品 | 阴极表面逐渐出现**粉红色固体**；阳极表面出现**气泡**（给分词常为 `bubbles`） | $\text{Cu}^{2+} + 2e^- \rightarrow \text{Cu}(s)$（阴极还原）；$4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2 + 4e^-$（阳极氧化）|
| 2 | 电解一段时间后断开电源，取出阴极观察 | 阴极表面覆盖一层**粉红色铜层**（MS: pink） | 铜的析出证明 $\text{Cu}^{2+}$ 在阴极被还原 |
| 3 | 收集阳极气体样品后，用**带火星的木条**检验 | 木条**复燃** | 确认阳极产生的气体是氧气 |
| 4 | 观察溶液颜色变化 | 蓝色**逐渐变浅** | $\text{Cu}^{2+}$ 浓度因析出而降低 |

### B. 电解水的实验（稀硫酸）

**实验目的**：验证水电解所得氢气与氧气的体积比为 2 : 1，进而推出元素质量比 H : O = 1 : 8。

**装置**：Hoffman 电解器（或代用装置：直流电源、石墨电极、装有稀 $\text{H}_2\text{SO}_4$ 的水槽、两支倒扣的装满溶液的试管）

**关键步骤**：
1. 向水中加入少量稀 $\text{H}_2\text{SO}_4$（或 $\text{NaOH}$）——纯水几乎不导电，加入电解质增强导电性
2. 接通直流电源（约 6V-12V），观察两极气泡产生
3. 阴极（负极）：同温同压下收集的气体体积**约为阳极的 2 倍**——气体为 $\text{H}_2$
4. 阳极（正极）：收集的气体体积约为阴极的一半——气体为 $\text{O}_2$

**气体检验**：
- 用点燃的木条靠近阴极收集的气体 → **爆鸣声**（氢气）
- 用带火星木条靠近阳极收集的气体 → **复燃**（氧气）

**体积比 2:1 的解释**：水分子式为 $\text{H}_2\text{O}$，每 2 个水分子电解生成 2 个 $\text{H}_2$ 分子和 1 个 $\text{O}_2$ 分子：

$$2\text{H}_2\text{O}(l) \rightarrow 2\text{H}_2(g) + \text{O}_2(g)$$

**常见误差来源**：
- 氧气在水中的溶解度略高于氢气，导致收集到的 $\text{O}_2$ 体积比理论值略小
- 阳极可能产生少量 $\text{CO}_2$（若使用碳电极，碳可被 $\text{O}_2$ 氧化）
- 若换成 NaCl 溶液，惰性阳极的产物取决于浓度。按课程模型，浓溶液的阳极产物是 Cl₂，稀溶液的是 O₂

**自测｜观察、鉴别和误差各回答什么？** 电解稀硫酸时，分别在阴极和阳极收集到 23.6 cm³、11.0 cm³ 的无色气体。写出鉴别两种气体的现象。计算实测体积比，并给出实测比值可能偏离 2:1 的一个原因。

<details class="note">
<summary>参考答案</summary>
<p>阴极气体遇点燃的木条有爆鸣声，是氢气。阳极气体使带火星的木条复燃，是氧气。实测 H₂:O₂ ≈ 2.15:1。若氧气溶解造成的相对损失大于氢气，实测比值就会偏大。</p>
</details>

### C. 电解熔融 $\text{PbBr}_2$ 实验（演示实验）

**仅供教师演示与现象分析。** 演示涉及含铅化合物、高温熔体和有毒溴蒸气，应在具备合适通风和试剂管理条件的学校实验室进行。


**实验目的**：展示熔融态离子化合物的电解过程，验证离子在熔融状态下可自由移动并导电。

**装置**：坩埚、加热炉（或本生灯）、石墨电极×2、直流电源、导线、$\text{PbBr}_2$ 固体

**操作要点**：
1. 将 $\text{PbBr}_2$ 固体放入坩埚中加热至熔化（熔点约 373°C）
2. 将石墨电极插入熔融 $\text{PbBr}_2$ 中，接通直流电源
3. 阴极（负极）：出现**有光泽的灰色固体**（铅的密度较大，沉于底部；答题写 `grey solid`，见 `0620_w23_ms_42` 4biv）
4. 阳极（正极）：产生**红棕色气体**（溴蒸气，有毒！——必须在通风橱中操作）

**注意事项**：此实验涉及有毒的溴蒸气和高温操作，通常为教师演示实验。溴具有强烈刺激性气味和腐蚀性，必须使用通风橱。

$$ \text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l) \quad \text{(阴极)} $$
$$ 2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^- \quad \text{(阳极)} $$

---
---
