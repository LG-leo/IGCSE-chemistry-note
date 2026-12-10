# Topic 4: Electrochemistry — 深度原理扩展

---

## 4.1 电解（Electrolysis）

---

### 4.1.1 电解的本质定义与底层原理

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

#### 电解与非自发电化学反应的根本区别 (The Fundamental Difference Between Electrolysis and Non-Spontaneous Chemical Reactions)

For a non-spontaneous electrochemical reaction, this means that without external energy input the reaction **will not occur**. Electrolysis works precisely by injecting **electrical energy** to overcome this thermodynamic barrier, forcing the reaction to proceed in the "unnatural" direction.

Understood from an energy perspective:

$$\text{Electric Energy Input} \xrightarrow{\text{converts to}} \text{Chemical Energy (stored in products)}$$

This is why electrolysis is a process that **converts electrical energy into chemical energy**.

#### 电解池的核心组件剖析 (In-Depth Analysis of the Core Components of an Electrolytic Cell)
一个完整的电解池由以下**三个必不可少的组成部分**构成：
A complete electrolytic cell consists of the following **three indispensable components**:
**(a) 电源（Power Supply / DC Source）**
电源提供**直流电 (Direct Current, DC)**。这是至关重要的——交流电会使电极极性周期性反转，无法实现稳定的电解。
The power supply provides **Direct Current (DC)**. This is critically important — alternating current (AC) would reverse the polarity of the electrodes periodically, making stable electrolysis impossible.
电源的作用是在两个电极之间建立**电势差 (Potential Difference)**，单位为伏特 (V)。这个电势差必须**足够大以驱动**电解反应，否则电解无法进行。
The power supply establishes a **potential difference** between the two electrodes, measured in volts (V). This potential difference must be **large enough to drive** the electrolysis reaction; otherwise, electrolysis cannot proceed.
**(b) 电极（Electrodes）**
电极是浸入电解质中的**导体**，通常为**石墨（碳）**或**铂**——两者均为**惰性电极（Inert Electrodes）**，即它们本身不参与化学反应，仅提供电子转移的界面。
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
电解质是熔融或水溶液状态的**离子化合物**，它提供了在电解池内部传导电荷的**离子流**。
The electrolyte is an **ionic compound** in a molten or aqueous state, providing the **ionic flow** that conducts charge inside the electrolytic cell.
电解质的核心功能：
The core function of the electrolyte:
$$\text{Electrolyte (molten or aqueous)} \xrightarrow{\text{dissociates into}} \text{Cations (positive ions)} + \text{Anions (negative ions)}$$
熔融态 vs 水溶液态的电解质区别：
Differences between molten state and aqueous state electrolytes:

| 状态 | 离子来源 | 特点 |
|------|---------|------|
| **熔融态 (Molten)** | 纯离子化合物受热熔化 | 仅有该化合物的离子存在，无 $\text{H}^+$ 和 $\text{OH}^-$ |
| **水溶液态 (Aqueous)** | 离子化合物溶解于水 | 水的自电离也会产生少量 $\text{H}^+$ 和 $\text{OH}^-$，形成竞争 |

| State | Source of Ions | Characteristics |
|-------|---------------|-----------------|
| **Molten** | Pure ionic compound heated until melted | Only the ions of that compound are present; no $\text{H}^+$ and $\text{OH}^-$ |
| **Aqueous** | Ionic compound dissolved in water | Water's self-ionisation also produces trace amounts of $\text{H}^+$ and $\text{OH}^-$, creating competition |

### 4.1.2 电解过程中电荷传递的完整路径

这是理解电解的**核心机制**。电解的电荷传递是一个**闭合的完整回路**，由三个连续的环节组成：

#### 环节一：外电路中的电子流动（金属导体）

$$\text{Anode} \xrightarrow{\text{electrons flow through external circuit}} \text{Cathode}$$

电子在金属导线中从阳极流向阴极（注意：传统电流方向与此相反，是从阴极流向阳极）。电子的流动方向由电源决定——电源将电子"泵"向阴极，并从阳极"抽取"电子。

#### 环节二：电极界面的电子得失（氧化与还原）

这是电解中**化学变化**实际发生的地方。

**在阳极（Anode）——氧化反应**：

阳极表面，阴离子（negative ions）将电子**释放**给阳极。失去电子的过程即为**氧化 (Oxidation)**。

$$\text{Anion} \rightarrow \text{Neutral atom/molecule} + ne^-$$

被释放的电子沿着外电路流向阴极。

**在阴极（Cathode）——还原反应**：

阴极表面，阳离子（positive ions）从阴极**获得**电子。获得电子的过程即为**还原 (Reduction)**。

$$\text{Cation} + ne^- \rightarrow \text{Neutral atom/molecule}$$

#### 环节三：电解质内部的离子迁移

在电解质溶液中，离子进行**定向移动**：

- **阳离子 (Cations, +)**：向**阴极**移动（因为阴极带负电，异性相吸）
- **阴离子 (Anions, -)**：向**阳极**移动（因为阳极带正电）

这一离子迁移形成了电解质内部的**离子电流 (Ionic Current)**，使整个电路闭合。

#### 完整回路的统一描述

$$\boxed{\text{阴离子在 Anode 释放 }e^- \rightarrow \text{电子经外电路流向 Cathode} \rightarrow \text{阳离子在 Cathode 获得 }e^- \rightarrow \text{离子在电解质中迁移} \rightarrow \text{回路闭合}}$$

---

### 4.1.3 阳极与阴极反应的产物规律——普遍性法则

#### 阴极产物规律 (Cathode Product Rules)
在阴极发生还原反应。哪些离子能获得电子取决于**获得电子的难易程度**，即**该离子在反应性序列中的位置（越不活泼的金属阳离子越易得电子）**。
Which ions gain electrons depends on their **position in the Reactivity Series** (less reactive metal cations gain electrons more easily),
**一般规律**：
**General rule**:
$$\text{在阴极} \begin{cases} \text{金属阳离子 (M}^{n+}\text{)} + ne^- \rightarrow \text{M (metal)} \\ \text{或} \\ 2\text{H}^+ + 2e^- \rightarrow \text{H}_2 \end{cases}$$
即：在阴极，要么析出**金属**，要么析出**氢气**。
That is: at the cathode, either a **metal** is deposited or **hydrogen gas** is evolved.

#### 阳极产物规律 (Anode Product Rules)
在阳极发生氧化反应。哪些阴离子能失去电子同样取决于其**失去电子的难易程度**。
Oxidation occurs at the anode. Which anions lose electrons depends on their **tendency to lose electrons**.
**一般规律**：
**General rule**:
$$\text{在阳极} \begin{cases} \text{非金属阴离子} - ne^- \rightarrow \text{非金属单质} \\ \text{或} \\ 4\text{OH}^- - 4e^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2 \end{cases}$$
即：在阳极，要么析出**非金属单质**（如卤素），要么析出**氧气**。
That is: at the anode, either a **non-metal element** (such as a halogen) is evolved or **oxygen gas** is evolved.

### 4.1.4 熔融态电解——最简情况的理论分析

#### 为什么熔融态最简单？ (Why is the Molten State the Simplest?)
当离子化合物以熔融态存在时，电解质中**只有一种阳离子和一种阴离子**，不存在竞争性离子。因此产物预测是**最直接的**：
When an ionic compound exists in the molten state, the electrolyte contains **only one type of cation and one type of anion** — there are no competing ions. Therefore, product prediction is **most straightforward**:
对于二元化合物 $\text{MX}$：
For a binary compound $\text{MX}$:
$$\text{阴极还原: } \text{M}^{n+} + ne^- \rightarrow \text{M}$$
$$\text{阳极氧化: } \text{X}^{m-} \rightarrow \text{X} + me^-$$

#### 熔融态电解的深层原理 (Deep Principles of Molten Electrolysis)
熔融态的离子化合物已不存在晶格结构，离子间的静电吸引力已被热能克服，离子可以**自由移动**，因此接通电源后离子即可定向迁移而导电。
In the molten state, the ionic compound's crystal lattice has been broken down, the electrostatic attraction between ions has been overcome by thermal energy, and the ions can **move freely**, so they can carry charge through the melt once a voltage is applied.

#### 电极反应的本质——半方程（Ionic Half-Equations） (The Nature of Electrode Reactions — Ionic Half-Equations)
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
$$\text{Ox} + ne^- \rightleftharpoons \text{Red}$$
阳极（氧化半方程）：
Anode (oxidation half-equation):
$$\text{Red} \rightleftharpoons \text{Ox} + ne^-$$
这里 Ox 代表氧化态（Oxidised form），Red 代表还原态（Reduced form）。
Here, Ox represents the oxidised form and Red represents the reduced form.

### 4.1.5 水溶液态电解——竞争反应的深层原理

#### 为什么水溶液更复杂？ (Why is Aqueous Electrolysis More Complex?)
当离子化合物溶于水后，电解质中除了该化合物提供的阳离子和阴离子外，还有**来自水自身的离子**：
When an ionic compound dissolves in water, besides the cations and anions provided by the compound itself, the electrolyte also contains **ions from water**:
$$\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq)$$
这意味着在任何水溶液中，永远存在微量的 $\text{H}^+$ 和 $\text{OH}^-$ 离子，它们可以与电解质的离子**竞争**在电极上发生反应。
This means that in any aqueous solution, trace amounts of $\text{H}^+$ and $\text{OH}^-$ ions are always present, and they can **compete** with the electrolyte's ions for reactions at the electrodes.

#### 阴极放电顺序的原理 (The Principle of Cathode Discharge Order)
在阴极，各种阳离子竞争获得电子。**谁更容易获得电子，谁就先放电**。
At the cathode, various cations compete to gain electrons. **Whichever can gain electrons more easily discharges first**.
定性分析可以从**反应性系列 (Reactivity Series)** 推导：
A qualitative analysis can be derived from the **Reactivity Series**:
$$\text{反应性越强的金属，其阳离子越难获得电子}$$
这是因为高度活泼的金属（如 K, Na）原子极易失去电子形成阳离子，其逆过程——阳离子重新获得电子——则相应地**极其困难**。
This is because highly reactive metals (such as K, Na) lose electrons very easily to form cations; the reverse process — the cation regaining electrons — is correspondingly **extremely difficult**.
因此，在阴极放电的顺序为：
Therefore, the discharge order at the cathode is:
$$\boxed{\text{Ag}^+ > \text{Cu}^{2+} > \text{H}^+ > \text{Fe}^{2+} > \text{Zn}^{2+} > \text{Mg}^{2+} > \text{Na}^+ > \text{K}^+}$$
**关键结论**：
**Key conclusions**:
- 如果电解质中含有 $\text{H}^+$（酸性或水中自电离产生），且金属阳离子在反应性系列中**位于 H 以下**（如 $\text{Cu}^{2+}, \text{Ag}^+$），则金属阳离子优先在阴极放电，析出金属。
- 如果金属阳离子在反应性系列中**位于 H 及以上**（如 $\text{Na}^+, \text{Ca}^{2+}, \text{K}^+, \text{Mg}^{2+}, \text{Al}^{3+}$），则 $\text{H}^+$ 优先在阴极放电，析出氢气，而金属阳离子**留在溶液中**。
- If the electrolyte contains $\text{H}^+$ (from acid or water's self-ionisation) and the metal cation lies **below hydrogen** in the reactivity series (e.g. $\text{Cu}^{2+}, \text{Ag}^+$), the metal cation discharges first at the cathode, depositing the metal.
- If the metal cation lies **at or above hydrogen** (e.g. $\text{Na}^+, \text{Ca}^{2+}, \text{K}^+, \text{Mg}^{2+}, \text{Al}^{3+}$), then $\text{H}^+$ discharges first, producing hydrogen gas, while the metal cation **remains in solution**.

#### 阳极放电顺序的原理 (The Principle of Anode Discharge Order)
在阳极，各种阴离子竞争失去电子。**谁更容易失去电子，谁就先放电**。
At the anode, various anions compete to lose electrons. **Whichever can lose electrons more easily discharges first**.
对于含氧阴离子的情况（如 $\text{SO}_4^{2-}, \text{NO}_3^-$），这些离子的结构非常**稳定**，极难被氧化。因此，在水溶液中，$\text{OH}^-$ 离子会比它们先被氧化：
For oxyanions (such as $\text{SO}_4^{2-}, \text{NO}_3^-$), their structures are very **stable** and extremely difficult to oxidise. Therefore, in aqueous solution, $\text{OH}^-$ ions are oxidised before them:
$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$
**阳极放电顺序**：
**Anode discharge order**:
$$\boxed{\text{I}^- > \text{Br}^- > \text{Cl}^- > \text{OH}^- > \text{含氧阴离子 (SO}_4^{2-}, \text{NO}_3^- \text{等)}}$$
**关键结论**：
**Key conclusions**:
- 卤素离子（$\text{Cl}^-, \text{Br}^-, \text{I}^-$）优先于 $\text{OH}^-$ 放电，生成相应的卤素单质。
- 含氧阴离子（$\text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}$ 等）很难放电，因此 $\text{OH}^-$ 优先放电，析出氧气。
- Halide ions ($\text{Cl}^-, \text{Br}^-, \text{I}^-$) discharge before $\text{OH}^-$, producing the corresponding halogen.
- Oxyanions ($\text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}$ etc.) are very difficult to discharge, so $\text{OH}^-$ discharges first, producing oxygen gas.

#### 浓度效应——一个微妙但重要的修正 (The Concentration Effect — A Subtle but Important Correction)
**对于卤素离子的放电，浓度是一个关键变量**。
**For the discharge of halide ions, concentration is a key variable**.
在**高浓度（浓溶液）** 的氯化物中，$\text{Cl}^-$ 的浓度很高，足以使其优先于 $\text{OH}^-$ 放电。
In a **high-concentration (concentrated)** chloride solution, the $\text{Cl}^-$ concentration is high enough to allow it to discharge before $\text{OH}^-$.
但在**低浓度（稀溶液）** 的氯化物中，$\text{OH}^-$ 的浓度与 $\text{Cl}^-$ 相比变得具有竞争力，此时 $\text{OH}^-$ 可能优先放电。
But in a **low-concentration (dilute)** chloride solution, the $\text{OH}^-$ concentration becomes competitive with that of $\text{Cl}^-$, and $\text{OH}^-$ may discharge instead.
这背后的原理是浓度对放电倾向的影响：**浓度越高，该离子越容易参与放电**。放电顺序由反应性序列和离子浓度**共同决定**。
The principle behind this is the effect of concentration on discharge tendency: the higher the ion concentration, the more readily that ion participates in discharge. The discharge order is jointly determined by the reactivity series and the ion concentrations in solution.
> **考点提示**：这正是"电解**浓** NaCl 溶液阳极得 $\text{Cl}_2$，而电解**稀** NaCl 溶液阳极可能得 $\text{O}_2$"的原因——P1/P2 经典陷阱。
> **Exam note**: This is why the electrolysis of **concentrated** NaCl solution gives $\text{Cl}_2$ at the anode, while the electrolysis of **dilute** NaCl solution can give $\text{O}_2$ instead — a classic Paper 1/2 trap.

### 4.1.6 典型电解体系的理论深度解析

#### 熔融 PbBr₂ 电解的理论分析 (Molten PbBr₂ Electrolysis)
**电解质**：纯熔融 $\text{PbBr}_2$
**Electrolyte**: pure molten $\text{PbBr}_2$
**存在的离子**：$\text{Pb}^{2+}$（阳离子）和 $\text{Br}^-$（阴离子）
**Ions present**: $\text{Pb}^{2+}$ (cation) and $\text{Br}^-$ (anion)
**阴极反应**——$\text{Pb}^{2+}$ 获得电子被还原为铅单质：
**Cathode reaction** — $\text{Pb}^{2+}$ gains electrons and is reduced to lead metal:
$$\text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l)$$
**观察现象**：阴极出现**银灰色熔融铅**（液态铅，因反应温度高于铅的熔点）。
**Observation**: silvery-grey molten lead appears at the cathode (liquid lead, since the reaction temperature is above lead's melting point).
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
**阴极竞争**：$\text{Na}^+$ vs $\text{H}^+$
**Cathode competition**: $\text{Na}^+$ vs $\text{H}^+$
根据反应性系列，$\text{Na}$ 远在 $\text{H}$ 之上，因此 $\text{Na}^+$ 极难获得电子，而 $\text{H}^+$ 优先放电。
According to the reactivity series, Na is far above H, so $\text{Na}^+$ is extremely difficult to reduce, and $\text{H}^+$ discharges first.
**阴极实际反应**：
**Actual cathode reaction**:
$$2\text{H}^+(aq) + 2e^- \rightarrow \text{H}_2(g)$$
**观察现象**：阴极产生**无色、无味的气泡**（氢气）。
**Observation**: colourless, odourless bubbles (hydrogen) at the cathode.
**阳极竞争**：$\text{Cl}^-$ vs $\text{OH}^-$
**Anode competition**: $\text{Cl}^-$ vs $\text{OH}^-$
在浓溶液中，$\text{Cl}^-$ 浓度远高于 $\text{OH}^-$（因为水的自电离产生的 $\text{OH}^-$ 浓度仅为 $10^{-7}$ mol/dm³），因此 $\text{Cl}^-$ 优先放电。
In concentrated solution, the $\text{Cl}^-$ concentration is far higher than that of $\text{OH}^-$ (water's self-ionisation gives only about $10^{-7}$ mol/dm³ of $\text{OH}^-$), so $\text{Cl}^-$ discharges first.
**阳极实际反应**：
**Actual anode reaction**:
$$2\text{Cl}^-(aq) \rightarrow \text{Cl}_2(g) + 2e^-$$
**观察现象**：阳极产生**黄绿色、有刺激性气味的气泡**（氯气）。
**Observation**: yellow-green, pungent bubbles (chlorine) at the anode.
**剩余溶液**：$\text{Na}^+$ 和 $\text{OH}^-$ 留在溶液中，形成**氢氧化钠 (NaOH)** 溶液。
**Remaining solution**: $\text{Na}^+$ and $\text{OH}^-$ stay in solution, forming **sodium hydroxide (NaOH)**.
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
**阳极反应**：$\text{SO}_4^{2-}$ 是含氧阴离子，极其稳定，不会放电。因此 $\text{OH}^-$ 优先放电：
**Anode reaction**: $\text{SO}_4^{2-}$ is an oxyanion, extremely stable, and does not discharge. Therefore $\text{OH}^-$ discharges first:
$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$
**观察现象**：阴极产生氢气气泡，阳极产生氧气气泡。气体体积比为 $2:1$（$\text{H}_2:\text{O}_2$），与水的组成一致。
**Observation**: hydrogen bubbles at the cathode, oxygen bubbles at the anode. The gas volume ratio is $2:1$ ($\text{H}_2:\text{O}_2$), consistent with the composition of water.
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
**观察现象**：阴极表面析出**红棕色铜金属**，溶液蓝色逐渐变浅。
**Observation**: red-brown copper metal deposits on the cathode; the blue colour of the solution gradually fades.
**阳极竞争**：$\text{SO}_4^{2-}$ vs $\text{OH}^-$
**Anode competition**: $\text{SO}_4^{2-}$ vs $\text{OH}^-$
$\text{SO}_4^{2-}$ 是含氧阴离子，极稳定，$\text{OH}^-$ 优先放电。
$\text{SO}_4^{2-}$ is an oxyanion, extremely stable; $\text{OH}^-$ discharges first.
**阳极实际反应**：
**Actual anode reaction**:
$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$
**观察现象**：阳极产生**无色气泡**（氧气）。
**Observation**: colourless bubbles (oxygen) at the anode.
**总反应**：
**Overall equation**:
$$2\text{CuSO}_4(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{Cu}(s) + \text{O}_2(g) + 2\text{H}_2\text{SO}_4(aq)$$
注意：溶液中逐渐形成 $\text{H}_2\text{SO}_4$，导致溶液酸性增强。
Note: $\text{H}_2\text{SO}_4$ gradually forms in the solution, so the solution becomes more acidic.

### 4.1.7 活性电极与惰性电极的核心区别

#### 惰性电极（Inert Electrodes）
惰性电极**不参与化学反应**，仅提供电子交换的表面。典型材料：
Inert electrodes **do not participate in chemical reactions**; they only provide a surface for electron exchange. Typical materials:
- **石墨/碳 (Graphite/Carbon)**：层状结构，可导电，化学惰性，价廉
- **铂 (Platinum)**：贵金属，极稳定，可反复使用，但成本高昂
- **Graphite / carbon**: layered structure, conducts electricity, chemically inert, inexpensive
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
**Important conclusion**: with active electrodes, the **metal electrode itself is consumed** at the anode, while the concentration of metal ions in solution **stays constant** (the $\text{Cu}^{2+}$ dissolving from the anode exactly replenishes the $\text{Cu}^{2+}$ deposited at the cathode). This phenomenon is called the **electrode dissolution–deposition equilibrium**, and it is the basis of electroplating.
**重要结论**：当使用活性电极时，阳极的**金属电极本身被消耗**，而溶液中的金属离子浓度**保持不变**（因为从阳极溶解的 $\text{Cu}^{2+}$ 刚好补充了在阴极析出的 $\text{Cu}^{2+}$）。这种现象被称为**电极的溶解-沉积平衡**，也是电镀的基础。

### 4.1.8 电镀（Electroplating）的完整理论

#### 电镀的目的与原理 (The Purpose and Principle of Electroplating)
**电镀 (Electroplating)** 是利用电解在一种金属物体表面镀上一层**另一种金属薄层**的工艺。
**Electroplating** is a process that uses electrolysis to coat the surface of one metal object with a **thin layer of another metal**.
**目的**：
1. **改善外观**（如镀金、镀银，使其更美观）
2. **提高抗腐蚀性**（如镀铬、镀锌，保护基底金属不被氧化）
3. **增强耐磨性**（如镀铬，增加表面硬度）
**Purposes**:
1. **Improve appearance** (e.g. gold- or silver-plating for decoration)
2. **Improve corrosion resistance** (e.g. chromium- or zinc-plating to protect the base metal from oxidation)
3. **Increase wear resistance** (e.g. chromium-plating for a harder surface)

#### 电镀池的构造 (The Construction of an Electroplating Cell)
电镀池是一个**特殊的电解池**，其设计高度针对性地利用了活性电极的原理：
An electroplating cell is a **special electrolytic cell** whose design exploits the principle of active electrodes:

| 组件 | 材料 | 作用 |
|------|------|------|
| 阴极 | **待镀物体**（如铁勺、钢制品） | 镀层金属在其表面沉积 |
| 阳极 | **镀层金属**（纯金属，如 Ag, Cr, Ni） | 不断溶解，补充溶液中的金属离子 |
| 电解质 | **镀层金属的可溶性盐溶液** | 提供镀层金属的阳离子 |

| Component | Material | Role |
|------|------|------|
| Cathode | **The object to be plated** (e.g. iron spoon, steel article) | The coating metal deposits on its surface |
| Anode | **The coating metal** (pure metal, e.g. Ag, Cr, Ni) | Continuously dissolves, replenishing the metal ions in solution |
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

### 4.1.9 电极反应与氧化还原的深度联系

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
每个半反应都涉及一个**共轭氧化还原对 (Conjugate Redox Pair)**：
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

#### 燃料电池 vs 电解池：可逆关系 (Fuel Cells vs. Electrolytic Cells: A Reversible Relationship)
电解池和燃料电池在能量转化方向上互为**逆过程**：
$$\text{电解池: } \text{Electrical Energy} \rightarrow \text{Chemical Energy}$$
$$\text{燃料电池: } \text{Chemical Energy} \rightarrow \text{Electrical Energy}$$
这种对称关系可以用下图表示：
$$\text{H}_2\text{O}(l) \xrightarrow[\text{Fuel Cell}]{\text{Electrolysis}} \text{H}_2(g) + \frac{1}{2}\text{O}_2(g)$$

#### 氢氧燃料电池的总体反应 (The Overall Reaction of a Hydrogen-Oxygen Fuel Cell)
氢氧燃料电池的**总反应**极其简洁——本质上就是**电解水的逆过程**，只是以受控的方式进行：
The **overall reaction** of a hydrogen-oxygen fuel cell is remarkably simple — it is essentially the **reverse of the electrolysis of water**, carried out in a controlled manner:
$$\boxed{2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(l)}$$
但这看似简单的总反应背后，在燃料电池内部被分解为两个空间上分离的半反应，电子被迫通过外电路，从而**产生可用的电流**。
But behind this seemingly simple overall reaction, inside the fuel cell it is separated into two spatially distinct half-reactions, forcing electrons to travel through the external circuit, thereby **generating a usable electric current**.

### 4.2.2 燃料电池 vs 汽油发动机——多维度深度比较

#### 能量效率比较 (Energy Efficiency Comparison)
**汽油发动机**：
**Gasoline/Petrol Engine**:
汽油发动机是基于**热机 (Heat Engine)** 循环的，燃料中很大一部分能量以废热形式排出：
Gasoline engines operate on a **heat engine** cycle, so a large part of the fuel's energy is lost as waste heat:
典型汽油引擎的效率约为 20-30%。
Typical petrol engine efficiency is about 20-30%.
**燃料电池**：
**Fuel Cell**:
燃料电池直接将化学能转化为电能，**不经过热能这一中间步骤**，因此废热损失小得多。
Fuel cells convert chemical energy directly into electrical energy, **bypassing the intermediate thermal energy step**, so they waste far less energy as heat.
实际燃料电池效率约为 40-60%（取决于工作条件），是汽油发动机的 2 倍左右。
Actual fuel cell efficiency is about 40-60% (depending on operating conditions), roughly **twice that of a petrol engine**.

#### 环境影响比较 (Environmental Impact Comparison)

| 方面 | 汽油发动机 | 氢氧燃料电池 |
|------|-----------|-------------|
| **直接产物** | $\text{CO}_2, \text{H}_2\text{O}, \text{NO}_x, \text{CO}$, 未燃烃类 | **仅有 $\text{H}_2\text{O}$** |
| **温室气体** | 大量 $\text{CO}_2$ 排放 | **零排放**（使用端） |
| **空气污染物** | $\text{NO}_x$、$\text{CO}$（有毒）、微粒 | **零** |
| **酸雨贡献** | $\text{NO}_x$ 和 $\text{SO}_2$（若含硫燃料） | **零** |

| Aspect | Petrol Engine | Hydrogen-Oxygen Fuel Cell |
|--------|---------------|---------------------------|
| **Direct products** | $\text{CO}_2, \text{H}_2\text{O}, \text{NO}_x, \text{CO}$, unburned hydrocarbons | **$\text{H}_2\text{O}$ only** |
| **Greenhouse gases** | Large amounts of $\text{CO}_2$ emitted | **Zero emissions** (at point of use) |
| **Air pollutants** | $\text{NO}_x$ (photochemical smog), $\text{CO}$ (toxic), particulates | **Zero** |
| **Acid rain contribution** | $\text{NO}_x$ and $\text{SO}_2$ (if sulfur-containing fuel) | **Zero** |

#### 实际应用中的挑战 (Practical Application Challenges)
**燃料电池的劣势**：
**Disadvantages of Fuel Cells**:
1. **氢气储存与运输的困难**
1. **Difficulty in hydrogen storage and transport**
   氢气是**密度最低的气体**（0.08988 g/L at r.t.p.），单位体积能量密度极低。必须通过：
   - **高压压缩**（700 bar 或更高）
   - **低温液化**（-253°C）
   - **金属氢化物储存**
    Hydrogen is the **least dense gas** (0.08988 g/L at r.t.p.), with an extremely low energy density per unit volume. It must be stored via:
    - **High-pressure compression** (700 bar or higher)
    - **Cryogenic liquefaction** (-253°C)
    - **Metal hydride storage**
   这些方法都增加了系统的重量、体积和成本。
    All these methods increase the weight, volume, and cost of the system.
2. **氢气生产的能源成本**
2. **Energy cost of hydrogen production**
   目前大部分工业氢气来自**天然气重整**（steam methane reforming）：
    Currently, most industrial hydrogen comes from **steam methane reforming** (natural gas reforming):
   $$\text{CH}_4 + \text{H}_2\text{O} \rightarrow \text{CO} + 3\text{H}_2$$
   这个过程本身消耗化石燃料并产生 $\text{CO}_2$。真正"绿色"的氢气需通过**电解水**生产，但电解水需要电能——如果电能来自化石燃料，总体碳排放并未减少。
    This process itself consumes fossil fuels and produces $\text{CO}_2$. Truly "green" hydrogen requires **water electrolysis**, but electrolysis requires electrical energy — if that energy comes from fossil fuels, the overall carbon emissions are not reduced.
3. **催化剂成本**
3. **Catalyst cost**
   铂 (Pt) 催化剂极其昂贵，且易被 $\text{CO}$ 中毒（如果氢气中含有 $\text{CO}$ 杂质）。
    Platinum (Pt) catalysts are extremely expensive and are easily poisoned by $\text{CO}$ (if the hydrogen contains $\text{CO}$ impurities).
4. **基础设施缺乏**
4. **Lack of infrastructure**
   加氢站的建设成本远高于充电站或加油站。
    The construction cost of hydrogen refuelling stations is far higher than that of charging stations or petrol stations.
**汽油发动机的劣势**：不可再生、污染物排放、效率低、化石燃料耗竭。
**Disadvantages of Petrol Engines**: Non-renewable, pollutant emissions, low efficiency, depletion of fossil fuels.

### 4.2.3 电解与燃料电池的深层统一视角

#### 电解池与燃料电池的对称性 (The Symmetry Between Electrolytic Cells and Fuel Cells)

| 特性 | 电解池 | 燃料电池 |
|------|--------|---------|
| **能量转化** | 电能 → 化学能 | 化学能 → 电能 |
| **反应自发性** | 非自发 | 自发 |
| **电极极性** | 阳极 (+), 阴极 (-) | 阳极 (-), 阴极 (+) |
| **阳极反应** | 氧化（阴离子放电） | 氧化（燃料氧化） |
| **阴极反应** | 还原（阳离子放电） | 还原（氧气还原） |
| **外加电源** | 需要 | 不需要（本身就是电源） |

### 4.2.4 电解与电化学的核心总结

电解和燃料电池是电化学的一体两面，统一于**电子在电极界面转移**这一根本过程：

$$\boxed{\text{电化学核心} \rightarrow \text{电子在电极与离子之间的转移}}$$

#### 五大核心概念清单

1. **电解的本质**：电能驱动非自发化学反应，实现物质分解
2. **电荷传递三环节**：外电路电子流动 → 电极界面得失电子 → 电解质内部离子迁移
3. **放电顺序的决定因素**：反应性系列、离子浓度
4. **电极材料的角色**：惰性电极仅提供界面，活性电极参与反应（阳极溶解）
5. **燃料电池**：逆电解过程，化学能直接转化为电能，产物只有水

#### 电化学的能量转化统一框架

$$
\begin{aligned}
\text{电解池 (Electrolytic Cell)} &: \quad \text{电能} \rightarrow \text{化学能} \\
\text{燃料电池 (Fuel Cell)} &: \quad \text{化学能} \rightarrow \text{电能} \\
\text{电镀池 (Electroplating Cell)} &: \quad \text{电能} + \text{阳极金属} \xrightarrow{\text{沉积}} \text{阴极镀层}
\end{aligned}
$$

这三种电化学装置构成了完整的电化学体系，它们共享相同的物理化学原理——**电子在固液界面的转移**——只是应用方向和能量转化形式不同而已。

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
| 1 | 将两石墨电极插入 $\text{CuSO}_4$ 溶液，接通直流电源（约 6V） | 阴极表面逐渐出现**红色固体**；阳极表面出现**气泡** | $\text{Cu}^{2+} + 2e^- \rightarrow \text{Cu}(s)$（阴极还原）；$4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2 + 4e^-$（阳极氧化）|
| 2 | 电解一段时间后断开电源，取出阴极观察 | 阴极表面覆盖一层**紫红色铜层** | 铜的析出证明 $\text{Cu}^{2+}$ 在阴极被还原 |
| 3 | 将**带火星的木条**放在阳极上方 | 木条**复燃** | 确认阳极产生的气体是氧气 |
| 4 | 观察溶液颜色变化 | 蓝色**逐渐变浅** | $\text{Cu}^{2+}$ 浓度因析出而降低 |

### B. 电解水的实验（稀硫酸）

**实验目的**：验证水电解所得氢气与氧气的体积比为 2 : 1，进而推出元素质量比 H : O = 1 : 8。

**装置**：Hoffman 电解器（或代用装置：直流电源、石墨电极、装有稀 $\text{H}_2\text{SO}_4$ 的水槽、两支倒扣的装满溶液的试管）

**关键步骤**：
1. 向水中加入少量稀 $\text{H}_2\text{SO}_4$（或 $\text{NaOH}$）——纯水几乎不导电，加入电解质增强导电性
2. 接通直流电源（约 6V-12V），观察两极气泡产生
3. 阴极（负极）：气泡量**约 2 倍**于阳极——气体为 $\text{H}_2$
4. 阳极（正极）：气泡量约为阴极的一半——气体为 $\text{O}_2$

**气体检验**：
- 用点燃的木条靠近阴极收集的气体 → **爆鸣声**（氢气）
- 用带火星木条靠近阳极收集的气体 → **复燃**（氧气）

**体积比 2:1 的解释**：水分子式为 $\text{H}_2\text{O}$，每 2 个水分子电解生成 2 个 $\text{H}_2$ 分子和 1 个 $\text{O}_2$ 分子：

$$2\text{H}_2\text{O}(l) \rightarrow 2\text{H}_2(g) + \text{O}_2(g)$$

**常见误差来源**：
- 氧气在水中的溶解度略高于氢气，导致收集到的 $\text{O}_2$ 体积比理论值略小
- 阳极可能产生少量 $\text{CO}_2$（若使用碳电极，碳可被 $\text{O}_2$ 氧化）
- 若用 $\text{NaCl}$ 代替 $\text{H}_2\text{SO}_4$ 增强导电性，阳极产生的是 $\text{Cl}_2$ 而非 $\text{O}_2$

### C. 电解熔融 $\text{PbBr}_2$ 实验（演示实验）

**实验目的**：展示熔融态离子化合物的电解过程，验证离子在熔融状态下可自由移动并导电。

**装置**：坩埚、加热炉（或本生灯）、石墨电极×2、直流电源、导线、$\text{PbBr}_2$ 固体

**操作要点**：
1. 将 $\text{PbBr}_2$ 固体放入坩埚中加热至熔化（熔点约 373°C）
2. 将石墨电极插入熔融 $\text{PbBr}_2$ 中，接通直流电源
3. 阴极（负极）：出现**银灰色液滴**（铅的密度较大，沉于底部）
4. 阳极（正极）：产生**红棕色气体**（溴蒸气，有毒！——必须在通风橱中操作）

**注意事项**：此实验涉及有毒的溴蒸气和高温操作，通常为教师演示实验。溴具有强烈刺激性气味和腐蚀性，必须使用通风橱。

$$ \text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l) \quad \text{(阴极)} $$
$$ 2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^- \quad \text{(阳极)} $$

---
---