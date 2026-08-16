# TOPIC 6 — Chemical Reactions（化学反应）深度扩展

---


## 6.1 物理变化与化学变化的本体论区分 (The Ontological Distinction Between Physical and Chemical Changes)

### 本质差异

**物理变化**改变物质的**形态或状态**，但**不改变分子/原子层面的化学组成**。核心特征：
- 分子结构保持不变
- 没有新化学键的形成或断裂
- 变化通常可逆
- 质量不变、组成不变、化学性质不变

**化学变化**产生**全新物质**，核心特征：
- 旧化学键**断裂**，新化学键**形成**
- 原子重新组合
- 伴随能量变化（放热或吸热）
- 通常不可逆（或需其他条件才可逆）
- 产生可观察的现象：颜色变化、气体放出、沉淀生成、温度变化、发光等


### 物理变化与化学变化的判断层次

**第一层——分子层面**：物理变化中分子不变（如冰融化为水，$\text{H}_2\text{O}$ 分子始终是 $\text{H}_2\text{O}$）；化学变化中分子改变（如 $\text{H}_2$ 与 $\text{O}_2$ 反应生成 $\text{H}_2\text{O}$ 分子）。

**第二层——键能层面**：物理变化涉及的分子间作用力（范德华力、氢键）远比化学键弱，能量变化小；化学变化涉及共价键/离子键的断裂与形成，能量变化大（通常在几十到几百 kJ/mol 级别）。

**第三层——可逆性层面**：许多物理变化可简单逆转（凝固/熔化、蒸发/冷凝）；化学变化若要逆转需要完全不同的反应条件。

---


## 6.2 反应速率（Rate of Reaction）

### 6.2.1 碰撞理论的深度原理 (The Deep Principles of Collision Theory)
碰撞理论是解释反应速率的**微观动力学基础**，其核心前提：
Collision theory is the **microscopic kinetic foundation** for explaining reaction rates. Its core premises:
**前提一：反应发生必须碰撞。** 分子/离子/原子必须在空间中相遇才能发生相互作用。但并非所有碰撞都有效。
**Premise One: Reactions require collisions.** Molecules/ions/atoms must encounter each other in space to interact. However, not all collisions are effective.
**前提二：有效碰撞需满足两个条件——**
**Premise Two: Effective collisions must satisfy two conditions —**
$$P_{\text{success}} = P_{\text{orientation}} \times P_{\text{energy}}$$
其中：
- $P_{\text{orientation}}$ = 碰撞时粒子具有**正确的空间取向**的概率
- $P_{\text{energy}}$ = 碰撞粒子的总动能 $\geq$ **活化能 $E_a$** 的概率
Where:
- $P_{\text{orientation}}$ = the probability that colliding particles have the **correct spatial orientation**
- $P_{\text{energy}}$ = the probability that the total kinetic energy of colliding particles $\geq$ the **activation energy $E_a$**
**前提三：活化能 $E_a$ 的本质。** 活化能是反应物分子发生有效碰撞所需的**最小能量**。只有能量达到或超过 $E_a$ 的碰撞才能导致化学键的断裂和新键的形成。
**Premise Three: The essence of activation energy $E_a$.** Activation energy is the **minimum energy barrier** that reactants must overcome to transition from a stable state to the transition state. Understood from an energy diagram:
**能量分布与 Boltzmann 分布**：
$$\text{Reactants} \xrightarrow{E_a} [\text{Transition State}]^\ddagger \rightarrow \text{Products}$$
在给定温度下，体系中粒子的动能并非均匀分布，而是遵循 **Maxwell-Boltzmann 分布曲线**。该曲线：
- 横轴：动能
- 纵轴：具有该动能的粒子比例
- **曲线下的总面积** = 粒子总数（恒定）
- 曲线**向右偏移**表示平均动能增大
- 只有曲线中 $E \geq E_a$ 的区域（曲线右尾）对应的粒子才能发生有效碰撞
The transition state (Activated Complex) is a **high-energy, extremely unstable** configuration where old bonds are partially broken and new bonds are partially formed. The transition state **cannot be isolated** — it collapses toward products the moment it forms.
温度升高时，Boltzmann 分布曲线的**峰值右移且高度降低**，更重要的是**右尾面积（能量 $\geq E_a$ 的粒子比例）呈指数级增长**。这是温度对反应速率影响远大于浓度影响的根本原因。
**Energy Distribution and the Boltzmann Distribution**:

> **EN 补充**:

At a given temperature, the kinetic energy of particles in a system is not uniformly distributed but follows the **Maxwell-Boltzmann distribution curve**. This curve:
- Horizontal axis: kinetic energy
- Vertical axis: proportion of particles with that kinetic energy
- **Total area under the curve** = total number of particles (constant)
- **Rightward shift** of the curve indicates increased average kinetic energy
- Only particles in the region where $E \geq E_a$ (the right tail of the curve) can undergo effective collisions

> **EN 补充**:

When temperature increases, the Boltzmann distribution curve's **peak shifts right and lowers**, and more importantly, the **area of the right tail (proportion of particles with energy $\geq E_a$) grows exponentially**. This is the fundamental reason why temperature has a far greater impact on reaction rate than concentration.

### 6.2.2 各因素影响速率的微观机理深度解析 (In-Depth Mechanistic Analysis of Factors Affecting Rate)
#### （1）浓度 — 频率维度
#### (1) Concentration — The Frequency Dimension
浓度增大 = 单位体积内的**粒子数密度**增大。
Increasing concentration = increasing the **number density** of particles per unit volume.
设反应物粒子数密度为 $N/V$，则碰撞频率 $Z$ 近似满足：
Let the number density of reactant particles be $N/V$. The collision frequency $Z$ approximately satisfies:
$$Z \propto \left(\frac{N}{V}\right)^2$$
（对于双分子反应，碰撞频率与两种反应物浓度乘积成正比）
(For bimolecular reactions, collision frequency is proportional to the product of both reactant concentrations)
浓度加倍 $\rightarrow$ 碰撞频率约**增加至 4 倍**（若双分子反应）$\rightarrow$ 反应速率加快。
Concentration doubled $\rightarrow$ collision frequency approximately **quadruples** (for bimolecular reactions) $\rightarrow$ reaction rate increases.
**关键要点**：浓度只影响**碰撞频率**，不改变**有效碰撞比例**（因为 $E_a$ 不变）。因此浓度对速率的影响是**线性或二次关系**，而非指数关系。
**Key point**: Concentration only affects **collision frequency**, not the **proportion of effective collisions** (since $E_a$ remains unchanged). Therefore, concentration affects rate through a **linear or quadratic** relationship, not an exponential one.
#### （2）压强（气体）— 空间压缩维度
#### (2) Pressure (Gases) — The Spatial Compression Dimension
压强的本质是气体粒子对容器壁的撞击力。增大压强（体积减小）$\rightarrow$ 粒子间距缩小 $\rightarrow$ 单位体积内粒子数增加 $\rightarrow$ 与增大浓度等效。
The essence of pressure is the impact of gas particles on container walls. Increasing pressure (decreasing volume) $\rightarrow$ particle spacing decreases $\rightarrow$ number of particles per unit volume increases $\rightarrow$ equivalent to increasing concentration.
$$P \propto \frac{n}{V}$$
即对于气体，压强与粒子数密度成正比。
For gases, pressure is directly proportional to particle number density.
#### （3）表面积（固体）— 暴露维度
#### (3) Surface Area (Solids) — The Exposure Dimension
固体反应时，只有**表面粒子**可与其他反应物接触。增大表面积意味着：
- 更多原子/离子暴露在反应界面上
- 碰撞概率增大
- 但对于固体内部粒子，它们被晶格束缚，无法参与反应，直到表层反应完毕
When solids react, only **surface particles** can come into contact with other reactants. Increasing surface area means:
- More atoms/ions are exposed at the reaction interface
- Increased collision probability
- However, particles inside the solid are bound by the lattice and cannot participate in the reaction until the surface layer has reacted
粉粹固体 $\rightarrow$ 总表面积呈**平方级**增大 $\rightarrow$ 更多的活性位点暴露 $\rightarrow$ 速率加快。
Crushing a solid $\rightarrow$ total surface area increases **quadratically** $\rightarrow$ more active sites exposed $\rightarrow$ rate increases.
#### （4）温度 — 能量维度（最关键）
#### (4) Temperature — The Energy Dimension (Most Critical)
温度对速率的影响是**深层的能量效应**，包含两个层面的改变：
Temperature's effect on rate is a **deep energy effect**, encompassing two levels of change:
**层面一**：粒子平均动能增大 $\rightarrow$ 运动速度加快 $\rightarrow$ 碰撞频率增大（线性影响）
**Level One**: Average particle kinetic energy increases $\rightarrow$ particles move faster $\rightarrow$ collision frequency increases (linear effect)
**层面二**（**主导因素**）：更多粒子获得 $\geq E_a$ 的能量 $\rightarrow$ 有效碰撞比例呈**指数增长**
**Level Two** (**dominant factor**): More particles acquire energy $\geq E_a$ $\rightarrow$ proportion of effective collisions increases **exponentially**
Arrhenius 定量关系：
The Arrhenius quantitative relationship:
$$k = A e^{-\frac{E_a}{RT}}$$
其中：
- $k$ = 速率常数
- $A$ = 指前因子（频率因子）
- $E_a$ = 活化能
- $R$ = 气体常数
- $T$ = 绝对温度
Where:
- $k$ = rate constant
- $A$ = pre-exponential factor (frequency factor)
- $E_a$ = activation energy
- $R$ = gas constant
- $T$ = absolute temperature
该方程揭示了速率常数与温度的**指数关系**：$E_a$ 越大，温度对速率的敏感性就越高。粗略来说，温度每升高 $10^\circ\text{C}$，反应速率约**翻倍**。
This equation reveals the **exponential relationship** between the rate constant and temperature: the larger $E_a$ is, the more sensitive the rate is to temperature. As a rough rule of thumb, for every $10^\circ\text{C}$ rise in temperature, the reaction rate approximately **doubles** (van't Hoff's empirical rule) — the essence of which lies in the exponential expansion of the Boltzmann distribution tail area with increasing temperature.
#### （5）催化剂 — 路径改变维度
#### (5) Catalysts — The Pathway-Changing Dimension
催化剂通过**改变反应机理**、**提供一条活化能更低的新路径**来加速反应，催化剂**不改变反应的总焓变 $\Delta H$**，**不改变反应物的本征能量差**，它只降低从反应物到产物需要跨越的能垒高度。
Catalysts accelerate reactions by **changing the reaction mechanism** and **providing a new pathway with a lower activation energy**. Catalysts **do not change the total enthalpy change $\Delta H$** of the reaction; they **do not change the intrinsic energy difference** between reactants and products. They only lower the energy barrier that must be crossed from reactants to products.
$$\text{Without catalyst: } E_a \text{ (high)} \quad \text{vs.} \quad \text{With catalyst: } E_a' \text{ (lower)}$$
从 Arrhenius 方程看：
From the Arrhenius equation:
$$\frac{k_{\text{catalysed}}}{k_{\text{uncatalysed}}} = \frac{A e^{-E_a'/RT}}{A e^{-E_a/RT}} = e^{(E_a - E_a')/RT}$$
$E_a - E_a'$ 即使只有几十 kJ/mol，在指数效应下也导致速率常数增大数个数量级。
Even if $E_a - E_a'$ is only a few tens of kJ/mol, the exponential effect causes the rate constant to increase by several orders of magnitude.
**催化剂的关键特性**：
- 反应前后**化学组成不变**
- 不改变**平衡位置**（同时加快正逆反应速率）
- **具有选择性**——不同催化剂催化不同反应
- **可被毒化**——某些杂质吸附在催化剂表面使其失活
**Key characteristics of catalysts**:
- **Chemical composition unchanged** before and after the reaction
- **Do not change the equilibrium position** (they accelerate forward and reverse reactions equally)
- **Exhibit selectivity** — different catalysts catalyze different reactions
- **Can be poisoned** — certain impurities adsorb onto the catalyst surface, rendering it inactive
关于**酶 (Enzymes)** 作为生物催化剂：酶具有高度专一性（底物与酶的活性位点**锁钥模型**或**诱导契合模型**），酶的最适温度和最适 pH 由酶蛋白结构的热稳定性决定，超出最适条件会导致酶的**变性（denaturation）**——酶的三维结构不可逆破坏，活性丧失。
Regarding **enzymes** as biological catalysts: enzymes exhibit high specificity (lock-and-key model or induced-fit model for substrate binding to the active site). The optimum temperature and optimum pH of an enzyme are determined by the thermal stability of the enzyme protein's three-dimensional structure. Exceeding the optimal conditions leads to enzyme **denaturation** — irreversible destruction of the enzyme's three-dimensional structure and loss of activity.

### 6.2.3 反应速率测量方法的深层原理 (Deep Principles of Measuring Reaction Rates)
速率测量的根本思想是跟踪**某种物质浓度随时间的变化**，核心在于选择可被**实时或间歇**监测的物理量。
The fundamental idea of rate measurement is to track **the change in concentration of a substance over time**. The key is to select a physical quantity that can be monitored **in real-time or intermittently**.
**方法一：质量变化法**
- 原理：若反应有气体产物逸出，体系总质量持续减小
- 数据形式：质量 $m$ vs 时间 $t$ 曲线
- 曲线斜率的物理意义：$\frac{dm}{dt} \propto \text{反应速率}$
- 初始斜率最大（反应物浓度最大），随时间斜率逐渐减小至零（反应结束）
**Method One: Mass Change Method**
- Principle: If a gaseous product escapes from the reaction, the total mass of the system continuously decreases
- Data form: mass $m$ vs. time $t$ curve
- Physical meaning of the curve's slope: $\frac{dm}{dt} \propto \text{reaction rate}$
- The initial slope is greatest (highest reactant concentration); the slope gradually decreases to zero as the reaction ends
**方法二：气体体积法**
- 原理：用**气体注射器**或**排水集气法**收集产生的气体
- 数据形式：气体体积 $V$ vs 时间 $t$ 曲线
- 精确度优于质量法（不受空气浮力干扰）
**Method Two: Gas Volume Method**
- Principle: Use a **gas syringe** or **downward displacement of water** to collect the gas produced
- Data form: gas volume $V$ vs. time $t$ curve
- More accurate than the mass method (not affected by air buoyancy)
**方法三：浊度/颜色法**
- 适用于伴随颜色变化或沉淀生成的反应
- 利用分光光度计或目测比色
**Method Three: Turbidity/Color Method**
- Suitable for reactions accompanied by color changes or precipitate formation
- Uses a spectrophotometer or visual color comparison
**速率曲线的解读原则**：
- **曲线斜率** = 瞬时速率
- 平均速率 = $\frac{\Delta \text{(concentration)}}{\Delta t}$
- 曲线趋于**水平**时反应结束
- 比较不同条件下的曲线：斜率越大 = 速率越快；曲线到达水平的时间越短 = 反应完成越快
**Principles for Interpreting Rate Curves**:
- **Curve slope** = instantaneous rate
- Average rate = $\frac{\Delta \text{(concentration)}}{\Delta t}$
- Curve becoming **horizontal** indicates the reaction has finished
- Comparing curves under different conditions: steeper slope = faster rate; shorter time to reach horizontal = faster completion of the reaction

### 6.2.3.1 测速实验方法对照总表（考试高频） (Comparison Table of Rate-Measuring Methods (high-frequency exam content))

| 方法 | 测量量 | 适用反应 | 仪器 | 优点 | 局限 |
|---|---|---|---|---|---|
| **质量损失法** | 体系质量减少 | 有气体逸出（Mg+酸、CaCO₃+酸） | 电子天平 + 棉花团 | 简单直观，可连续读数 | 气体逸出快时读数困难；受空气浮力影响 |
| **气体体积法** | 气体体积增加 | 有气体生成且气体难溶于水（Mg+酸） | 气体注射器 / 排水集气 | 精确度高，可画 V–t 曲线 | 气体须难溶于水 |
| **浊度/颜色法** | 沉淀形成或颜色变化 | 硫代硫酸钠+酸（硫沉淀）；碘+淀粉（褪色） | 秒表 + 比色 | 适合沉淀反应 | 终点判断主观 |
| **消失标记法（十字法）** | 沉淀遮住十字所需时间 | Na₂S₂O₃ + HCl（S 沉淀） | 白纸画十字 + 秒表 | 简单、低成本 | 只能测单次时间点，需多次重复 |

| Method | Quantity measured | Suitable reactions | Apparatus | Advantages | Limitations |
|---|---|---|---|---|---|
| **Mass loss method** | Decrease in system mass | Reactions with gas escaping (Mg + acid, CaCO₃ + acid) | Electronic balance + cotton wool | Simple and intuitive; continuous readings | Difficult to read when gas escapes quickly; affected by air buoyancy |
| **Gas volume method** | Increase in gas volume | Reactions producing gas that is sparingly soluble in water (Mg + acid) | Gas syringe / displacement of water | Highly accurate; V–t curve can be plotted | Gas must be sparingly soluble in water |
| **Turbidity/colour method** | Precipitate formation or colour change | Sodium thiosulfate + acid (sulfur precipitate); iodine + starch (decolourisation) | Stopwatch + colour comparison | Suitable for precipitation reactions | End-point judged subjectively |
| **Disappearing cross method** | Time for precipitate to obscure a cross | Na₂S₂O₃ + HCl (S precipitate) | Paper with cross + stopwatch | Simple; low cost | Measures single time points only; needs repeats |
**选择原则**：测量量必须与该反应中某种反应物/产物浓度的变化**单调相关**且可实时观测；浑浊反应优先用十字法，产气反应优先用注射器法。
**Selection principle**: the quantity measured must be **monotonically related** to the concentration change of a reactant/product and observable in real time; use the disappearing cross for turbidity reactions and the gas syringe for gas-producing reactions.

### 6.2.4 典型速率实验的详细操作与设计

#### （一）盐酸与大理石（$\text{CaCO}_3$）反应——气体体积法

**反应**：$\text{CaCO}_3(s) + 2\text{HCl}(aq) \rightarrow \text{CaCl}_2(aq) + \text{H}_2\text{O}(l) + \text{CO}_2(g)$

**目的**：研究浓度或表面积对反应速率的影响。

**装置A——气体注射器法（推荐）**：
锥形瓶（含反应物）+ 橡皮塞 + 导管 → 气体注射器（gas syringe）
- 将大理石颗粒放入锥形瓶
- 加入一定体积和浓度的盐酸，立即塞紧橡皮塞
- 每隔 10 秒记录气体注射器中收集的 $\text{CO}_2$ 体积
- 绘制"气体体积 vs 时间"曲线

**装置B——天平法（质量损失法）**：
锥形瓶（含反应物）置于电子天平上 → 记录质量随时间减少的数据
- 反应产生的 $\text{CO}_2$ 逸出，体系总质量减小
- 每分钟记录一次质量读数
- 注意：锥形瓶口不能塞紧（否则气体无法逸出），可使用带小孔的橡皮塞或塞棉花

**改变浓度**：保持大理石的质量和颗粒大小相同，使用不同浓度（如 0.5 mol/dm³, 1.0 mol/dm³, 2.0 mol/dm³）的盐酸重复实验。预期：浓度越高，初始斜率越大，反应完成越快。

**改变表面积**：保持盐酸浓度和体积相同，使用整块大理石、碎块和粉末分别实验。预期：粉末状大理石反应最快。

**数据处理与分析**：
- 每条曲线计算**初始速率**（$t = 0$ 处切线的斜率）
- 比较不同条件下的**最终气体体积**——应相同（因为 $\text{CaCO}_3$ 的量相同），证明反应进行完全
- 若最终体积不同，说明有反应物未完全反应或实验装置漏气

#### （二）硫代硫酸钠与盐酸反应——沉淀消失法/浊度法

**反应**：$\text{Na}_2\text{S}_2\text{O}_3(aq) + 2\text{HCl}(aq) \rightarrow 2\text{NaCl}(aq) + \text{S}(s) + \text{SO}_2(g) + \text{H}_2\text{O}(l)$

**目的**：研究温度对反应速率的影响。

**原理**：反应生成的硫单质（$\text{S}$）不溶于水，形成**黄色浑浊**。随着反应进行，浑浊度逐渐增大直至完全看不清底部的标记。用**到达标记消失所需的时间**来衡量反应速率。

**装置**：锥形瓶（或烧杯）+ 温度计 + 秒表 + 加热设备（水浴）

**装置说明**：在烧杯底部用记号笔画一个"十"字标记（或使用白色纸片上画黑色十字，垫在烧杯下方）。从反应物混合开始计时，到十字标记完全看不见时停止计时。

**详细步骤**：

1. 用移液管量取一定体积（如 40 cm³）的 $\text{Na}_2\text{S}_2\text{O}_3$ 溶液（0.1 mol/dm³）加入锥形瓶
2. 将锥形瓶放入水浴中加热/冷却至目标温度（如 20°C, 30°C, 40°C, 50°C）
3. 量取 10 cm³ 的 $\text{HCl}$（1.0 mol/dm³）——与硫代硫酸钠溶液温度相同
4. 将盐酸快速倒入硫代硫酸钠溶液中，同时启动秒表
5. 从烧杯上方垂直向下观察十字标记
6. 当十字标记完全消失时，停止计时
7. 重复实验 2-3 次取平均值，确保结果可重复

**数据处理**：
- 以**温度**为横轴、**反应时间**为纵轴绘图
- 或以**温度**为横轴、**$1/\text{时间}$**（代表相对速率）为纵轴绘图
- 观察温度对速率的指数影响

**安全注意事项**：反应产生 $\text{SO}_2$ 气体（刺激性气味），应在通风良好处进行。

**常见控制变量**：

| 需保持恒定的量 | 改变的量 |
|--------------|---------|
| 两种溶液的浓度和体积 | 反应温度 |
| 烧杯的尺寸和形状 | — |
| 十字标记的大小和位置 | — |
| 观察者（同一人完成所有实验）| — |

**定量推导**：反应时间与速率的反比关系

由于反应产生的硫达到足以遮盖十字标记的"临界量"是固定的，因此：

$$ \text{Rate} \propto \frac{1}{\text{time}} $$

例如：温度为 20°C 时反应需 120 秒，40°C 时需 30 秒，则 40°C 时的速率是 20°C 时的 4 倍。

**温度升高 10°C 规则**：理论上每升高 10°C，反应速率约翻倍。这个实验可用于验证此规则。

#### （三）镁条与酸反应——气体体积法

**反应**：$\text{Mg}(s) + 2\text{HCl}(aq) \rightarrow \text{MgCl}_2(aq) + \text{H}_2(g)$

**目的**：研究酸浓度对反应速率的影响。

**装置**：锥形瓶 + 橡皮塞 + 导管 + 气体注射器（或倒扣量筒/排水集气法）

**步骤**：
1. 将 3 cm 长的镁条放入锥形瓶
2. 加入 20 cm³ 稀盐酸，立即塞紧橡皮塞
3. 每 15 秒记录 $\text{H}_2$ 体积，直到反应结束（不再产生气体）
4. 使用不同浓度的盐酸重复实验

**变量控制**：镁条长度和质量必须一致（可事先称量）；盐酸体积相同。

**注意**：反应速率较快，建议预实验确定合适的读数间隔。

#### （四）过氧化氢催化分解实验——催化剂对反应速率的影响

**反应**：$2\text{H}_2\text{O}_2(aq) \xrightarrow{\text{MnO}_2} 2\text{H}_2\text{O}(l) + \text{O}_2(g)$

**目的**：观察催化剂（$\text{MnO}_2$）对 $\text{H}_2\text{O}_2$ 分解速率的影响，理解催化剂降低活化能的原理。

**装置**：锥形瓶 + 橡皮塞 + 导管 + 气体注射器（或倒扣量筒/排水集气法）+ 秒表

**对比实验设计**：

| 实验 | 操作 | 观察现象 | 结论 |
|------|------|---------|------|
| A（无催化剂）| 向锥形瓶中加入 10 cm³ 3% $\text{H}_2\text{O}_2$ 溶液，接上气体收集装置 | 气泡产生极慢，数分钟内只有少量 $\text{O}_2$ 生成 | 无催化剂时反应极慢 |
| B（加催化剂）| 向锥形瓶中加入 10 cm³ 3% $\text{H}_2\text{O}_2$ 溶液，再加入约 0.5 g $\text{MnO}_2$ 粉末 | 立即产生大量气泡，气体快速收集 | $\text{MnO}_2$ 大幅加快了反应速率 |
| C（催化剂的回收）| 反应结束后过滤 $\text{MnO}_2$，用蒸馏水洗涤、干燥，再次用于实验 | 再次使用仍能催化 $\text{H}_2\text{O}_2$ 分解 | 催化剂在反应前后**质量与化学性质不变** |

**扩展实验**——比较不同催化剂的效果：

取三支试管各加入 5 cm³ 3% $\text{H}_2\text{O}_2$ 溶液，分别加入少量 $\text{MnO}_2$、$\text{FeCl}_3$ 溶液和 $\text{Fe}_2\text{O}_3$ 粉末，观察气泡产生的快慢。

**现象记录**：
- $\text{MnO}_2$ 效果最好，气泡最剧烈
- $\text{FeCl}_3$ 溶液中等
- $\text{Fe}_2\text{O}_3$ 粉末较差

**结论**：不同催化剂对同一反应的催化效率不同，说明催化剂具有**选择性**。

**安全注意事项**：高浓度 $\text{H}_2\text{O}_2$（>30%）具有腐蚀性和强氧化性，对皮肤有漂白灼伤作用。实验室中使用的是 3% 或 6% 的安全浓度。$\text{MnO}_2$ 粉末应小心取用，避免粉尘吸入。

**实验设计思维**：

这是一个典型的"控制变量"实验设计——除催化剂的有无/种类外，所有其他条件（温度、$\text{H}_2\text{O}_2$ 浓度和体积、收集装置等）均保持相同，这样才能将速率差异归因于催化剂。

#### （五）可逆反应的实验观察

**实验 A：水合硫酸铜的脱水与水合（可逆过程）**

$$\text{CuSO}_4 \cdot 5\text{H}_2\text{O}(s) \rightleftharpoons \text{CuSO}_4(s) + 5\text{H}_2\text{O}(g)$$

**正向（脱水）**：将少量蓝色 $\text{CuSO}_4 \cdot 5\text{H}_2\text{O}$ 晶体放入试管中加热——蓝色晶体→白色粉末，试管口出现水珠。

**逆向（水合）**：冷却后向白色 $\text{CuSO}_4$ 中滴加几滴水——白色→蓝色，同时放热（触觉感知）。

**结论**：这是一个典型的可逆反应，正向吸热（脱水），逆向放热（水合）。加热使平衡向吸热方向移动（脱水），冷却/加水使平衡向放热方向移动（水合）。

**实验 B：氯化铵的热分解**

$$\text{NH}_4\text{Cl}(s) \rightleftharpoons \text{NH}_3(g) + \text{HCl}(g)$$

将少量 $\text{NH}_4\text{Cl}$ 固体放入试管中加热，观察现象：
- 试管底部白色固体**减少**（分解为气体）
- 试管**上端冷处**出现白色固体（气体在上端重新结合为 $\text{NH}_4\text{Cl}$ 固体）
- 用湿润的红色石蕊试纸放在试管口——**变蓝**（$\text{NH}_3$ 是碱性气体）

**结论**：加热 $\text{NH}_4\text{Cl}$ 使其分解为 $\text{NH}_3$ 和 $\text{HCl}$ 气体；气体在冷端重新化合生成 $\text{NH}_4\text{Cl}$。这是一个可逆反应的直观演示——反应方向由温度决定。

**实验 C：二氧化氮与四氧化二氮的平衡**

$$2\text{NO}_2(g) \rightleftharpoons \text{N}_2\text{O}_4(g) \quad \Delta H = -58 \text{ kJ/mol}$$
（红棕色气体）→←（无色气体）

**操作**：取两支密封试管，其中充满 $\text{NO}_2$ 气体（红棕色）。将一支放入热水浴中，另一支放入冰水浴中。

**观察**：
- 热水浴中的试管：颜色**加深**（红棕色变深——平衡向 $\text{NO}_2$ 方向移动，吸热方向）
- 冰水浴中的试管：颜色**变浅**（几乎无色——平衡向 $\text{N}_2\text{O}_4$ 方向移动，放热方向）

**结论**：
- 升温 → 平衡向吸热方向（生成 $\text{NO}_2$）移动
- 降温 → 平衡向放热方向（生成 $\text{N}_2\text{O}_4$）移动
- 这是验证 Le Chatelier 原理最直观的实验

---


## 6.3 可逆反应与化学平衡 (Reversible Reactions and Chemical Equilibrium)

### 6.3.1 可逆性的深度理解 (Deep Understanding of Reversibility)
并非所有反应都能进行完全。**可逆反应**的根本特征是反应的正逆两个方向**在相同条件下可同时发生**，反应不能进行到"彻底"，而是趋向于一个**动态平衡**状态。
Not all reactions proceed to completion. **Reversible reactions** are fundamentally characterized by the fact that the forward and reverse directions **can occur simultaneously under the same conditions**; the reaction does not go to "completion" but instead tends toward a **dynamic equilibrium** state.
用符号 $\rightleftharpoons$ 表示可逆性，这与通常反应箭头 $\rightarrow$ 有本质区别：
- $\rightarrow$：反应**几乎完全**向右进行，反应物几乎耗尽
- $\rightleftharpoons$：反应**双向进行**，反应物和产物共存
The symbol $\rightleftharpoons$ represents reversibility, which is fundamentally different from the usual reaction arrow $\rightarrow$:
- $\rightarrow$: The reaction proceeds **almost completely** to the right; reactants are nearly exhausted
- $\rightleftharpoons$: The reaction proceeds **in both directions**; reactants and products coexist
可逆性的微观本质：当产物分子的能量状态足够接近反应物时，产物分子间的碰撞也足以触发逆向反应，即逆反应的活化能不是无限大。
The microscopic essence of reversibility: when the energy state of the product molecules is sufficiently close to that of the reactants, collisions between product molecules can also trigger the reverse reaction — i.e., the activation energy for the reverse reaction is not infinitely large.

### 6.3.2 动态平衡的严格定义 (The Rigorous Definition of Dynamic Equilibrium)
**封闭系统 (Closed System)** 中，物质不能逸出或进入，但能量可交换。
In a **closed system**, matter cannot enter or escape, but energy can be exchanged.
当系统达到**平衡**时，同时满足：
When the system reaches **equilibrium**, both of the following are simultaneously satisfied:
$$\text{Rate}_{\text{forward}} = \text{Rate}_{\text{reverse}}$$
且
and
$$[\text{Reactants}] = \text{constant}, \quad [\text{Products}] = \text{constant}$$
**动态平衡**≠**静态平衡**。在微观层面：
- 正逆反应**仍在持续进行**
- 只是两者的**净效应为零**
- 单位时间内，正向反应消耗的反应物分子数 = 逆向反应生成的反应物分子数
**Dynamic equilibrium** ≠ **static equilibrium**. At the microscopic level:
- The forward and reverse reactions **are still ongoing**
- Only the **net effect is zero**
- In any unit of time, the number of reactant molecules consumed by the forward reaction equals the number of reactant molecules regenerated by the reverse reaction

### 6.3.3 Le Chatelier 原理的深层逻辑 (The Deep Logic of Le Chatelier's Principle)
Le Chatelier 原理可表述为：
Le Chatelier's Principle can be stated as:
$$ \text{系统受扰动} \rightarrow \text{向抵消扰动方向移动} \rightarrow \text{达到新平衡} $$
这个原理实质上是**热力学第二定律**在化学平衡中的体现——系统总是趋向于**最小化外界干预的影响**。
This principle is essentially a manifestation of the **Second Law of Thermodynamics** in chemical equilibrium — the system always tends to **minimize the impact of external intervention**.
#### （1）温度变化 — 能量层面的扰动
#### (1) Temperature Change — Perturbation at the Energy Level
温度的本质是粒子的平均动能。升温相当于向系统**注入能量**。
The essence of temperature is the average kinetic energy of particles. Raising the temperature is equivalent to **injecting energy** into the system.
对于可逆反应：
- **放热方向** (exothermic, $\Delta H < 0$)：释放能量
- **吸热方向** (endothermic, $\Delta H > 0$)：吸收能量
For a reversible reaction:
- **Exothermic direction** ($\Delta H < 0$): releases energy
- **Endothermic direction** ($\Delta H > 0$): absorbs energy
当系统被加热（注入能量），系统通过**偏向吸收能量的方向**来消耗多余能量，即向**吸热方向**移动。反之，降温时系统向**放热方向**移动，释放更多能量以补偿损失。
When the system is heated (energy is injected), the system **consumes excess energy by shifting toward the direction that absorbs energy**, i.e., toward the **endothermic direction**. Conversely, when cooled, the system shifts toward the **exothermic direction**, releasing more energy to compensate for the loss.
$$\text{升温} \rightarrow \text{平衡向吸热方向移动} (\Delta H > 0)$$
$$\text{降温} \rightarrow \text{平衡向放热方向移动} (\Delta H < 0)$$
#### （2）压强变化 — 体积/分子数维度的扰动
#### (2) Pressure Change — The Volume/Molecule Number Dimension
对于气体反应，改变压强本质上是改变系统的**体积约束**。
For gas reactions, changing pressure is fundamentally about changing the **volume constraint** on the system.
设反应为：$$aA(g) + bB(g) \rightleftharpoons cC(g) + dD(g)$$
Consider the reaction: $$aA(g) + bB(g) \rightleftharpoons cC(g) + dD(g)$$
定义气体分子数变化：$$\Delta n_g = (c+d) - (a+b)$$
Define the change in the number of gas molecules: $$\Delta n_g = (c+d) - (a+b)$$
- 若 $\Delta n_g < 0$：正向反应**气体分子数减少**
- 若 $\Delta n_g > 0$：正向反应**气体分子数增加**
- 若 $\Delta n_g = 0$：气体分子数不变
- If $\Delta n_g < 0$: the forward reaction **decreases the number of gas molecules**
- If $\Delta n_g > 0$: the forward reaction **increases the number of gas molecules**
- If $\Delta n_g = 0$: the number of gas molecules does not change
**增压**时：系统通过偏向**气体分子数更少**的方向来减小压强——在体积压缩的条件下，减少分子数可降低压强。
**When pressure is increased**: the system shifts toward the direction with **fewer gas molecules** to reduce the pressure — under compression, decreasing the number of molecules lowers the pressure.
**减压**时：系统向**气体分子数更多**的方向移动——增大体积使更多分子有空间活动。
**When pressure is decreased**: the system shifts toward the direction with **more gas molecules** — increasing volume gives more molecules space to move.
**重要注意**：若反应前后气体分子数相等（$\Delta n_g = 0$），压强变化**不影响**平衡位置。
**Important note**: if the number of gas molecules is equal before and after the reaction ($\Delta n_g = 0$), a change in pressure **does not affect** the equilibrium position.
#### （3）浓度变化 — 物质比例的扰动
#### (3) Concentration Change — Perturbation of Material Proportions
增加某物质浓度 = 打破该物质的平衡浓度，使反应在**消耗该物质**的方向上速率增大，直到重新建立平衡时的浓度比满足平衡常数。
Increasing the concentration of a substance = disrupting the equilibrium concentration of that substance, causing the rate of the reaction that **consumes that substance** to increase, until the concentration ratio at the new equilibrium once again satisfies the equilibrium constant.
$$K_c = \frac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b}$$
$K_c$ 的数值在**给定温度下是常数**。改变单个物质的浓度时，为了使分数值恢复到 $K_c$，系统必须调整各物质的浓度。
The value of $K_c$ is a **constant at a given temperature**. When the concentration of a single substance is changed, the system must adjust the concentrations of all substances to restore the fraction to $K_c$.
#### （4）催化剂的作用边界
#### (4) The Boundary of a Catalyst's Role
催化剂**同时且等量**降低正逆反应的活化能，因此同时等比例加快正逆反应速率。它帮助系统**更快达到平衡**，但**不改变平衡位置**（即不改变平衡常数 $K_c$ 和各物质的平衡浓度比例）。
Catalysts **simultaneously and equally** lower the activation energies of both forward and reverse reactions, thus proportionally accelerating both forward and reverse rates. They help the system **reach equilibrium faster**, but **do not change the equilibrium position** (i.e., they do not change the equilibrium constant $K_c$ or the equilibrium concentration ratios of substances).

### 6.3.4 哈伯法（Haber Process）与接触法（Contact Process）的深层原理 (The Deep Principles of the Haber Process and Contact Process)
这两个工业过程是**速率与平衡博弈**的经典案例。
These two industrial processes are classic examples of the **trade-off between rate and equilibrium**.
#### 哈伯法
#### The Haber Process
$$\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g) \quad \Delta H = -92 \text{ kJ/mol}$$
**平衡分析（热力学）**：
- 放热反应 ($\Delta H < 0$)：低温有利于 $\text{NH}_3$ 产率（向放热方向移动）
- $\Delta n_g = 2 - (1+3) = -2$：高压有利于 $\text{NH}_3$ 产率（向气体分子数减少的方向移动）
**Equilibrium Analysis (Thermodynamics)**:
- Exothermic reaction ($\Delta H < 0$): low temperature favors $\text{NH}_3$ yield (shifts toward exothermic direction)
- $\Delta n_g = 2 - (1+3) = -2$: high pressure favors $\text{NH}_3$ yield (shifts toward direction with fewer gas molecules)
**速率分析（动力学）**：
- 低温 $\rightarrow$ 反应速率极慢，达到平衡需极长时间（不经济）
- 高温 $\rightarrow$ 速率加快，但平衡向逆反应方向移动（产率降低）
- 高压 $\rightarrow$ 加快速率且有利于产率，但设备成本和安全风险增加
**Rate Analysis (Kinetics)**:
- Low temperature $\rightarrow$ reaction rate is extremely slow; reaching equilibrium takes too long (uneconomical)
- High temperature $\rightarrow$ rate increases, but equilibrium shifts toward the reverse reaction (yield decreases)
- High pressure $\rightarrow$ increases rate and favors yield, but equipment costs and safety risks increase
**条件选择的博弈逻辑**：
- **450°C**：折中温度——既保证足够快的反应速率，又维持尚可的产率（~15% 转化率）
- **200 atm**：高压推动平衡向氨方向移动，同时加快速率（但不过高以避免极端安全风险）
- **铁催化剂**：降低 $E_a$，加速达到平衡，使较低温度下的反应成为可能
- **循环工艺**：未反应的 $\text{N}_2$ 和 $\text{H}_2$ 被回收再利用，不断分离出 $\text{NH}_3$ 使平衡持续向右移动（通过勒夏特列原理中"移走产物"的策略）
**The Logic of Condition Selection**:
- **450°C**: a compromise temperature — ensures a sufficiently fast reaction rate while maintaining an acceptable yield (~15% conversion)
- **200 atm**: high pressure pushes equilibrium toward ammonia and also increases rate (but not excessively high to avoid extreme safety risks)
- **Iron catalyst**: lowers $E_a$, accelerates reaching equilibrium, making the reaction feasible at lower temperatures
- **Recycling process**: unreacted $\text{N}_2$ and $\text{H}_2$ are recovered and reused; $\text{NH}_3$ is continuously removed to keep the equilibrium shifting to the right (the Le Chatelier strategy of "removing products")
#### 接触法
#### The Contact Process
$$2\text{SO}_2(g) + \text{O}_2(g) \rightleftharpoons 2\text{SO}_3(g) \quad \Delta H = -196 \text{ kJ/mol}$$
**平衡分析**：
- 强放热 ($\Delta H = -196 \text{ kJ/mol}$)：低温有利于 $\text{SO}_3$ 产率
- $\Delta n_g = 2 - (2+1) = -1$：高压有利于 $\text{SO}_3$ 产率
**Equilibrium Analysis**:
- Strongly exothermic ($\Delta H = -196 \text{ kJ/mol}$): low temperature favors $\text{SO}_3$ yield
- $\Delta n_g = 2 - (2+1) = -1$: high pressure favors $\text{SO}_3$ yield
**条件选择**：
- **450°C**：与哈伯法类似的折中策略
- **2 atm（低压）**：相比哈伯法，此处采用低压而非高压。原因在于：
  1. 即使在常压下，$\text{SO}_2$ 到 $\text{SO}_3$ 的转化率已可达 95% 以上（平衡常数在 450°C 时已很大）
  2. 高压增加了设备成本且收益甚微
  3. 后续步骤中，$\text{SO}_3$ 溶于 $\text{H}_2\text{SO}_4$ 生成发烟硫酸，不断移走产物使平衡进一步右移
- **$\text{V}_2\text{O}_5$ 催化剂**：降低活化能，使反应在可接受的温度下顺利进行
**Condition Selection**:
- **450°C**: similar compromise strategy to the Haber process
- **2 atm (low pressure)**: unlike the Haber process, low pressure is used here. Reasons:
  1. Even at atmospheric pressure, the conversion of $\text{SO}_2$ to $\text{SO}_3$ already exceeds 95% (the equilibrium constant at 450°C is already large)
  2. High pressure increases equipment costs with negligible benefit
  3. In the subsequent step, $\text{SO}_3$ is dissolved in $\text{H}_2\text{SO}_4$ to form oleum; continuously removing the product further shifts equilibrium to the right
- **$\text{V}_2\text{O}_5$ catalyst**: lowers activation energy, allowing the reaction to proceed at an acceptable temperature
**安全性考量**：$\text{SO}_2$ 是有毒气体，$\text{SO}_3$ 腐蚀性极强，设备密封和安全防护是关键。$\text{SO}_3$ 不能直接溶于水（会形成酸雾，腐蚀设备），而是溶于浓硫酸中形成发烟硫酸。
**Safety considerations**: $\text{SO}_2$ is a toxic gas; $\text{SO}_3$ is highly corrosive. Equipment sealing and safety protection are critical. $\text{SO}_3$ cannot be dissolved directly in water (it forms an acid mist that corrodes equipment); instead, it is dissolved in concentrated sulfuric acid to form oleum.

## 6.4 氧化还原反应（Redox）— 电子转移的宇宙语言 (Redox Reactions — The Universal Language of Electron Transfer)

### 6.4.1 氧化还原的三重定义体系 (The Triple Definition System of Redox)
氧化还原可以沿着**概念发展的历史脉络**分为三个层次，每个层次逐步深入本质：
Redox can be understood along the **historical development of concepts** in three levels, each progressively penetrating deeper into the essence:

| 层次 | 氧化 | 还原 | 适用范围 |
|------|------|------|---------|
| **第一层**（氧的得失） | 获得氧 | 失去氧 | 仅限于涉及氧的反应 |
| **第二层**（电子转移） | 失去电子 | 获得电子 | 所有涉及电子转移的反应 |
| **第三层**（氧化数变化） | 氧化数增加 | 氧化数降低 | **普适**（包含一切情况） |

| Level | Oxidation | Reduction | Scope |
|-------|-----------|-----------|-------|
| **Level 1** (oxygen gain/loss) | Gain of oxygen | Loss of oxygen | Limited to reactions involving oxygen |
| **Level 2** (electron transfer) | Loss of electrons | Gain of electrons | All reactions involving electron transfer |
| **Level 3** (oxidation number change) | Increase in oxidation number | Decrease in oxidation number | **Universal** (covers all cases) |
这三层不是互相矛盾的，而是**逐层递进、逐层统摄**的关系。第三层（氧化数）是最强大的工具，因为：
1. 它不依赖于"电子转移是否明确"——在共价键反应中电子并未完全转移，但氧化数仍可定义
2. 它可以识别各种类型反应的氧化还原本质
These three levels are not contradictory; they are **progressively more encompassing** relationships. Level 3 (oxidation numbers) is the most powerful tool because:
1. It does not depend on whether "electron transfer is explicit" — in covalent bond reactions, electrons are not completely transferred, but oxidation numbers can still be assigned
2. It can identify the redox nature of various types of reactions

### 6.4.2 氧化数的确定规则（完整版） (The Complete Rules for Determining Oxidation Numbers)
氧化数（Oxidation Number / Oxidation State）是一个**形式电荷**的分配工具，并非真实电荷。
Oxidation Number (Oxidation State) is a **formal charge** assignment tool, not a real charge.
**规则体系**：
**Rule System**:
**规则1**：单质中元素的氧化数 = $0$。无论单质分子中原子数多少（$\text{H}_2, \text{O}_2, \text{Fe}, \text{S}_8$），每个原子的氧化数均为 $0$。
**Rule 1**: The oxidation number of an element in its elemental form = $0$. Regardless of the number of atoms in the elemental molecule ($\text{H}_2, \text{O}_2, \text{Fe}, \text{S}_8$), the oxidation number of each atom is $0$.
**规则2**：单原子离子的氧化数 = 离子电荷数。如 $\text{Na}^+ = +1$，$\text{Cl}^- = -1$，$\text{Mg}^{2+} = +2$。
**Rule 2**: The oxidation number of a monatomic ion = the charge on the ion. e.g., $\text{Na}^+ = +1$, $\text{Cl}^- = -1$, $\text{Mg}^{2+} = +2$.
**规则3**：化合物中所有原子氧化数的**代数和 = $0$**（电中性原理）。
**Rule 3**: The **sum** of the oxidation numbers of all atoms in a compound = $0$ (electroneutrality principle).
**规则4**：多原子离子中所有原子氧化数的**代数和 = 离子电荷**。
**Rule 4**: The **sum** of the oxidation numbers of all atoms in a polyatomic ion = the charge on the ion.
**规则5**（优先级规则）：某些元素的氧化数在化合物中相对固定：
- **氟**始终为 $-1$（电负性最大的元素）
- **氧**通常为 $-2$（与氟结合时为 $+2$，过氧化物中为 $-1$）
- **氢**通常为 $+1$（金属氢化物中为 $-1$，如 $\text{NaH}$）
**Rule 5** (Priority Rules): Certain elements have relatively fixed oxidation numbers in compounds:
- **Fluorine** is always $-1$ (the most electronegative element)
- **Oxygen** is usually $-2$ ($+2$ when combined with fluorine, $-1$ in peroxides)
- **Hydrogen** is usually $+1$ ($-1$ in metal hydrides, e.g., $\text{NaH}$)
**规则6**：主族元素的最高正氧化数通常等于其**族数**。
**Rule 6**: The highest positive oxidation number of a main group element usually equals its **group number**.

### 6.4.3 核心方程记忆法 (Core Mnemonic Framework for Electron Transfer in Redox)
氧化还原中电子转移的总框架：
$$\text{Loss of Electrons} = \text{Oxidation} \quad (\text{LEO})$$
$$\text{Gain of Electrons} = \text{Reduction} \quad (\text{GER})$$
$$\text{Loss of Electrons} = \text{Oxidation} \quad (\text{LEO})$$
$$\text{Gain of Electrons} = \text{Reduction} \quad (\text{GER})$$
i.e., **LEO the Lion says GER**.
即 **LEO the Lion says GER**。
Expressing electron transfer in **half-reactions**:
在**半反应**中表达电子转移：
**Oxidation half-reaction** (anode):
**氧化半反应**（阳极）：
$$\text{Reduced form} \rightarrow \text{Oxidised form} + ne^-$$
$$\text{Reduced form} \rightarrow \text{Oxidised form} + ne^-$$
**Reduction half-reaction** (cathode):
**还原半反应**（阴极）：
$$\text{Oxidised form} + ne^- \rightarrow \text{Reduced form}$$
$$\text{Oxidised form} + ne^- \rightarrow \text{Reduced form}$$

### 6.4.4 氧化剂与还原剂的本质 (The Essence of Oxidising and Reducing Agents)
$$ \text{Oxidising Agent (Oxidant)} + ne^- \rightarrow \text{Reduced Form} $$
$$ \text{Reducing Agent (Reductant)} \rightarrow \text{Oxidised Form} + ne^- $$
**氧化剂**是**电子受体**——它本身就**被还原**。一个物质的氧化能力的强弱取决于其**获得电子的倾向**。
An **oxidising agent** is an **electron acceptor** — it itself **gets reduced**. The oxidizing ability of a substance depends on its **tendency to gain electrons**.
**还原剂**是**电子供体**——它本身就**被氧化**。一个物质的还原能力的强弱取决于其**失去电子的倾向**。
A **reducing agent** is an **electron donor** — it itself **gets oxidised**. The reducing ability of a substance depends on its **tendency to lose electrons**.
关键概念链：
- 氧化剂+电子$\rightarrow$被还原产品
- 还原剂$\rightarrow$被氧化产品+电子
- 在反应中：**氧化剂使另一物质氧化**，**自身被还原**；**还原剂使另一物质还原**，**自身被氧化**。
Key conceptual chain:
- Oxidising agent + electrons $\rightarrow$ reduced product
- Reducing agent $\rightarrow$ oxidised product + electrons
- In a reaction: **the oxidising agent oxidises another substance** and **is itself reduced**; **the reducing agent reduces another substance** and **is itself oxidised**.
$$ \text{Oxidising agent (OA): } \text{OA} \xrightarrow{\text{receives } e^-} \text{reduced} $$
$$ \text{Reducing agent (RA): } \text{RA} \xrightarrow{\text{loses } e^-} \text{oxidised} $$

### 6.4.5 常见氧化剂与还原剂的显色反应 (Color Changes of Common Oxidising and Reducing Agents)
**酸性高锰酸钾 ($\text{KMnO}_4$ / $\text{H}^+$)**：
- 紫色 $\text{MnO}_4^- \rightarrow$ 无色 $\text{Mn}^{2+}$
- $\text{Mn}$ 的氧化数从 $+7 \rightarrow +2$（降低5），被还原
- 高锰酸钾是**强氧化剂**
- 颜色变化：**紫色→无色**是氧化还原反应进行的明确指示
**Acidified potassium manganate(VII) ($\text{KMnO}_4$ / $\text{H}^+$)**:
- Purple $\text{MnO}_4^- \rightarrow$ colourless $\text{Mn}^{2+}$
- Mn oxidation number decreases from $+7 \rightarrow +2$ (decrease of 5), it is reduced
- Potassium manganate(VII) is a **strong oxidising agent**
- Color change: **purple $\rightarrow$ colourless** is a clear indication that a redox reaction has occurred
**碘化钾 ($\text{KI}$)**：
- 无色 $\text{I}^- \rightarrow$ 棕黄色 $\text{I}_2$
- I 的氧化数从 $-1 \rightarrow 0$（升高），被氧化
- 碘化钾是**还原剂**
- 颜色变化：**无色→棕黄色**指示反应发生
**Potassium iodide ($\text{KI}$)**:
- Colourless $\text{I}^- \rightarrow$ yellow-brown $\text{I}_2$
- I oxidation number increases from $-1 \rightarrow 0$ (increase), it is oxidised
- Potassium iodide is a **reducing agent**
- Color change: **colourless $\rightarrow$ yellow-brown** indicates the reaction has occurred

## 6.5 工业化学平衡应用（一）：哈伯法合成氨（Haber Process）


### 6.5.1 合成氨的化学意义与历史地位

哈伯法（Haber Process）是人类历史上最重要的工业化学反应之一。由德国化学家 **Fritz Haber** 于 1909 年发明，后由 **Carl Bosch** 实现工业化放大（因此也称为 **Haber-Bosch 法**）。这一工艺使得大气中取之不尽的氮气可以被"固定"为氨——制造化肥、炸药和无数其他化工产品的起点。据估计，当今世界约 50% 的人口依赖哈伯法生产的氮肥来维持食物供应。

核心反应：

$$\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g) \quad \Delta H = -92 \text{ kJ/mol}$$


### 6.5.2 反应热力学分析

**焓变特征**：正向反应放热（$\Delta H < 0$），逆向反应吸热。这意味着：
- 低温有利于正向反应（放热方向）——增大平衡产率
- 高温有利于逆向反应（吸热方向）——降低平衡产率

**气体分子数变化**：

$$\Delta n_g = 2 - (1 + 3) = -2$$

正向反应使气体分子数从 4 mol 减至 2 mol。因此：
- 高压有利于正向反应（气体分子数减少的方向）——增大平衡产率
- 低压有利于逆向反应

**平衡常数表达式**：

$$K_c = \frac{[\text{NH}_3]^2}{[\text{N}_2][\text{H}_2]^3}$$

在给定温度下 $K_c$ 为定值。对于放热反应，$K_c$ 随温度升高而减小（平衡向逆反应方向移动）。


### 6.5.3 工艺条件的选择——速率与产率的博弈

哈伯法是一个**速率与平衡产率相互矛盾**的经典案例，工业条件的最终选择体现了深刻的工程智慧。

**温度：450°C**

这是最关键的**折中 (Compromise)**：

| 考虑因素 | 低温（如 200°C） | 高温（如 600°C） |
|---------|---------------|---------------|
| 平衡产率 | **高**（放热反应，低温有利） | **低** |
| 反应速率 | **极慢**（活化能门槛高） | **快** |
| 催化剂活性 | 铁催化剂活性不足 | 催化剂正常工作 |

450°C 的选择是：
- 足够高，使反应速率达到经济可行的水平（配合铁催化剂）
- 足够高，使铁催化剂处于最佳活性温度窗口
- 不过高，以保留可接受的平衡产率（约 15-20% 单程转化率）

**压强：200 atm（约 20000 kPa）**

高压选择的原因：
- 正向反应气体分子数减少 → 高压极有利于提高产率
- 在实际工业中，压强并非越高越好：
  - 过高压强（>300 atm）会使设备建造成本和维护成本急剧升高
  - 管道、反应器壁厚需要大幅增加
  - 安全风险增大（氢气在高压下尤其危险）
- 200 atm 是**工程经济性与产率提升的最佳平衡点**

**催化剂：铁（Fe）**

- 纯铁本身催化活性有限，工业中使用**多组分促进铁催化剂**——将氧化铁 ($\text{Fe}_3\text{O}_4$) 与少量 $\text{K}_2\text{O}$、$\text{Al}_2\text{O}_3$、$\text{CaO}$ 等促进剂混合后，在反应条件下被 $\text{H}_2$ 还原为具有高表面积的多孔 $\alpha$-Fe 晶粒
- $\text{K}_2\text{O}$ 作为**电子促进剂 (Electronic Promoter)**——向铁原子提供电子密度，增强 $\text{N}_2$ 在铁表面的吸附和解离
- $\text{Al}_2\text{O}_3$ 作为**结构促进剂 (Structural Promoter)**——防止铁晶粒在高温下烧结长大，维持高比表面积

催化剂**不改变平衡位置**，只降低活化能，加快达到平衡的速率。


### 6.5.4 原料来源

**氮气 ($\text{N}_2$)**：来自**空气**。通过**分馏液态空气 (Fractional Distillation of Liquid Air)** 获得——将空气压缩、冷却至约 $-200^\circ\text{C}$ 使其液化，然后利用氮气和氧气的沸点差异（$\text{N}_2$ 沸点 $-196^\circ\text{C}$，$\text{O}_2$ 沸点 $-183^\circ\text{C}$）进行分馏分离。

**氢气 ($\text{H}_2$)**：主要来自**甲烷的蒸汽重整 (Steam Reforming of Methane)**：

$$\text{CH}_4(g) + \text{H}_2\text{O}(g) \rightarrow \text{CO}(g) + 3\text{H}_2(g)$$

随后一氧化碳与水蒸气进一步反应（水煤气变换反应）：

$$\text{CO}(g) + \text{H}_2\text{O}(g) \rightarrow \text{CO}_2(g) + \text{H}_2(g)$$

$\text{CO}_2$ 通过碱性溶液洗涤去除。


### 6.5.5 工艺循环与产物分离

由于单程转化率仅约 15-20%，工业生产采用**循环工艺 (Recycle Process)**：
1. 反应后气体混合物（含 $\text{NH}_3$、未反应的 $\text{N}_2$、$\text{H}_2$）通过**冷却**使氨液化（氨的沸点为 $-33^\circ\text{C}$，远高于 $\text{N}_2$ 和 $\text{H}_2$）
2. 液态氨被分离收集
3. 未反应的 $\text{N}_2$ 和 $\text{H}_2$ 被**回收并重新送入反应器**，与新鲜原料气混合，继续反应

这种循环设计使总转化率接近 **98%**，大大提高了原料利用效率。

---


## 6.6 工业化学平衡应用（二）：接触法制造硫酸（Contact Process）


### 6.6.1 硫酸的工业重要性

硫酸 ($\text{H}_2\text{SO}_4$) 是化学工业中**产量最大**的基础化工原料，被称为"化学工业之母"。它广泛应用于化肥生产（磷酸盐肥料）、石油精炼、金属处理、染料、洗涤剂、合成纤维等几乎所有化工领域。一个国家的硫酸产量往往被视为其化工发展水平的标志。

接触法通过三个连续阶段将硫转化为硫酸。核心的可逆平衡步骤在第二阶段。


### 6.6.2 第一阶段：二氧化硫的生成

硫在空气中燃烧（或焙烧硫化物矿石如黄铁矿 $\text{FeS}_2$）：

$$\text{S}(l) + \text{O}_2(g) \rightarrow \text{SO}_2(g) \quad \Delta H < 0 \text{（放热）}$$

这是不可逆反应，转化完全。生成的 $\text{SO}_2$ 气体经过**净化**（除去灰尘、砷化物等会使催化剂中毒的杂质）后进入第二阶段。


### 6.6.3 第二阶段：二氧化硫的催化氧化（核心平衡步骤）

$$\text{2SO}_2(g) + \text{O}_2(g) \rightleftharpoons 2\text{SO}_3(g) \quad \Delta H = -196 \text{ kJ/mol}$$

**热力学分析**：

- **焓变**：正向放热（$\Delta H < 0$），低温有利于提高产率
- **气体分子数变化**：$\Delta n_g = 2 - (2 + 1) = -1$，正向反应气体分子数减少，高压有利于提高产率

**工艺条件**：

**温度：450°C**——又一个速率与产率的折中：
- 低温（如 300°C）平衡产率更高（约 98%），但反应速率太慢
- 高温（如 600°C）反应快，但平衡产率极低（约 50%）
- 更重要的是，$\text{V}_2\text{O}_5$ 催化剂在约 450°C 时活性最高

**压强：约 2 atm（略高于常压）**

这是一个**看似反直觉**的选择。虽然高压在理论上有利于提高产率（$\Delta n_g < 0$），但工业中仅使用约 2 atm 的略高压力。原因在于：
- 即使在常压下，该反应的平衡产率在 450°C 时已经达到约 97-98%，高压带来的额外产率提升微乎其微
- 高压设备的建造和维护成本远大于那不到 2% 的额外产率收益
- 这是**经济效益压倒热力学理论**的典型案例——并非所有理论上有利的条件都值得在工业中实施

**催化剂：五氧化二钒 ($\text{V}_2\text{O}_5$)**

$\text{V}_2\text{O}_5$ 是一种**多相催化剂 (Heterogeneous Catalyst)**——催化剂为固态，反应物为气态。其催化机理涉及 $\text{V}^{5+}$ 和 $\text{V}^{4+}$ 之间的氧化态循环：

$$\text{SO}_2 + \text{V}_2\text{O}_5 \rightarrow \text{SO}_3 + \text{V}_2\text{O}_4$$

$$\text{V}_2\text{O}_4 + \frac{1}{2}\text{O}_2 \rightarrow \text{V}_2\text{O}_5$$

催化剂被 $\text{SO}_2$ 还原后又立即被 $\text{O}_2$ 重新氧化，使其在反应前后净化学组成不变。这种通过**中间氧化态变化**的催化机制在许多过渡金属氧化物催化剂中普遍存在。

$\text{V}_2\text{O}_5$ 相比铂（早期使用的催化剂）的优势：
- 成本远低于铂
- 不易被砷化物等杂质毒化（铂极易砷中毒失活）


### 6.6.4 第三阶段：三氧化硫的吸收

这是接触法中**最容易误解**的一个环节。三氧化硫不能直接通入水中制造硫酸，原因在于：

$$\text{SO}_3(g) + \text{H}_2\text{O}(l) \rightarrow \text{H}_2\text{SO}_4(aq)$$

这个反应**极度剧烈**，放热量极大，会使水瞬间汽化，形成难以收集的硫酸酸雾（微小液滴悬浮在气体中），无法有效回收。因此工业中采用以下间接路线：

**$\text{SO}_3$ 被浓硫酸吸收**：

$$\text{SO}_3(g) + \text{H}_2\text{SO}_4(l) \rightarrow \text{H}_2\text{S}_2\text{O}_7(l)$$

生成**发烟硫酸 (Oleum / Disulfuric acid)**。发烟硫酸是一种黏稠液体，可以安全地运输和储存。

随后，发烟硫酸被**小心地**用水稀释，生成硫酸：

$$\text{H}_2\text{S}_2\text{O}_7(l) + \text{H}_2\text{O}(l) \rightarrow 2\text{H}_2\text{SO}_4(l)$$

这两步的总效果仍然是 $\text{SO}_3 + \text{H}_2\text{O} \rightarrow \text{H}_2\text{SO}_4$，但通过分步操作将剧烈的反应热量分散在更大的液体体积中，避免了酸雾的生成。


### 6.6.5 工业催化剂总表（考试高频汇总）

| 反应/过程 | 催化剂 | 催化要点 |
|---|---|---|
| 哈伯法（合成氨） | **铁**（Fe，含少量助催化剂） | 降低活化能，使 400–450°C 下仍保持可接受的反应速率 |
| 接触法（SO₂ → SO₃） | **五氧化二钒**（V₂O₅） | 450°C 下加速 SO₂ 氧化 |
| 催化裂化（长链烷烃 → 短链） | **沸石/硅铝酸盐**（zeolite） | 酸性催化中心选择性断链，产率高于热裂化 |
| 双氧水分解（实验室演示） | **二氧化锰**（MnO₂） | 经典演示实验，MnO₂ 反应前后不消耗 |
| 汽车尾气催化转化器 | **铂/钯**（Pt / Pd） | CO + NOₓ → CO₂ + N₂，减少大气污染 |
| 乙烯水合制乙醇（工业） | **磷酸**（H₃PO₄，负载于硅藻土） | 与水合法配套，与发酵法互补 |
| 生物催化剂 | **酶**（enzyme） | 高效、专一、常温常压即可工作 |

**催化剂的两条铁律**（P1/P2 高频陷阱）：
- 催化剂**不改变平衡位置**（正逆反应被同等加速），只缩短达到平衡的时间 → **不提高平衡产率**
- 催化剂**不消耗、可回收**；用量只需少量（但并非不参与，而是参与后再生）


## ★ Topic 6 核心思想总结

化学反应这一主题构建了理解"反应如何进行"的完整体系：

| 维度 | 核心问题 | 核心答案 |
|------|---------|---------|
| **变化本质** | 物理变化 vs 化学变化 | 化学键是否断裂/形成 |
| **反应速率** | 反应有多快？为什么？ | 碰撞频率 × 有效碰撞比例，由浓度/温度/表面积/催化剂调控 |
| **化学平衡** | 反应能走多远？条件改变时如何？ | Le Chatelier 原理——系统向抵消扰动的方向移动 |
| **工业应用** | 如何将原理应用于生产？ | Haber 法（450°C, 200 atm, Fe）和接触法（450°C, 2 atm, V₂O₅）体现了速率-产率-成本的工程智慧 |
| **氧化还原** | 电子去了哪里？ | 氧化失电子，还原得电子；氧化数变化是普适判断标准 |

---


