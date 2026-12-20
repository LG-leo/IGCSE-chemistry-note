# Topic 4: Electrochemistry — Core 精要版

> **范围说明：** 本文件与完整版（`supplement/IG_CHEM_CAIE4_cn.md`）共用同一套内部小节号，只收录 0620（2026–2028）的 **Core** 条款（4.1.1–4.1.7、4.2.1）。省略的小节——§4.1.2（电荷传递三部分，4.1.8）、§4.1.7（CuSO₄ 的惰性电极与铜电极对比，4.1.9）、§4.1.9（电极反应与氧化还原，4.1.11）、§4.2.2（与汽油发动机比较，4.2.2）和 §4.2.3（统一视角）——全部属于 Supplement 或理解性拓展，编号跳号不代表内容缺失，见完整版。
>
> **小节号与考纲条款对照：**
>
> | 本节 | 考纲条款 |
> |---|---|
> | 4.1.1 | 4.1.1–4.1.3、4.1.6–4.1.7（Core） |
> | 4.1.3 | 4.1.3–4.1.5（Core） |
> | 4.1.4 | 4.1.3(a)、4.1.5（Core） |
> | 4.1.5 | 4.1.3(b)（Core；通用放电顺序为拓展解释） |
> | 4.1.6 | 4.1.3（Core） |
> | 4.1.8 | 4.1.6–4.1.7（Core） |
> | 4.2.1 | 4.2.1（Core） |
> | 4.2.4 | 章末总结，无条款 |
> | 附录 A | Supplement 4.1.9 拓展实验（Core 不要求） |
> | 附录 B、C | Core 4.1.3／4.1.5 的 AO3 实验操作 |

---

## 4.1 电解（Electrolysis）

---

### 4.1.1 电解的本质定义与底层原理
*考纲 4.1.1 / 4.1.2 / 4.1.3 / 4.1.6–7（Core）*

#### 什么是电解？ (What is Electrolysis?)
**电解 (Electrolysis)** 的定义为：通过**电流**的作用，迫使 ionic compound（离子化合物）在其熔融状态或水溶液中发生**化学分解**的过程。
**Electrolysis** is defined as: the process in which an **ionic compound**, when molten or in aqueous solution, undergoes **chemical decomposition** by the passage of an **electric current**.

**Core 自测 / Practice.** 补全定义的三处空白。Complete the three blanks in the definition. [2025 0620/42 Q3(a)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s25_qp_42.pdf#page=6)

Electrolysis is the decomposition of an … compound, when … or …, by the passage of an electric current.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>ionic（离子的）、molten（熔融）、in aqueous solution（在水溶液中）。</p>
</details>

~~~text
                    DC supply
                    (+)   (−)
                     │     │
            anode →  │     │  ← cathode
               ┌─────│─────│─────┐
               │~~~~~│~~~~~│~~~~~│ ← electrolyte
               │~~~~~╵~~~~~╵~~~~~│
               └─────────────────┘
~~~

**Core｜先认装置和两极。** 电源正端接阳极，负端接阴极。两根电极各自伸入液面以下的电解质，波纹区域为电解质。

**Core.** The positive terminal connects to the anode and the negative terminal to the cathode. Both electrode tips extend into the shaded electrolyte below the liquid surface.

**Core 自测 / Practice.** 指出 X、Y、Z。Identify the components labelled X, Y and Z.

~~~text
                    DC supply
                    (+)   (−)
                     │     │
                X →  │     │  ← Y
               ┌─────│─────│─────┐
               │~~~~~│~~~~~│~~~~~│ ← Z
               │~~~~~╵~~~~~╵~~~~~│
               └─────────────────┘
~~~

<details class="note">
<summary>参考答案 / Answer</summary>
<p>X 是阳极 (anode)，Y 是阴极 (cathode)，Z 是电解质 (electrolyte)。</p>
</details>

#### 外加电源如何驱动电解 (How an External Power Supply Drives Electrolysis)

外电源提供电能，驱动电极反应。The external supply provides electrical energy to drive the electrode reactions.

#### 电解池的核心组件剖析 (In-Depth Analysis of the Core Components of an Electrolytic Cell)
一个完整的电解池由以下**三个必不可少的组成部分**构成：
A complete electrolytic cell consists of the following **three indispensable components**:
**(a) 电源（Power Supply / DC Source）**
**(b) 电极（Electrodes）**
电极是与电解质接触的导体。在指定条件下，**惰性电极**的材料不作为主要电极反应的反应物，如课内用石墨或铂的例子。石墨阳极在真实实验中可能有副反应，影响气体产物或组成，见附录 B。

Electrodes are conductors in contact with the electrolyte. In the stated conditions, an **inert electrode** is not treated as a reactant in the main electrode reaction; graphite and platinum are the course examples. Graphite may take part in side reactions in practice; see Appendix B.
**两极的定义与命名**：
**Definitions and polarities of the two electrodes**:

| 电极 / Electrode | 电解池极性 / Polarity in an electrolytic cell（Core 4.1.2） |
|---|---|
| 阳极 / Anode | 正极 / Positive (+) |
| 阴极 / Cathode | 负极 / Negative (−) |

**一个重要记忆口诀**：在电解池中，**正极连正极，负极连负极**——电源的正极连接电解池的阳极（正极），电源的负极连接电解池的阴极（负极）。
**An important mnemonic**: In an electrolytic cell, **positive connects to positive, negative connects to negative** — the positive terminal of the power supply connects to the anode (positive) of the electrolytic cell, and the negative terminal of the power supply connects to the cathode (negative).
**(c) 电解质（Electrolyte）**
电解质是能够传导离子电流并发生电解的熔体或溶液。例如稀硫酸提供可移动离子，水也参与电极反应。
The electrolyte is the molten or aqueous substance that conducts through mobile ions and undergoes electrolysis. In dilute sulfuric acid the acid supplies mobile ions and water participates in the electrode reactions.

熔融态 vs 水溶液态的电解质区别：
Differences between molten state and aqueous state electrolytes:

| 状态 | 离子来源 | 特点 |
|------|---------|------|
| **熔融态 (Molten)** | 如纯熔融 PbBr₂ 的阳、阴离子 | 没有水引入竞争物种；不表示所有熔体都不含 OH⁻ |
| **水溶液态 (Aqueous)** | NaCl 等盐溶解时释放晶格中已有的离子。稀硫酸等酸在水中电离，提供离子 | 水或溶液中的 H⁺、OH⁻ 可参与电极反应，具体取决于溶液 |

**Core｜认产物，再描述现象。** 下表三种指定体系都按石墨或铂作惰性电极处理。**Core.** The three specified systems below use inert electrodes, such as graphite or platinum.

| 电解质 / Electrolyte | 阴极产物与可见现象 / Cathode product and observation | 阳极产物与可见现象 / Anode product and observation |
|---|---|---|
| 熔融 PbBr₂ / Molten PbBr₂ | 铅，热时为液滴，冷却后为**灰色固体** / lead, liquid droplets while hot and a **grey solid** after cooling | 溴，红棕色蒸气 / bromine, red-brown vapour |
| 浓 NaCl 水溶液 / Concentrated aqueous NaCl | 氢气，无色气泡 / hydrogen, colourless bubbles | 氯气，黄绿色气体 / chlorine, yellow-green gas |
| 稀 H₂SO₄ / Dilute H₂SO₄ | 氢气，无色气泡 / hydrogen, colourless bubbles | 氧气，无色气泡 / oxygen, colourless bubbles |

> 描述现象时写可见变化，例如气泡、颜色或固体沉积，并按题设条件和对应评分表核对。

**Core｜电镀。** 待镀物件作阴极，电解液提供镀层金属的阳离子。采用可溶阳极时，阳极是镀层金属。电镀可改善外观或增强耐腐蚀性，具体接线见 §4.1.8。

### 4.1.3 阳极与阴极反应的产物规律与适用条件
*考纲 4.1.3–5（Core）*

先判断电解质是熔融物还是水溶液，再确认电极材料。在本节指定的惰性电极体系中，阴极生成金属或氢气，阳极生成氢以外的非金属。**二元化合物**只由两种元素组成；MgCl₂ 也只含镁、氯两种元素。「二元」不数离子个数。对本课程纯熔融二元化合物的例子，分别由阳离子和阴离子判断产物。

Identify melt or solution, then check the electrodes. In the specified inert-electrode cases, the cathode gives a metal or hydrogen and the anode a non-metal other than hydrogen. A **binary compound** contains two elements; MgCl₂ counts Mg and Cl, not three ions. For the course's pure molten binary examples, predict the products separately from the cation and anion.

**Core 自测 / Practice.** 两种电解质均使用惰性电极。填完四个产物格。Fill all four product cells for electrolysis with inert electrodes. [2026 0620/21 Q12](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s26_qp_21.pdf#page=4)

| 电解质 / Electrolyte | 阴极产物 / Cathode product | 阳极产物 / Anode product |
|---|---|---|
| 浓 NaCl 水溶液 / Concentrated aqueous NaCl | … | … |
| 稀硫酸 / Dilute sulfuric acid | … | … |

<details class="note">
<summary>参考答案 / Answer</summary>
<p>两种溶液在阴极都生成 H₂。浓 NaCl 溶液在阳极生成 Cl₂，稀硫酸在阳极生成 O₂。先认共同的阴极产物，再按阳极产物区分选项。</p>
<p>Both cathodes give hydrogen. Concentrated aqueous NaCl gives chlorine at the anode, and dilute sulfuric acid gives oxygen there. Use the two different anode products to distinguish the options with hydrogen at both cathodes.</p>
</details>

### 4.1.4 熔融态电解——最简情况的理论分析
*考纲 4.1.3(a)、4.1.5（Core）*

#### 为什么熔融态最简单？ (Why is the Molten State the Simplest?)
纯熔融 PbBr₂、MgCl₂ 等例子各有一种阳离子与一种阴离子，没有水带来的竞争。这个结论不适用于所有熔体：混盐可有多种离子，熔融氢氧化物可自带 OH⁻。

Pure melts such as PbBr₂ and MgCl₂ have one kind of cation and one kind of anion, without competition from water. Mixed melts can contain several ion types, and molten hydroxides can supply their own OH⁻.

**Core 自测 / Practice.** MgCl₂ 和 KNO₃ 中哪一种是二元化合物？用惰性电极电解熔融 MgCl₂，两极分别生成什么？Which is binary? Identify both products of molten MgCl₂ electrolysis with inert electrodes.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>MgCl₂ 只有 Mg、Cl 两种元素，KNO₃ 有 K、N、O 三种。熔融 MgCl₂ 电解时，阴极生成镁，阳极生成氯气。MgCl₂ has two element types. It gives magnesium at the cathode and chlorine at the anode.</p>
</details>

#### 熔融态电解的深层原理 (Deep Principles of Molten Electrolysis)
固态离子晶格中的离子占据固定位置。熔化后晶格瓦解，离子可在液体中移动并传递电荷。熔融 PbCl₂ 导电题的得分点是「可移动的离子」。
Ions are held in fixed positions in a solid ionic lattice. Melting allows the ions to move and carry charge. “Mobile ions” is the marking point for molten PbCl₂. [Topic 2 离子化合物的导电性 / Ionic conductivity](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE2_cn.md#245-离子化合物性质的物理化学解释-physicochemical-explanation-of-ionic-compound-properties) · [2023 0620/42 Q4(b)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w23_ms_42.pdf#page=8)

**Core 自测｜熔融 ZnO。** 用惰性电极，选出两极产物。先读阳极一列。Use inert electrodes and choose the products, reading the anode column first. [2025 0620/22 Q10](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s25_qp_22.pdf#page=4)

| 选项 / Option | 阳极 / Anode | 阴极 / Cathode |
|---|---|---|
| A | 锌 / zinc | 氧气 / oxygen |
| B | 氢气 / hydrogen | 氧气 / oxygen |
| C | 氧气 / oxygen | 锌 / zinc |
| D | 氧气 / oxygen | 氢气 / hydrogen |

<details class="note">
<summary>参考答案 / Answer</summary>
<p>A 把正确产物的电极位置对调。B 凭空引入氢气，并把氧气放在阴极。C 正确，氧化物离子在阳极失电子生成氧气，锌离子在阴极得电子生成锌。D 的阳极正确，阴极误套了水溶液析氢规则。</p>
<p>A swaps the correct products. B introduces hydrogen without a source and puts oxygen at the cathode. C correctly places oxygen at the anode and zinc at the cathode. D applies the aqueous hydrogen rule at the cathode.</p>
</details>

### 4.1.5 水溶液态电解——竞争反应的深层原理
*考纲 4.1.3(b)（Core）*

> **范围提示（Core）：** Core 4.1.3 只要求判断浓 NaCl 水溶液和稀 H₂SO₄（惰性电极）的产物。本节把「比氢活泼／不活泼金属离子」写成通用判断，是为帮助理解 Supplement 4.1.9–4.1.10 的拓展解释，不属 Core 独立考点。

**作题流程。** 判断熔融或水溶液 → 看电极材料 → 分别列两极可反应的物种 → 按浓度和金属相对氢的活泼性判断 → 检查方程式和现象。金属反应性序列见 Topic 9 §9.4。


#### 为什么水溶液更复杂？ (Why is Aqueous Electrolysis More Complex?)
NaCl 等盐溶于水时释放固态晶格中已有的离子。硫酸等酸通过在水中电离来提供离子。水自身也有极少量的电离，可用下式表示。
A salt such as NaCl dissolves and releases the ions in its solid lattice. An acid such as sulfuric acid provides ions by ionising in water. Water itself also ionises very slightly in the syllabus representation.
$$\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq)$$
水可以直接在电极上反应。酸性溶液中的 H⁺ 和碱性溶液中的 OH⁻ 也能分别参与电极反应。
Water can react directly at electrodes. H⁺ in acidic solution and OH⁻ in alkaline solution can also take part in the electrode reactions.

#### 阴极放电顺序的原理 (The Principle of Cathode Discharge Order)
离子在电极上**得到或失去电子**时发生放电。迁移是离子在电解质中的移动。

An ion is discharged when it **gains or loses electrons at an electrode**. Migration is the movement of ions through the electrolyte.

在本课程指定的水溶液体系中，用金属相对氢的活泼性判断阴极产物。
For the aqueous systems in this course, use the metal’s position relative to hydrogen to predict the cathode product.

- 按课程模型，铜、银等比氢不活泼的金属，其离子可在阴极还原并析出金属。
- 若水溶液中的金属离子对应钠、钾、钙、镁等比氢活泼的金属，阴极通常生成氢气，金属离子仍留在溶液中。
- In the course model, ions of metals less reactive than hydrogen, such as copper or silver, can be reduced to the metal at the cathode.
- When the aqueous solution contains ions of a metal more reactive than hydrogen, such as sodium, potassium, calcium or magnesium, hydrogen is typically formed and the metal ions remain in solution.

#### 阳极放电顺序的原理 (The Principle of Anode Discharge Order)
在本课程指定的惰性阳极体系中，卤离子可被氧化成卤素，也可由水或 OH⁻ 参与产氧，具体取决于电解质及条件。按课程模型，浓 NaCl 溶液产氯。

For the stated aqueous cases with inert electrodes, a halide may be oxidised to a halogen, or oxygen may form from water or OH⁻. The product depends on the electrolyte and conditions. In the syllabus model concentrated NaCl gives chlorine.


#### 同一种盐的两种条件

两组均用惰性电极。先判断形态，再判断两极产物。

| NaCl 的形态 | 阴极 | 阳极 |
|---|---|---|
| 熔融 | Na | Cl₂ |
| 浓水溶液 | H₂ | Cl₂ |

常用课程例中，Na、K、Mg 比氢活泼，Cu、Ag 比氢不活泼。NaCl 从熔融变成水溶液后，水可以在阴极还原，产物变为 H₂。

**真题锚点 / Exam anchors.** [2026 0620/42 Q3(d)(i)(ii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_m26_qp_42.pdf#page=7) 问惰性非金属、金属电极（MS：graphite、platinum）及熔融、稀、浓 NaCl 的阴极产物（MS：sodium、hydrogen、hydrogen）。

### 4.1.6 典型电解体系的理论深度解析
*考纲 4.1.3（Core）*

#### 熔融 PbBr₂ 电解的理论分析 (Molten PbBr₂ Electrolysis)
**电解质**：纯熔融 $\text{PbBr}_2$
**Electrolyte**: pure molten $\text{PbBr}_2$
**存在的离子**：$\text{Pb}^{2+}$（阳离子）和 $\text{Br}^-$（阴离子）
**Ions present**: $\text{Pb}^{2+}$ (cation) and $\text{Br}^-$ (anion)
**观察。** 电解温度高于铅的熔点时，阴极生成液态铅，冷却后可见灰色固体。根据题目所指的温度或观察时点描述物态。

**Observation.** Above lead's melting point, liquid lead forms at the cathode. After cooling, it can be seen as a grey solid. Use the temperature or observation point given in the question to describe its state.
> 熔融氯化铅一题要求同时写出「灰色」和「固体」，shiny 可选。For molten lead(II) chloride, both “grey” and “solid” are required. “Shiny” is optional. [2023 0620/42 Q4(b)(iv)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w23_ms_42.pdf#page=8)

**观察现象**：阳极产生**红棕色有毒气体**（溴蒸气）。
**Observation**: a red-brown toxic gas (bromine vapour) is produced at the anode.
**总反应方程**：
**Overall equation**:
$$\text{PbBr}_2(l) \xrightarrow{\text{electrolysis}} \text{Pb}(l) + \text{Br}_2(g)$$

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
**观察现象**：阴极产生**无色气泡**（氢气）。
**Observation**: colourless bubbles (hydrogen) at the cathode.
**阳极竞争**：$\text{Cl}^-$ vs $\text{OH}^-$
**Anode competition**: $\text{Cl}^-$ vs $\text{OH}^-$
在题设的浓盐水和惰性电极条件下，氯离子在阳极氧化。
In the course model for concentrated brine with inert electrodes, chloride is oxidised at the anode.
**现象与检验。** 阳极产生黄绿色的氯气。考纲检验为 damp litmus paper（湿润石蕊试纸）；评分观察写 bleached / goes white（被漂白 / 变白）。2023 年熔融 PbCl₂ 题分别给石蕊试纸和漂白现象各一分。
**Observation and test.** Chlorine is a yellow-green gas. The syllabus test is damp litmus paper; the mark-scheme observation is bleached / goes white. The 2023 molten PbCl₂ item has separate marks for litmus paper and bleaching. [Topic 12 气体检验 / Gas tests](https://github.com/LG-leo/IGCSE-chemistry-note/blob/main/supplement/IG_CHEM_CAIE12_cn.md#1255-气体鉴定的化学原理-chemical-principles-of-gas-identification) · [2023 0620/42 Q4(b)(iii)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w23_ms_42.pdf#page=8)

**剩余溶液。** 阴极还原水时生成 OH⁻，Na⁺ 留在溶液中。保持两极产物分隔，可收集氢氧化钠溶液。
**Remaining solution.** Water reduction produces OH⁻ at the cathode and Na⁺ stays dissolved. With the products kept separate, sodium hydroxide solution can be collected.

$$2\text{Cl}^-(aq) + 2\text{H}_2\text{O}(l) \rightarrow \text{H}_2(g) + \text{Cl}_2(g) + 2\text{OH}^-(aq)$$

**两极产物分隔时的总反应 / Overall equation with the products kept separate**

$$2\text{NaCl}(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} \text{H}_2(g) + \text{Cl}_2(g) + 2\text{NaOH}(aq)$$

#### 稀 H₂SO₄ 水溶液电解的理论分析 (Dilute H₂SO₄ Solution Electrolysis)
**电解质**：稀 $\text{H}_2\text{SO}_4(aq)$
**Electrolyte**: dilute $\text{H}_2\text{SO}_4(aq)$

**溶液中的物种。** H⁺ 主要由硫酸提供。溶液中有硫酸根，酸性条件下游离 OH⁻ 的浓度很低，水直接参与阳极反应。
**Species in solution.** The acid supplies most of the H⁺. Sulfate ions are present, free OH⁻ is at a very low concentration, and water reacts directly at the anode.

**可见现象／Observation.** 两极均有无色气泡。氢气与氧气的身份按气体检验区分。Colourless bubbles appear at both electrodes; use the separate gas tests to identify them.

**总反应**：
**Overall equation**:
$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$
稀硫酸提供可移动离子。硫酸没有净消耗，水发生净分解。

Dilute sulfuric acid provides mobile ions. Sulfuric acid is not consumed overall; water undergoes net decomposition.

**真题锚点 / Exam anchor.** [2025 0620/42 Q4(a)(vi)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w25_qp_42.pdf#page=8) 只问稀硫酸（惰性电极）的两种气态产物（MS：hydrogen、oxygen），未分电极、不问现象。

**Core 自测 / Practice｜三个指定体系的产物与现象。** 均用惰性电极。填表：两极产物与最显著的可见现象。

| 电解质 / Electrolyte | 阴极产物 / Cathode product | 阳极产物 / Anode product | 可见现象 / Visible change |
|---|---|---|---|
| 熔融 PbBr₂ / Molten PbBr₂ | … | … | … |
| 浓 NaCl 水溶液 / Concentrated aqueous NaCl | … | … | … |
| 稀 H₂SO₄ / Dilute H₂SO₄ | … | … | … |

<details class="note">
<summary>参考答案 / Answer</summary>
<p>熔融 PbBr₂：阴极铅（液态，冷却后灰色固体），阳极溴；阳极产生红棕色有毒气体。浓 NaCl 水溶液：阴极氢气，阳极氯气；两极均有气泡，阳极黄绿色气体能使湿润石蕊试纸漂白。稀 H₂SO₄：阴极氢气，阳极氧气；两极均产生无色气泡。</p>
<p>Molten PbBr₂: lead at the cathode (liquid, grey solid after cooling), bromine at the anode; red-brown toxic gas at the anode. Concentrated aqueous NaCl: hydrogen at the cathode, chlorine at the anode; bubbles at both, yellow-green gas at the anode bleaches damp litmus paper. Dilute H₂SO₄: hydrogen at the cathode, oxygen at the anode; colourless bubbles at both electrodes.</p>
</details>

### 4.1.8 电镀（Electroplating）的完整理论
*考纲 4.1.6、4.1.7（Core）*

#### 电镀的目的与原理 (The Purpose and Principle of Electroplating)
**电镀 (Electroplating)** 是利用电解在一种金属物体表面镀上一层**另一种金属薄层**的工艺。
**Electroplating** is a process that uses electrolysis to coat the surface of one metal object with a **thin layer of another metal**.
**目的**：
1. **改善外观**（如镀金、镀银，使其更美观）
2. **提高抗腐蚀性**（如镀铬、镀锌，保护基底金属不被氧化）
**Purposes**:
1. **Improve appearance** (e.g. gold- or silver-plating for decoration)
2. **Improve corrosion resistance** (e.g. chromium- or zinc-plating to protect the base metal from oxidation)

#### 电镀池的构造 (The Construction of an Electroplating Cell)

**Core 镀铜示例（可溶阳极）。** 待镀物体接负端作阴极，铜片接正端作阳极，电解液用硫酸铜水溶液。试题 2022 年 0620/43 Q5(b) 还分别为铜阳极、作阴极的待镀勺和正确命名的铜盐溶液给分。
**Core copper-plating example.** In this soluble-anode setup the object is the cathode, copper is the anode, and aqueous copper(II) sulfate supplies Cu²⁺. The exam item gives separate marks for the copper anode, the spoon cathode and a solution of a named copper salt. [2022 0620/43 Q5(b) 评分细则 / Mark scheme](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s22_ms_43.pdf#page=9)（库外 ◻ / outside this bank ◻）

此装置的可溶铜阳极是活性电极，随着镀层形成而补充 Cu²⁺。
The soluble copper anode in this setup is an active electrode. It replenishes Cu²⁺ as the metal deposits.

| 组件 / Component in a cell with a soluble anode | 材料 / Material | 作用 / Role |
|------|------|------|
| 阴极 / Cathode | **待镀物体 / The object to be plated**（如铁勺、钢制品 / e.g. iron spoon, steel article） | 镀层金属在其表面沉积 / The coating metal deposits on its surface |
| 阳极 / Anode | **镀层金属 / The coating metal**（纯金属，如 Cu 或 Ag / pure metal） | 不断溶解，补充溶液中的金属离子 / Continuously dissolves, replenishing the metal ions in solution |
| 电解质 / Electrolyte | **镀层金属的可溶性盐溶液 / A soluble salt solution of the coating metal** | 提供镀层金属的阳离子 / Supplies the cations of the coating metal |

**Core 自测（真题）｜铜勺镀银选行。** 下图装置用于给铜勺镀银，选出正确的一行（电解液 / 阴极 / 阳极）。[2026 0620/22 Q11](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s26_qp_22.pdf#page=4)
**Practice.** The apparatus shown is used to electroplate a copper spoon with silver. Which row is correct?

~~~text
              DC supply
                X     Y
                │     │
          ┌─────│─────│──────┐
          │~~~~~│~~~~~│~~~~~~│
          │~~~~~╵~~~~(_)~~~~~│ ← electrolyte
          └──────────────────┘
                     spoon
~~~

| 选项 / Option | 电解液 / Electrolyte | 阴极 / Cathode | 阳极 / Anode |
|---|---|---|---|
| A | 硝酸银水溶液 / aqueous silver nitrate | 铜勺 / copper spoon | 银 / silver |
| B | 氯化铜(II)水溶液 / aqueous copper(II) chloride | 铜勺 / copper spoon | 银 / silver |
| C | 硝酸银水溶液 / aqueous silver nitrate | 银 / silver | 铜勺 / copper spoon |
| D | 硝酸铜(II)水溶液 / aqueous copper(II) nitrate | 银 / silver | 铜勺 / copper spoon |

<details class="note">
<summary>参考答案 / Answer</summary>
<p>A。电解液用硝酸银水溶液提供 Ag⁺，铜勺作阴极，银作阳极。</p>
<p>A. Aqueous silver nitrate supplies Ag⁺, the copper spoon is the cathode and silver is the anode.</p>
</details>

## 4.2 氢氧燃料电池 (Hydrogen-Oxygen Fuel Cell)

---

### 4.2.1 燃料电池的根本原理——从化学能到电能的直接转化
*考纲 4.2.1（Core）*

**Core。** 氢氧燃料电池用氢气和氧气发电，水是唯一的化学产物。**Core.** A hydrogen–oxygen fuel cell uses hydrogen and oxygen to generate electricity. Water is the only chemical product.

**Core 自测 / Practice.** 写出两种反应物、可利用的输出和唯一化学产物。Name the two reactants, the useful output and the only chemical product.

<details class="note">
<summary>参考答案 / Answer</summary>
<p>反应物是氢气和氧气，输出电能，唯一的化学产物是水。Hydrogen and oxygen react to supply electricity, with water as the only chemical product.</p>
</details>

**真题锚点 / Exam anchor.** [2024 0620/41 Q5(a)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_w24_qp_41.pdf#page=10) 问与氢在燃料电池中结合的物质的名称（MS：oxygen）。

#### 氢氧燃料电池的总体反应 (The Overall Reaction of a Hydrogen-Oxygen Fuel Cell)

**Core 自测（4.2.1 和 3.1.4）。** 先写两种反应物和产物的化学式，再配平方程式。
**Practice.** Give the two reactant formulae and the product formula, then balance the symbol equation. [2023 0620/41 Q5(c)(i)](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s23_qp_41.pdf#page=9)（库外 ◻ / outside this bank ◻）

<details class="note">
<summary>参考答案与给分 / Answer and marks</summary>
<p>写对 H₂、O₂ 和 H₂O 得一分，配平为 2H₂ + O₂ → 2H₂O 得一分。此题评分细则不写状态符号。</p>
<p>One mark for the three formulae and one for the balanced equation. The mark scheme gives it without state symbols.</p>
</details>

**液态水例 / Liquid-water example.** 产物为液态水时，带状态符号的方程式如下。When the product is liquid water, the equation with state symbols is shown here.

$$\boxed{2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(l)}$$

题目要求状态符号时，按题设判断水的状态。Use the state of water specified by the question when state symbols are required.

#### 水电解与氢氧燃料电池的总反应 (Water Electrolysis and the Fuel-Cell Overall Reaction)

水电解与氢氧燃料电池的总反应方向相反。水电解需要输入电能，燃料电池输出电能并向环境散热，唯一的化学产物是水。
The net chemical reactions run in opposite directions. Water electrolysis takes electrical energy in. The fuel cell delivers electricity, transfers heat to the surroundings and gives water as its only chemical product.

$$\text{电解池 / Electrolytic cell: } \text{电能 / Electrical Energy} \rightarrow \text{化学能 / Chemical Energy}$$

$$\text{燃料电池 / Fuel cell: } \text{化学能 / Chemical Energy} \rightarrow \text{电能 / Electrical Output} + \text{向环境散热 / Heat to surroundings}$$

$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$

### 4.2.4 电解与电化学的本章速查
*考纲 章末总结，无条款*

电解和燃料电池是电化学的一体两面，统一于**电子在电极界面转移**这一根本过程：

$$\boxed{\text{电化学要点} \rightarrow \text{电极和反应物种之间转移电子}}$$

#### 按考纲分层的速查

1. **Core：电解**是用电流分解熔融或水溶液中的离子化合物；先辨电极和电解质，记指定体系的产物和现象。
2. **Core：氢氧燃料电池**用氢和氧发电，水是唯一化学产物；其总反应与水电解方向相反。

#### 电化学的能量转化统一框架

$$
\begin{aligned}
\text{电解池 (Electrolytic Cell)} &: \quad \text{电能} \rightarrow \text{化学能} \\
\text{燃料电池 (Fuel Cell)} &: \quad \text{化学能} \rightarrow \text{电能} + \text{向环境散热} \\
\text{电镀池 (Electroplating Cell)} &: \quad \text{电能} + \text{阳极金属} \xrightarrow{\text{沉积}} \text{阴极镀层}
\end{aligned}
$$

电镀是电解的一个应用；电解与燃料电池都涉及电极和反应物种间的电子转移。这个对照是理解模型，不是说它们的装置可无损互换。

## Paper 2 / Paper 4 题型对照（Core 题型）

> 本表只列 Core 题型（Core 4.1.1–4.1.7、4.2.1）。Supplement 题型（电荷传递三部分、CuSO₄ 的惰性电极与铜电极对比、稀/浓卤化物水溶液预测、半方程式、燃料电池与汽油机比较）见完整版 `supplement/IG_CHEM_CAIE4_cn.md` 的题型表。

| Paper 2（选择题） | Paper 4（结构题） |
| --- | --- |
| 识别电解定义、阳极/阴极与电解质（Core 4.1.1–4.1.2）：本库 P2 仅 s24/21 Q14 概念判断（MS C「离子化合物被分解」），无完整定义/标电极题 | 补全电解定义（ionic compound、molten 或 aqueous、decomposition）（Core 4.1.1）：s25/42 Q3(a)、w24/43 Q2(a)、s24/41 与 s24/43 Q3(c)(i) |
| 预测熔融二元化合物的两极产物（Core 4.1.5）：s25/22 Q10 熔融 ZnO（MS C）、w24/22 Q13 熔融 NaCl（MS D） | 写出熔融 PbBr₂ 等熔融二元化合物的产物，并按题设温度或观察时点描述铅的物态（Core 4.1.3、4.1.5）：本库 P4 相近 s24/43 Q1(b) 问熔融 PbBr₂ 制铅的 process 名（MS：electrolysis）；w23/42 Q4(b) 为 PbCl₂ 变体，阴极现象 MS「(shiny) grey AND solid」，其阳极半方程属 Supplement 4.1.11 |
| 比较惰性电极下浓 NaCl 水溶液和稀 H₂SO₄ 的两极产物（Core 4.1.3）。[2026 0620/21 Q12](https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/0620_s26_qp_21.pdf#page=4)（MS B） | 逐极写出浓 NaCl 水溶液和稀 H₂SO₄ 用惰性电极电解的产物（Core 4.1.3）：浓 NaCl 见 s26/41 Q5(a)(vi)（MS：阳极 Cl₂、阴极 H₂）、m26/42 Q3(d)(ii)；稀 H₂SO₄ 见 w25/42 Q4(a)(vi)（MS：H₂ 与 O₂，未分电极）。本库 P4 只问产物、无现象题 |
| 判断两极产物类别：阴极生成金属或氢气，阳极生成氢以外的非金属（Core 4.1.4）：本库 P2 未见单独概念题，相关判断散见熔融 NaCl／ZnO、浓 NaCl、稀 H₂SO₄ 题；选择惰性电极材料（石墨、铂）本库 P2 未见直接题 | 识别惰性电极材料与两极产物类别（Core 4.1.2–4.1.4）：m26/42 Q3(d)(i) 要求写惰性非金属和金属电极（MS：graphite、platinum） |
| 选出电镀目的、镀层金属和待镀物的电极位置（Core 4.1.6–4.1.7）：电镀目的本库 P2 未见；电极位置有 s26/22 Q11（MS A：硝酸银水溶液 / 铜勺 / 银）与 s24/21 Q13（金属物件镀铜，MS D） | 写出电镀装置：待镀物作阴极、镀层金属作阳极、电解液含镀层金属离子（Core 4.1.7）。本库 17 套 P4 电镀题零命中；库外 2022 0620/43 Q5(b) ◻ 仅供参考 |
| 识别氢氧燃料电池的反应物（H₂、O₂）、唯一化学产物（水）和能量输出（电能）（Core 4.2.1）：s25/22 Q12（MS C）、s26/21 Q14（MS A） | 写出氢气和氧气生成水的总反应，并说明唯一化学产物是水（Core 4.2.1，配合 3.1.4）：本库 P4 未要求写该总反应（库外 2023 0620/41 Q5(c)(i) ◻）；w24/41 Q5(a)(i) 问与氢结合的 substance（MS：oxygen） |

> 表中「本库」指库内 25 套真题（6 套 P2、1 套 P3、17 套 P4、1 套 P6）；「未见」仅表示该库未检出，不代表历年从未考过或今后不考。

**Paper 1 / Paper 3（Core）题型指引。** 本库未收 Paper 1，Paper 3 仅 1 套，未据此核验 Topic 4 题型。Core 卷只考 4.1.1–4.1.7 与 4.2.1：电解定义与电极判断；熔融 PbBr₂ 和熔融二元化合物的产物；浓 NaCl 水溶液与稀 H₂SO₄ 的产物；阴极生成金属或氢气、阳极生成氢以外非金属的规律；电镀目的与装置；氢氧燃料电池的反应物、产物与能量输出。电荷传递三部分、CuSO₄ 体系、稀/浓卤化物对比、半方程式、燃料电池与汽油机比较均属 Supplement。

---


---

## 附：电化学关键实验操作指南

### A. 电解硫酸铜溶液实验（Supplement 拓展）
*考纲 Supplement 4.1.9 + AO3 实验操作（Core 不要求）*

**Supplement 拓展（Core 不要求）｜实验目的与范围。** 本实验使用 CuSO₄ 水溶液，属 Supplement 4.1.9 的体系；Core 4.1.3 只指定熔融 PbBr₂、浓 NaCl 水溶液和稀 H₂SO₄。完整版对应内容见 `supplement/IG_CHEM_CAIE4_cn.md` 附录 A。用教师批准的烧杯、石墨电极、CuSO₄ 水溶液和直流装置观察这一指定体系；它不能独立验证所有放电规律。若只用这些器材，只记录可见现象。若要鉴定气体，需另备教师批准的独立采样装置（集气口只对准阳极，上方为单独样品容器）。样品检验不在接通电源的主装置旁进行。

| 记录项目 | 可写的现象 | 解释或判别 |
|---|---|---|
| 阴极与溶液 | 阴极出现粉红色固体，溶液体积近似不变时蓝色可逐渐变浅 | Cu²⁺ 被还原，溶液中的 Cu²⁺ 减少 |
| 阳极 | 可见气泡 | 这是观察，不单凭气泡鉴定气体 |
| 单独的阳极样品（有批准装置时） | 带火星木条复燃 | 样品含氧气 |

对照完整版 §4.1.7 的铜电极实验：在对照实验中更换阳极，检验的是另一个问题，与只观察单一装置不同。Compare with the copper electrode case in §4.1.7 of the full edition: changing the anode in a comparison tests a different question from observing just one arrangement.

### B. 电解水的实验（稀硫酸）
*考纲 无独立条款：实验操作拓展（AO3）*

**AO3｜三项任务分开。** 依教师批准的水电解装置，先记录两极气泡，再分别鉴别气体；若要测体积比，还需独立、有刻度的量测支路，例如合适的 Hofmann 电解器。普通倒扣试管可作定性观察，不能替代刻度。读体积须使两侧气体温压可比，并比较同一收集时段。不要用气体体积比猜气体身份。

| 项目 | 实验题应记录什么 |
|---|---|
| 观察 | 阴、阳极各有无色气泡；不以颜色或气泡声作鉴定 |
| 鉴别 | 仅比较教师指导下分别测试的独立小样：阴极样品遇点燃木条有爆鸣声；阳极样品使带火星木条复燃 |
| 定量 | 用两个独立的有刻度支路记录气体体积和单位；同温同压比较，与理论值核对 |

**体积比 2:1 的解释**：水分子式为 $\text{H}_2\text{O}$，每 2 个水分子电解生成 2 个 $\text{H}_2$ 分子和 1 个 $\text{O}_2$ 分子：

$$2\text{H}_2\text{O}(l) \rightarrow 2\text{H}_2(g) + \text{O}_2(g)$$

**常见误差来源**：
- 气体溶解、漏气、温压差异或读数误差都可能改变比值。若氧气相对损失较多，H₂:O₂ 的实测比值会偏大，不能由一次比值断言唯一原因。
- 石墨阳极可能有副反应，改变气样组成；这不同于课程的主要产物预测。
- **不要把 NaCl 当成这项水电解实验的电解质替换品。** 氯化物会改变阳极体系；浓、稀盐溶液的纸面对照见 §4.1.5。

**自测｜观察、鉴别和误差各回答什么？** 电解稀硫酸时，分别在阴极和阳极收集到 23.6 cm³、11.0 cm³ 的无色气体。写出鉴别两种气体的现象。计算实测体积比，并给出实测比值可能偏离 2:1 的一个原因。

<details class="note">
<summary>参考答案</summary>
<p>阴极气体遇点燃的木条有爆鸣声，是氢气。阳极气体使带火星的木条复燃，是氧气。实测 H₂:O₂ ≈ 2.15:1。若氧气溶解造成的相对损失大于氢气，实测比值就会偏大。</p>
</details>

**AO3 纸面题｜气体体积读数 / Gas volume readings**

1. 集气管起初有 2.0 cm³ 空气，最后读数为 14.0 cm³。两次读数的温度、压力相同，期间没有气体损失。分别用末读数和体积增量来估计收集的产物气体，并说明集气管内有什么。Compare the final reading with the increase in volume. What does the collector now contain?
2. 下图中两个气室各自密闭，下面的液体相通，H₂ 一侧液面较低。达到平衡后哪一侧气压更高？比较体积时需统一什么条件？Two separate sealed gas spaces sit above a connected liquid. Which gas has the higher pressure? Under what conditions can you compare the gas volumes?
3. H₂ 和 O₂ 预计有 24.0、12.0 cm³，同温同压下实测为 20.0、10.0 cm³。比较预测和实测的比值。绝对体积反映了什么？Compare the predicted and measured ratios and interpret the absolute volumes.

~~~text
    H₂ (sealed)         O₂ (sealed)
   ┌──────────┐        ┌──────────┐
   │   gas    │        │   gas    │
   │          │        ├──────────┤ ← higher surface
   ├──────────┤        │~~~~~~~~~~│
   │~~~~~~~~~~└────────┘~~~~~~~~~~│
   │~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~│
   └──────────────────────────────┘
       lower H₂ surface
~~~

<details class="note">
<summary>参考答案 / Answers</summary>
<p>1. 14.0 cm³ 的末读数高估了本次收集的产物气体 2.0 cm³，体积增量为 12.0 cm³。集气管内仍有起初的空气。The 12.0 cm³ increase is the volume of product gas collected. The sample contains the product gas and the initial air.</p>
<p>2. 连通液体的同一深度处压力相同。从较低的 H₂ 液面到这一深度，液柱较短，故 H₂ 气压更高。比较两种气体的体积时须用相同温度和压力，或先换算到同一条件。The shorter liquid column below the H₂ interface means the H₂ pressure is higher. Compare volumes at equal temperature and pressure or convert to common conditions.</p>
<p>3. 两个体积比都是 2:1，但 20.0 ÷ 24.0 = 10.0 ÷ 12.0 = 5/6。两种气体均少了相同的比例，所以等比例损失也可以得到 2:1。Both volumes are low by the same fraction, preserving the ratio.</p>
</details>

### C. 电解熔融 $\text{PbBr}_2$ 实验（演示实验）
*考纲 无独立条款：实验操作拓展（AO3）*

**仅供教师演示 / Teacher demonstration only.** 演示涉及含铅化合物、高温熔体和有毒溴蒸气，须在配有通风橱的学校实验室进行。


**实验目的。** 观察熔融溴化铅导电和分解的证据。电路中有电流表明熔体导电，两极产物为分解提供证据。熔融盐模型用可移动的离子解释熔体中的电荷传递。
**Aim.** Observe evidence of electrical conduction and decomposition. A current and the electrode products provide that evidence. Mobile ions in the molten-salt model explain charge transfer through the liquid.

**装置。** 坩埚、加热器、两根石墨电极、直流电源、电流表或电流指示器、导线、$\text{PbBr}_2$ 固体。
**Apparatus.** Crucible, heater, two graphite electrodes, DC supply, ammeter or current indicator, wires and solid $\text{PbBr}_2$.

**操作要点**：
1. 将 $\text{PbBr}_2$ 固体放入坩埚中加热至熔化（熔点约 373°C）
2. 将石墨电极插入熔融 $\text{PbBr}_2$ 中，接通直流电源
3. 阴极（负极）：生成铅。电解温度高于铅的熔点时可见液态铅，冷却后可见灰色固体。
4. 阳极（正极）：产生**红棕色气体**（溴蒸气，有毒！——必须在通风橱中操作）

$$ \text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l) \quad \text{(阴极)} $$
$$ 2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^- \quad \text{(阳极)} $$

**仅供教师演示 / Teacher demonstration only.** 由教师在通风橱内处理含铅化合物和高温器材。

---
---
