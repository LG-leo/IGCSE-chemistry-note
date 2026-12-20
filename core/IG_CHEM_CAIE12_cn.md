# Topic 12: Experimental Techniques and Chemical Analysis — 深度原理扩展

---

## 学习顺序

> 说明：本笔记的小节号（如 12.1.2）为内部编号，与考纲条款号并不一一对应；各节实际对应的考纲条款见每节标题下的斜体标注。本文件与完整版（`supplement/IG_CHEM_CAIE12_cn.md`）共用同一套内部编号，**跳号不代表内容缺失**——§12.1.8–12.1.9、§12.2.5–12.2.6、§12.3.3、§12.3.5–12.3.6、§12.5.1、§12.5.6 属拓展／选读、背景或 Supplement，只收在完整版。

1. **Core · 从任务倒推仪器和方法。** 先认清要测的量、要回收的物质及能用来分离的性质。过滤后分别指出滤渣和滤液里有什么。
2. **Core · 把现象和结论分开。** 定性分析每项检验另取一份。分别记录逐滴加入时的沉淀颜色，以及试剂过量后发生的变化。色谱先认起点线，再比较同一张图上的斑点。

## 12.1 Experimental Design — 实验设计

### 12.1.1 实验测量的基础概念 (Fundamental Concepts of Experimental Measurements)
*考纲 12.1.1（Core）*

化学是一门**定量科学**，任何实验都离不开对物理量的精确测量。测量的本质是将待测物理量与一个**标准单位**进行比较。在化学实验中，最基本、最核心的可测量物理量包括：**时间 (time)**、**温度 (temperature)**、**质量 (mass)** 和 **体积 (volume)**。每个物理量的测量都对应着特定设计的仪器，而仪器的选择直接决定了测量结果的**精度 (precision)** 和**准确度 (accuracy)**。
Chemistry is a **quantitative science**, and every experiment relies on the precise measurement of physical quantities. The essence of measurement is comparing a quantity to be measured against a **standard unit**. In chemical experiments, the most fundamental and core measurable physical quantities include: **time**, **temperature**, **mass**, and **volume**. Each physical quantity corresponds to specifically designed instruments, and the choice of instrument directly determines the **precision** and **accuracy** of the measurement results.

### 12.1.2 时间测量仪器 (Time Measurement Instruments)
*考纲 12.1.1(a)（Core）*

**秒表 (Stop-watch)** 是化学动力学实验中最核心的时间测量工具。秒表的最小分度值（通常为 0.01 s 或 0.1 s）决定了测量的**分辨率 (resolution)**，但在实际操作中，人为反应延迟（通常在 0.2-0.3 s 之间）才是制约测量精度的主要因素。因此，当反应速率极快时，应当采用**数据采集器 (data logger)** 配合传感器进行自动计时，以消除人为误差。
**Stop-watches** are the most essential time-measuring tools in chemical kinetics experiments. The smallest scale division of a stop-watch (typically 0.01 s or 0.1 s) determines the **resolution** of the measurement. However, in practical operation, human reaction delay (typically between 0.2–0.3 s) is the main factor limiting measurement precision. Therefore, when reaction rates are very fast, **data loggers** with sensors should be used for automatic timing to eliminate human error.

### 12.1.3 温度测量仪器 (Temperature Measurement Instruments)
*考纲 12.1.1(b)（Core）*

**温度计 (Thermometer)** 的测温原理基于物质的热膨胀性质。常见的**液体玻璃温度计**利用汞或酒精的热胀冷缩——温度升高时，液体体积膨胀，沿毛细管上升；温度降低时，液体体积收缩，液柱下降。温度计的**量程 (range)** 和**分度值 (scale division)** 必须与实验需求匹配：
**Thermometers** operate on the principle of **thermal expansion** of substances. Common **liquid-in-glass thermometers** utilise the expansion of mercury or alcohol — when temperature rises, the liquid volume increases and the column rises along the capillary tube; when temperature falls, the liquid contracts and the column descends. The **range** and **scale division** of a thermometer must match the experimental requirements:
- **普通温度计**：量程 $-10^\circ\text{C}$ 至 $110^\circ\text{C}$，分度值 $1^\circ\text{C}$，适用于日常实验
- **Ordinary thermometer**: Range $-10^\circ\text{C}$ to $110^\circ\text{C}$, scale division $1^\circ\text{C}$, suitable for routine experiments
温度测量的一个核心原理是**热平衡 (thermal equilibrium)**——温度计必须与被测系统充分接触，直至两者的温度完全相同，此时读数才代表系统的真实温度。如果温度计从系统中取出后读数，由于环境温度的影响，读数将偏离真实值。
A core principle of temperature measurement is **thermal equilibrium** — the thermometer must be in full contact with the system being measured until the temperatures of both are identical. Only then does the reading represent the true temperature of the system. If the thermometer is read after being removed from the system, the reading will deviate from the true value due to the influence of the ambient temperature.
**温度校准**是一个不可忽略的问题。温度计的刻度基于**固定点校准法**——以水的冰点（$0^\circ\text{C}$）和沸点（$100^\circ\text{C}$，标准大气压下）作为两个基准点。如果温度计的读数在此两点处存在偏差，则所有测量值都需进行校正。
**Temperature calibration** is a non-negligible issue. Thermometer scales are based on the **fixed-point calibration method** — using the freezing point ($0^\circ\text{C}$) and boiling point ($100^\circ\text{C}$, under standard atmospheric pressure) of water as two reference points. If the thermometer reading deviates at these two points, all measured values require correction.

### 12.1.4 质量测量仪器 (Mass Measurement Instruments)
*考纲 12.1.1(c)（Core）*

**天平 (Balance)** 的测量原理经历了从机械到电子的演变。在 IGCSE 层面主要使用两种：
**Balances** have evolved from mechanical to electronic principles. At the IGCSE level, two main types are used:
**电子天平 (Electronic Balance / Digital Balance)** 将质量直接显示在数字读数屏上，分度值通常为 $0.01\,\text{g}$ 或 $0.001\,\text{g}$。
**Electronic Balances (Digital Balances)** display the mass directly on a digital readout. The scale division of an electronic balance is typically $0.01\,\text{g}$ or $0.001\,\text{g}$.
使用天平时必须理解以下原理：
- **校准 (Calibration)**：天平在使用前必须用标准砝码校准，因为重力加速度随地理位置而变化
- **水平调节 (Levelling)**：天平必须放置在水平台面上，否则重力分量会导致系统性误差
- **零点漂移 (Zero Drift)**：电子元器件受温度影响可能产生零点漂移，因此称量前必须先归零
- **误差传递 (Error Propagation)**：当使用"差量法"（称量反应前后的质量差，如测量 $\text{CO}_2$ 气体逸出量）时，两次称量的误差会叠加
When using a balance, the following principles must be understood:


- **Calibration**: The balance must be calibrated with standard masses before use because gravitational acceleration varies with geographical location
- **Levelling**: The balance must be placed on a level surface; otherwise, gravitational components will cause systematic errors
- **Zero Drift**: Electronic components may experience zero drift due to temperature effects, so the balance must be zeroed before each weighing
- **Error Propagation**: When using the "method of differences" (weighing before and after a reaction, e.g., measuring $\text{CO}_2$ gas release), the errors from two weighings are superimposed

### 12.1.5 体积测量仪器 (Volume Measurement Instruments)
*考纲 12.1.1(d)(e)(f)(g)（Core）*

体积测量是化学实验中最精细的操作环节，不同的仪器在设计原理上存在本质差异。
Volume measurement is one of the most precise operations in chemical experiments, with different instruments having fundamentally different design principles.
**滴定管 (Burette)**：
滴定管是用于精确**放出**可变体积液体的仪器，其设计基于以下原理：
- 细长的均匀玻璃管使得单位体积对应的液柱高度变化显著，从而提高读数精度
- **活栓 (stopcock)** 控制流速，可精确到一滴（约 $0.05\,\text{cm}^3$）
- 读数时需观察**弯月面 (meniscus)** 的最低点。水在玻璃中形成下凹弯月面，是因为**水与玻璃之间的附着力大于水分子之间的内聚力**，水沿管壁向上爬升（汞相反：内聚力大于附着力，形成上凸弯月面）
- 标准滴定管容量为 $50.00\,\text{cm}^3$，分度值为 $0.1\,\text{cm}^3$；读数记至 **0.05 cm³**（第二位小数为估读，取 0 或 5）
**Burette**:
A burette is an instrument for precisely **dispensing** variable volumes of liquid. Its design is based on the following principles:
- The slender, uniformly-bore glass tube ensures significant changes in liquid column height per unit volume, thereby improving reading precision
- The **stopcock** controls flow rate, with precision down to one drop (approximately $0.05\,\text{cm}^3$)
- Readings must be taken at the **lowest point of the meniscus**; water forms a concave meniscus because the **adhesive forces between water and glass are greater than the cohesive forces between water molecules**, so the water creeps up the glass wall (mercury is the opposite — cohesion beats adhesion, giving a convex meniscus)
- Standard burettes have a capacity of $50.00\,\text{cm}^3$ with a scale division of $0.1\,\text{cm}^3$; readings are recorded **to 0.05 cm³** (the second decimal place is estimated as 0 or 5)
$$\text{读取体积} = V_{\text{终}} - V_{\text{始}}$$
**容量移液管 (Volumetric Pipette)**：
移液管是用于精确**移取**固定体积液体的仪器。其原理是利用**虹吸作用**——当液体被吸入刻度线上方后，通过控制食指的密封程度使液面缓慢下降到刻度线，此时移液管内含有恰好标定体积的液体。释放时，液体依靠重力自然流出，残留在管尖的一小部分液体**不应吹出**，因为移液管在校准时已将这一残留量纳入考虑。常见规格有 $10.00\,\text{cm}^3$、$20.00\,\text{cm}^3$ 和 $25.00\,\text{cm}^3$。
**Volumetric Pipette**:
A volumetric pipette is an instrument for precisely **transferring** a fixed volume of liquid. Its principle utilises **siphoning action** — after liquid is drawn above the calibration mark, controlling the sealing of the fingertip allows the liquid level to slowly descend to the mark. At this point, the pipette contains precisely the calibrated volume. When released, the liquid flows out by gravity. The small amount remaining at the tip **must not be blown out**, because the pipette's calibration already accounts for this residual amount. Common sizes include $10.00\,\text{cm}^3$, $20.00\,\text{cm}^3$, and $25.00\,\text{cm}^3$.
**量筒 (Measuring Cylinder)**：
量筒用于粗略测量液体体积，其原理只是**几何关系**：量筒为等截面柱体，液体体积与液柱高度成正比（$V = \pi r^2 h$），因此可由刻度直读体积。量筒的分度值远大于滴定管和移液管，通常为 $1\,\text{cm}^3$ 或 $0.5\,\text{cm}^3$，适合不需要高精度的操作。使用时必须放置在水平台面上垂直读数，视线与弯月面最低点平齐（**视差消除**）。
**Measuring Cylinder**:
Measuring cylinders are used for approximate volume measurements. Their design is simply **geometry** — the tube has a uniform cross-section, so the volume of liquid is proportional to the height of the column ($V = \pi r^2 h$) and the volume can be read directly from the scale. The scale division of a measuring cylinder is much larger than that of a burette or volumetric pipette, typically $1\,\text{cm}^3$ or $0.5\,\text{cm}^3$, making it suitable for operations not requiring high precision. When in use, it must be placed on a level surface and read vertically, with the line of sight level with the lowest point of the meniscus (**parallax elimination**).
**气体注射器 (Gas Syringe)**：
气体注射器是专门用于测量**气体体积**的仪器。其核心结构是一个带有活塞的密封玻璃筒，当气体通过导管进入注射器时，推动活塞向外移动，通过刻度读取气体体积。气体注射器的最大优势在于可以在**密闭系统**中实时监控气体产生量，适用于反应速率研究。典型容量为 $100\,\text{cm}^3$ 或 $50\,\text{cm}^3$，分度值为 $1\,\text{cm}^3$。
**Gas Syringe**:
A gas syringe is a specialised instrument for measuring **gas volumes**. Its core structure is a sealed glass barrel with a plunger. When gas enters the syringe through tubing, it pushes the plunger outward, and the volume is read from the scale. The greatest advantage of the gas syringe is that it allows **real-time monitoring** of gas production within a **closed system**, making it suitable for reaction rate studies. Typical capacities are $100\,\text{cm}^3$ or $50\,\text{cm}^3$, with a scale division of $1\,\text{cm}^3$.
使用气体注射器时必须考虑**温度效应**——温度变化会使气体体积改变，即使物质总量 $n$ 不变。因此，在比较不同时间点的体积读数时，必须确保温度恒定，或进行温度校正。
If the temperature changes during the experiment, even if the amount of substance $n$ remains constant, the volume $V$ will change due to variations in $T$. Therefore, when comparing volume readings at different times, the temperature must be kept constant, or a temperature correction must be applied.

### 12.1.6 实验方案的优劣评价原则 (Principles for Evaluating Experimental Methods)
*考纲 12.1.2（Core）*

评价一个实验方法的优劣，需要从多个维度综合考量：
Evaluating the merits of an experimental method requires consideration from multiple dimensions:
**精度 (Precision)**：多次重复测量结果的**一致程度**，反映**随机误差**的大小。高精度意味着测量值之间的离散度小，但不一定接近真实值。
**Precision**: The **degree of consistency** among repeated measurements, reflecting the magnitude of **random errors**. High precision means small dispersion among measured values, but does not necessarily mean they are close to the true value.
**准确度 (Accuracy)**：测量值与**真实值**的接近程度，反映**系统误差**的大小。准确度高意味着测量值整体偏靠真实值。
**Accuracy**: The **degree of closeness** between measured values and the **true value**, reflecting the magnitude of **systematic errors**. High accuracy means the measured values are collectively close to the true value.
**可靠性 (Reliability)**：实验结果的**可重复性**。一个可靠的实验应当在不同时间、不同操作者手中得到一致的结果。
**Reliability**: The **reproducibility** of experimental results. A reliable experiment should yield consistent results at different times and when performed by different operators.
**有效性和适用性 (Validity and Suitability)**：实验方法是否真正测量到了它声称要测量的量，以及该方法是否适用于特定的实验条件（如温度范围、浓度范围、反应速率等）。
**Validity and Suitability**: Whether the experimental method truly measures what it claims to measure, and whether it is suitable for the specific experimental conditions (e.g., temperature range, concentration range, reaction rate, etc.).
**安全性 (Safety)**：实验过程中涉及的化学物质和操作步骤是否存在危险。
**Safety**: Whether the chemical substances and operational steps involved in the experiment present any hazards.
**经济性和时间效率 (Economic and Time Efficiency)**：实验的成本、耗时以及所需仪器设备的可获得性。
**Economic and Time Efficiency**: The cost, time required, and availability of necessary apparatus and equipment.
**具体仪器与方法的优缺点示例（考纲 12.1.2）**：

- **量筒 vs 滴定管 / 容量移液管**：量筒精度较低（±0.5 cm³），但读数快捷、适合粗略量取；滴定管精度高（±0.05 cm³），但需润洗、排气泡并读数两次，较费时且只能测可变体积；容量移液管移取固定体积最精确（±0.06 cm³），但只能量取标称的单一体积
- **电子天平 vs 机械天平**：电子天平读数直接、精度高（0.01 g 或 0.001 g）；机械天平精度较低，更依赖水平调节与校准
- **气体注射器 vs 量筒/排水集气**：气体注射器可在密闭系统中实时读取气体体积，但装置较贵、量程有限；排水集气/量筒较简单，但气体潮湿且不易连续实时读数
- **过滤 vs 倾析 (decanting)**：过滤能得到澄清滤液并回收固体，但速度较慢；倾析操作快捷，但固液分离不完全
- **水浴加热 vs 直接明火加热**：水浴加热受热均匀、更安全（适用于易燃液体），但升温较慢且温度上限受水的沸点限制

**答题示例**：问“如何改进装置使结果更准确？”——可答“用滴定管代替量筒”（use a burette instead of a measuring cylinder；参照 0620/61 May–June 2024 Q2(f)(iii)）。评价时要先指出原方法的误差来源，再给出更精确的替代仪器或方法。

**Examples of advantages and disadvantages of specific apparatus and methods (Syllabus 12.1.2)**:

- **Measuring cylinder vs burette / volumetric pipette**: a measuring cylinder is less precise (±0.5 cm³) but quick and suitable for rough volumes; a burette is precise (±0.05 cm³) but needs rinsing, bubble removal and two readings, and is slower; a volumetric pipette is the most precise for a fixed volume (±0.06 cm³) but delivers only one nominal volume
- **Electronic balance vs mechanical balance**: an electronic balance gives a direct, precise reading (0.01 g or 0.001 g); a mechanical balance is less precise and depends more on levelling and calibration
- **Gas syringe vs measuring cylinder / collection over water**: a gas syringe allows real-time readings in a closed system, but is more expensive and has a limited capacity; collection over water or a measuring cylinder is simpler, but the gas is damp and continuous real-time readings are difficult
- **Filtration vs decanting**: filtration gives a clear filtrate and recovers the solid, but is slower; decanting is quick but separation is incomplete
- **Water-bath heating vs direct heating**: a water bath heats evenly and is safer for flammable liquids, but heating is slower and the temperature is limited by the boiling point of water

**Answer example**: when asked "How can the apparatus be changed to give more accurate results?", a suitable answer is "use a burette instead of a measuring cylinder" (see 0620/61 May–June 2024 Q2(f)(iii)). Identify the source of error in the original method first, then give the more precise alternative.

### 12.1.7 溶液的基本概念 (Basic Concepts of Solutions)
*考纲 12.1.3(a)–(f)（Core）*

理解溶液相关术语的严格定义，是正确进行实验操作和数据分析的基础。
Understanding the strict definitions of solution-related terminology is a prerequisite for correct experimental operation and data analysis.
**溶剂 (Solvent)**：溶解其他物质的物质，通常是实验中用量最大的组分。在水溶液中，水是溶剂。溶剂的选择取决于**"相似相溶"原理 (like dissolves like)**——极性溶剂溶解极性溶质，非极性溶剂溶解非极性溶质。
**Solvent**: The substance that dissolves other substances, typically the component present in the largest quantity in an experiment. In aqueous solutions, water is the solvent. The choice of solvent is based on the **"like dissolves like" principle** — polar solvents dissolve polar solutes, and non-polar solvents dissolve non-polar solutes.
**溶质 (Solute)**：被溶解在溶剂中的物质。溶质可以是固体、液体或气体。当溶质溶解时，其粒子（分子或离子）被溶剂分子包围，这个过程称为**溶剂化 (solvation)**。
**Solute**: The substance that is dissolved in the solvent. Solutes can be solids, liquids, or gases. When a solute dissolves, its particles (molecules or ions) become surrounded by solvent molecules — a process called **solvation**.
**溶液 (Solution)**：溶质均匀分散在溶剂中形成的**均相混合物 (homogeneous mixture)**。溶液的组分在分子或离子水平上均匀混合，不产生相分离。
**Solution**: A **homogeneous mixture** formed by the uniform dispersion of a solute in a solvent. The components of a solution are mixed uniformly at the molecular or ionic level, with no phase separation.
**饱和溶液 (Saturated Solution)**：在**指定温度**下，溶剂中所能溶解的溶质达到**最大浓度**的溶液。此时，未溶解的溶质与已溶解的溶质之间建立了**动态平衡**：
**Saturated Solution**: A solution in which, at a **specified temperature**, the solvent has dissolved the **maximum concentration** of solute possible. At this point, a **dynamic equilibrium** is established between the undissolved solute and the dissolved solute:
$$\text{Solute (未溶解)} \rightleftharpoons \text{Solute (已溶解)}$$
这个平衡的本质是：溶质从固体表面溶解进入溶液的速率，等于溶质从溶液中回到固体表面的**结晶速率**。饱和浓度随温度变化——对于大多数固体，温度升高使溶解度增大。溶解度的定量表达为：
The essence of this equilibrium is that the rate at which solute dissolves from the solid surface equals the rate at which solute returns from the solution to the solid surface (**crystallisation rate**). The saturation concentration varies with temperature — for most solids, solubility increases with temperature. Solubility is expressed quantitatively as:
$$\text{Solubility} = \frac{\text{mass of solute (g)}}{\text{100 g solvent}} \quad \text{at a specified temperature}$$
**残留物 (Residue)**：经过蒸发、蒸馏、过滤等分离操作后**剩余**的物质。在过滤中，残留物是留在滤纸上的不溶性固体；在蒸发中，残留物是蒸干后剩下的固体。
**Residue**: The substance that **remains** after evaporation, distillation, filtration, or any similar separation process. In filtration, the residue is the insoluble solid retained on the filter paper; in evaporation, the residue is the solid left after the solvent has been boiled off.
**滤液 (Filtrate)**：通过过滤器后得到的澄清液体或溶液。滤液中含有所有能通过滤纸微孔的粒子——即溶剂和所有可溶性溶质。
**Filtrate**: The clear liquid or solution that has **passed through a filter**. The filtrate contains all particles capable of passing through the pores of the filter paper — i.e., the solvent and all soluble solutes.

## 12.2 Acid-Base Titrations — 酸碱滴定

### 12.2.1 滴定法的基本原理 (Fundamental Principles of Titration)
*考纲 12.2.1 / 12.2.2（Core）*

酸碱滴定是一种**定量分析技术 (quantitative analytical technique)**，其核心原理基于**中和反应 (neutralisation reaction)**：
Acid-base titration is a **quantitative analytical technique** whose core principle is based on the **neutralisation reaction**:
$$\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$$
滴定的本质是：将已知浓度的溶液（**滴定剂/titrant**）从滴定管中逐步加入到已知体积的未知浓度溶液中（**分析物/analyte**），通过观察**指示剂 (indicator)** 的颜色变化来确定反应恰好完全的那一刻——这一刻就是滴定所要瞄准的终点。
The essence of titration is: a solution of known concentration (the **titrant**) is gradually added from a burette to a known volume of a solution of unknown concentration (the **analyte**). By observing the colour change of an **indicator**, the moment when the reaction is just complete is identified — this is the point the titration is aiming at.

### 12.2.2 滴定装置的核心组件 (Core Components of the Titration Apparatus)
*考纲 12.2.1(a)(b)(c)（Core）*

**滴定管 (Burette)**：
滴定管的设计体现了几何精度与流体力学原理的结合。管身的均匀内径确保每单位高度对应的体积变化一致，从而将体积读数转化为线性位移进行测量。滴定管的精密刻度使得操作者可以精确控制加入液体的量，最小可达约 $0.05\,\text{cm}^3$（一滴）。读数时，必须将滴定管**垂直固定**在铁架台上，眼睛水平对齐弯月面最低点，以消除**视差 (parallax error)**。
**Burette**:
The design of the burette embodies a combination of geometric precision and fluid dynamics principles. The uniform internal diameter ensures that the volume change per unit height is consistent throughout, effectively converting volume measurements into linear displacement readings. The precision scale allows the operator to control the added liquid with great accuracy, down to approximately $0.05\,\text{cm}^3$ (one drop). When reading, the burette must be **vertically clamped** to a stand, with the eye level with the lowest point of the meniscus to eliminate **parallax error**.
**容量移液管 (Volumetric Pipette)**与**洗耳球 (Pipette Filler)**：
移液管通过精确的容积标定来保证取液精度。使用洗耳球吸取液体的过程中，必须遵守一个关键原则：**绝不能直接用嘴吸取**，这是出于安全考虑，防止酸、碱或有毒液体进入口腔。移液管的使用流程隐含了**润洗 (rinsing)** 原理——在正式取液前，先用待取液体润洗移液管 2-3 次，目的是除去管内残留的水分，避免稀释待测溶液。这一操作的物理原理是：残留水分会改变原溶液的浓度，破坏定量分析的基础。
**Volumetric Pipette and Pipette Filler**:
The volumetric pipette ensures precise liquid transfer through accurate volume calibration. When using a filler to draw up liquid, one crucial principle must be followed: **the mouth must never be used for pipetting**. This is a safety consideration to prevent acids, alkalis, or toxic liquids from entering the mouth. The procedure of using a pipette embodies the principle of **rinsing** — before drawing the test liquid, the pipette is rinsed 2–3 times with the liquid to be measured. The purpose is to remove residual water inside the pipette, preventing dilution of the test solution. The physical rationale is that residual water would alter the concentration of the original solution, undermining the basis of quantitative analysis.
**锥形瓶 (Conical Flask / Erlenmeyer Flask)**：
锥形瓶的设计具有特殊的功能性考量：其窄口设计在摇动时有效防止液体飞溅；锥形瓶底部宽阔，便于用磁力搅拌器搅拌或用手摇动，使滴定剂与分析物充分混合。滴定时应当在锥形瓶下方放置**白纸**，以便更清晰观察指示剂颜色变化。
**Conical Flask (Erlenmeyer Flask)** :
The conical flask has specific functional design considerations: its narrow neck effectively prevents liquid splashing during swirling; its wide base facilitates thorough mixing of the titrant and analyte, either by magnetic stirrer or manual swirling. During titration, a **white tile** should be placed under the conical flask to make the indicator colour change more clearly visible.

**指示剂 (Indicator)**：向锥形瓶中滴加 2-3 滴**合适的指示剂 (a suitable indicator)**，它通过颜色变化指示**终点 (end-point)**。滴定所用的“合适指示剂”需在终点附近有敏锐、单一的颜色突变，不能用颜色连续渐变的广谱指示剂（universal indicator）。
**Indicator**: 2–3 drops of a **suitable indicator** are added to the conical flask; it marks the **end-point** by a colour change. A suitable indicator for a titration must give a sharp, single colour change near the end-point; universal indicator is not suitable because it shows a continuous range of colours.

### 12.2.3 滴定指示剂的原理 (Principles of Titration Indicators)
*考纲 12.2.1(c) / 12.2.2（Core）*

酸碱指示剂本身是**弱有机酸或弱碱**，其分子结构在 **酸式 (HIn)** 与**碱式 (In$^-$)** 之间具有不同的颜色。这两种形式之间存在一个**质子转移平衡**：
Acid-base indicators are themselves **weak organic acids or bases**, whose molecular structures exhibit different colours between their **acid form (HIn)** and **base form (In$^-$)** . A **proton transfer equilibrium** exists between these two forms:
$$\text{HIn}(aq) \rightleftharpoons \text{H}^+(aq) + \text{In}^-(aq)$$
$$\text{颜色 A} \quad \quad \text{颜色 B}$$
根据 Le Chatelier 原理：
- 在酸性环境中（高 $[\text{H}^+]$），平衡向左移动，**颜色 A** 占主导
- 在碱性环境中（低 $[\text{H}^+]$），平衡向右移动，**颜色 B** 占主导
According to Le Chatelier's principle:
- In an acidic environment (high $[\text{H}^+]$), the equilibrium shifts left, and **Colour A** dominates
- In an alkaline environment (low $[\text{H}^+]$), the equilibrium shifts right, and **Colour B** dominates

### 12.2.4 滴定终点的判定 (Determining the End-Point)
*考纲 12.2.2（Core）*

**终点 (end-point)** 是指示剂发生颜色变化的那一刻——即实验上“反应恰好完全”的信号。终点的判定方式因指示剂类型而异：
The **end-point** is the moment when the indicator changes colour — the experimentally observed sign that the reaction is just complete. The method of determining the end-point varies depending on the type of indicator:
- **百里酚酞 (Thymolphthalein)**：在酸性溶液中无色，在碱性溶液中蓝色。碱滴入酸时，终点是从无色到第一次出现稳定的淡蓝色；酸滴入碱时，终点是蓝色刚好消失变为无色。
- **甲基橙 (Methyl orange)**：在酸性溶液中红色，在碱性溶液中黄色。碱滴入酸时，终点是从红色经橙色变为黄色；酸滴入碱时，颜色从黄色经橙色（橙红）变为红色。

**如何为给定滴定选择合适指示剂**：指示剂的变色范围必须落在**终点附近 pH 的突跃范围**内，这样颜色变化与反应恰好完全几乎同时发生；若变色范围落在突跃之外，颜色变化会早于或晚于反应终点，滴定体积即出错。广谱指示剂（universal indicator）不适合用于酸碱滴定：它在整个 pH 范围内连续呈现红→橙→黄→绿→蓝→紫等多种颜色，颜色变化过多且为渐变，没有单一、敏锐的突变终点，无法判断反应恰好完全的那一刻（参照 0620/43 Oct–Nov 2024 Q4(a)(ii)）。
- **Thymolphthalein**: Colourless in acidic solutions, blue in alkaline solutions. When alkali is added to acid, look for the first persistent pale blue; when acid is added to alkali, the end-point is when the blue just disappears and becomes colourless.
- **Methyl orange**: Red in acidic solutions, yellow in alkaline solutions. When alkali is added to acid, the end-point is from red through orange to yellow; when acid is added to alkali, the colour changes from yellow through orange (orange-red) to red.
**Choosing a suitable indicator**: the indicator must change colour **within the sharp pH change at the end-point** (the near-vertical section of the titration curve), so that the colour change and the complete reaction almost coincide. If the indicator changes outside that range, the colour change comes before or after the reaction is complete and the titre is wrong. Universal indicator is **not** a suitable indicator for a titration: it shows many colours (red → orange → yellow → green → blue → purple) continuously across the pH range, so there are too many colour changes and no single sharp end-point to show exactly when the reaction is complete (see 0620/43 Oct–Nov 2024 Q4(a)(ii)).
操作中的关键技巧：当接近终点时，应当 **"半滴半滴"地加入**滴定剂——先打开活栓让半滴液体挂在滴定管尖端，用锥形瓶内壁接触这半滴液体，再用洗瓶冲洗内壁并摇匀。这种操作大幅提高了终点的精确定位能力。
A key operational technique: when approaching the end-point, the titrant should be added **"half-drop by half-drop"** — first open the stopcock to let half a drop hang at the tip of the burette, touch this half-drop to the inner wall of the conical flask, then rinse the wall with deionised water and swirl. This operation significantly improves the precision of locating the end-point.

## 12.3 Chromatography — 色谱法

**先判读色谱图。** 同一张色谱图上，从铅笔起点线向上比较斑点的位置；未知样品若在两个不同高度各有一个斑点，说明至少有两种已分开的成分。参照 0620/21 May–June 2026 Q40。
**Interpret the chromatogram first.** Compare spot positions measured above the pencil baseline on the same chromatogram. An unknown with spots at two heights contains at least two separated components. See 0620/21 May–June 2026 Q40.

### 12.3.1 色谱分离的物理化学原理 (Physicochemical Principles of Chromatographic Separation)
*考纲 12.3.1（Core）；分配平衡等原理属拓展／选读*

色谱法是一类基于**组分在固定相与流动相之间分配差异**的分离技术。在 IGCSE 层面聚焦于**纸色谱 (paper chromatography)**，其核心原理涉及以下几个层面：
Chromatography is a class of separation techniques based on **differences in the distribution of components between a stationary phase and a mobile phase**. At the IGCSE level, the focus is on **paper chromatography**, whose core principles involve several layers:
**分配平衡 (Partition Equilibrium)**：
当一种物质溶解在溶剂中，溶剂作为**流动相 (mobile phase)** 沿**固定相 (stationary phase)**（滤纸纤维中吸附的水分）移动时，溶质分子在流动相与固定相之间建立**动态分配平衡**：
**Partition Equilibrium**:
When a substance dissolves in a solvent, and the solvent acts as the **mobile phase** moving along the **stationary phase** (water molecules adsorbed onto cellulose fibres of the filter paper), the solute molecules establish a **dynamic partition equilibrium** between the mobile and stationary phases:
$$\text{Solute}_{\text{(mobile phase)}} \rightleftharpoons \text{Solute}_{\text{(stationary phase)}}$$
这个平衡遵循**分配平衡 (Partition Equilibrium)** 的原理：
This equilibrium obeys the **partition law** (also known as the distribution law):
$$K = \frac{[\text{Solute}]_{\text{stationary phase}}}{[\text{Solute}]_{\text{mobile phase}}}$$
其中 $K$ 是**分配系数 (partition coefficient)**。$K$ 值越大的物质，倾向于更多地停留在固定相中，因此移动得越慢；$K$ 值越小的物质，倾向于更多地随流动相移动，因此移动得越快。
Where $K$ is the **partition coefficient**. Substances with larger $K$ values tend to remain more in the stationary phase and therefore move more slowly; substances with smaller $K$ values tend to move more with the mobile phase and therefore move more quickly.
**毛细作用 (Capillary Action)**：
溶剂沿滤纸向上移动的驱动力是**毛细作用**。当滤纸浸入溶剂时，溶剂分子与滤纸纤维之间的**附着力 (adhesion)** 大于溶剂分子之间的**内聚力 (cohesion)**，导致溶剂被"吸入"纤维的微小间隙中。毛细作用使溶剂沿纤维间隙上升。
**Capillary Action**:
The driving force for the upward movement of the solvent along the filter paper is **capillary action**. When the filter paper is immersed in the solvent, the **adhesive forces** between the solvent molecules and the paper fibres are greater than the **cohesive forces** between the solvent molecules themselves, causing the solvent to be "sucked" into the microscopic gaps between fibres.

### 12.3.2 纸色谱的操作原理 (Operational Principles of Paper Chromatography)
*考纲 12.3.1（Core）*

纸色谱的操作看似简单，实则每一步都基于特定的化学原理：
While the operation of paper chromatography may appear simple, each step is based on specific chemical principles:
**点的制备 (Spotting)**：
将待测样品溶液点在距滤纸底部约 1-2 cm 处的**起始线 (baseline)** 上。之所以不能用铅笔以外的工具划线，是因为墨水中的颜料本身会被溶剂溶解并迁移，干扰色谱结果。每次点样后必须等溶剂完全挥发再重复点样，以**浓缩**样品，提高后续检测的灵敏度。
**Spotting**:
The sample solution is spotted onto a **baseline** approximately 1–2 cm from the bottom of the filter paper. The reason a pencil (not ink) must be used for marking the baseline is that ink pigments themselves would dissolve in the solvent and migrate, interfering with the chromatographic results. After each spotting, the solvent must be allowed to fully evaporate before repeating the spotting, in order to **concentrate** the sample and improve subsequent detection sensitivity.
**展开 (Development)**：
将滤纸放入密闭的层析缸中，使溶剂液面低于起始线。这一条件的设置极其关键——如果溶剂液面高于起始线，样品将直接溶解在溶剂槽中而非被携带沿滤纸移动，分离便失去了意义。密闭环境的目的是使缸内空气被溶剂蒸气**饱和**，防止溶剂从滤纸中过度蒸发，确保流动相持续稳定地向上移动。
**Development**:
The filter paper is placed in a sealed chromatography tank, with the solvent level below the baseline. This condition is extremely critical — if the solvent level is above the baseline, the sample would directly dissolve into the solvent reservoir rather than being carried along the filter paper, rendering separation meaningless. The purpose of the sealed environment is to **saturate** the air inside the tank with solvent vapour, preventing excessive evaporation of solvent from the filter paper and ensuring the mobile phase continues to move upward steadily.
**分离的本质**：
**选读**　混合物中各组分沿着层析方向移动的距离不同，根本原因是各组分在固定相与流动相之间的**分配系数 $K$ 不同**。这一差异可以源于：
**The Essence of Separation**:
**Optional background** — The fundamental reason why different components in a mixture travel different distances along the chromatography direction is that each component has a **different partition coefficient $K$** between the stationary and mobile phases. This difference can originate from:
1. **极性差异**：极性越大的物质与固定相（极性水分子）的相互作用越强，因此移动距离较短
2. **分子大小**：较小的分子更容易溶解在流动相中并随其迁移
3. **氢键能力**：能与固定相形成氢键的基团（如 $-\text{OH}$）会减缓移动速度
1. **Polarity differences**: The more polar a substance, the stronger its interaction with the stationary phase (polar water molecules), resulting in shorter travel distance
2. **Molecular size**: Smaller molecules dissolve more readily in the mobile phase and migrate with it
3. **Hydrogen bonding ability**: Functional groups capable of hydrogen bonding with the stationary phase (e.g., $-\text{OH}$) slow down movement

### 12.3.4 纯物质与混合物的色谱鉴别 (Chromatographic Identification of Pure Substances and Mixtures)
*考纲 12.3.2(a)(b)（Core）*

在色谱图上：
- **纯物质**：在该条件下观察到一个斑点，符合纯物质的表现；不同组分也可能重叠
- **混合物**：产生**多个斑点**，每个斑点对应一个组分
- **未知物鉴定**：如果未知物与已知标准物在相同条件下出现相同高度的斑点（迁移距离相同），则可初步判断二者为同一物质
On a chromatogram:
- **Pure substance**: One spot is consistent with a pure substance under those conditions. Different compounds can overlap.
- **Mixture**: Produces **multiple spots**, each spot corresponding to one component
- **Unknown identification**: If an unknown substance and a known standard give spots at the same height (the same distance travelled) under identical conditions, they can be preliminarily identified as the same substance

**读图练习。** 基线为 0 cm，溶剂前沿在 6.0 cm。参照 A、B 分别在 2.4、4.2 cm，未知样品两处都有斑点。
**Read a chromatogram.** The baseline is at 0 cm and the solvent front is at 6.0 cm. Standards A and B have spots at 2.4 and 4.2 cm respectively. The unknown has a spot at both heights.

~~~text
6.0 cm |---------------------- solvent front
4.2 cm |          ●     ●
2.4 cm |    ●           ●
0.0 cm |---------------------- baseline
            A     B     ?
~~~

未知样品与 A、B 在同一条件下对齐，说明含有至少两种组分。
The unknown matches A and B under these conditions and contains at least two components.

## 12.4 Separation and Purification — 分离与纯化

**给每个目标安排一个出口。** 若乙醇中混有不溶于乙醇的 NaCl 和 ZnCO₃，先过滤并保留乙醇滤液。向滤渣加水溶解 NaCl，再过滤。第二次的滤渣是 ZnCO₃，洗涤后干燥。第二次的滤液含 NaCl，蒸去水得到固体。每次过滤都写清保留哪一部分。参照 0620/61 May–June 2024 Q4。
**Account for each desired product.** If ethanol contains solid NaCl and ZnCO₃, both insoluble in ethanol, filter first and keep the ethanol filtrate. Add water to the residue to dissolve NaCl, then filter again. Wash and dry the second residue to obtain ZnCO₃. Evaporate the water from the second filtrate to recover solid NaCl. Name the fraction you keep each time. See 0620/61 May–June 2024 Q4.

### 12.4.1 分离方法的物理化学基础 (Physicochemical Basis of Separation Methods)
*考纲 12.4.1 / 12.4.2（Core）；磁力分离属拓展／选读*

混合物分离的终极目标是将目标组分从其他物质中**纯化**出来。所有分离方法的本质都是利用混合物中各组分**物理性质**的差异，通过施加某种驱动力来实现空间上的分离。这些物理性质包括：**溶解度**、**沸点**、**粒径**、**密度**、**极性**、**挥发性**、**磁性** 和 **带电性** 等。
The ultimate goal of separating a mixture is to **purify** the target component from other substances. The essence of all separation methods is to exploit **differences in physical properties** among the components of a mixture by applying some driving force to achieve spatial separation. These physical properties include: **solubility**, **boiling point**, **particle size**, **density**, **polarity**, **volatility**, **magnetism**, and **electrical charge**, among others.

**选择方法的判据**：不溶性固体与液体分离 → **过滤**；从溶液中回收已溶解的固体 → **结晶**；沸点相差较大（经验上约 $\geq 40\,^\circ\text{C}$，为经验规则，非考纲数值）的两种液体 → **简单蒸馏**；沸点相近的两种液体 → **分馏**；某一组分可溶于选定溶剂 → **用合适溶剂溶解**。
**Choosing the method**: insoluble solid from a liquid → **filtration**; a dissolved solid recovered from its solution → **crystallisation**; two liquids with a large boiling-point difference (about $40\,^\circ\text{C}$ or more — a working rule, not a syllabus figure) → **simple distillation**; two liquids with close boiling points → **fractional distillation**; one component soluble in a chosen solvent → **dissolving in a suitable solvent**.
**磁力分离（Magnetic Separation）**（拓展／选读 / Extension (optional)；考纲 12.4.1 仅列 (a)–(e) 五种方法）：利用组分的**磁性差异**进行分离的方法。铁、镍、钴（及其合金）具有铁磁性，能被磁铁吸引，而其他常见物质（沙、盐、塑料）不能。典型应用：分离铁屑与沙的混合物（如 AO2 框架第 1️⃣6️⃣ 类的"沙 + 盐 + 铁屑"综合题）——先用**磁铁**吸出铁屑（物理分离），再用水溶解盐并**过滤**（沙为残留物），最后**蒸发结晶**回收盐。注意：磁力分离是**物理方法**，不改变物质化学性质；若题目要求"确认某物质是铁"，还需进一步用化学检验（如与稀酸反应产生氢气）。
**Magnetic Separation** (extension / optional; Syllabus 12.4.1 lists only methods (a)–(e)): a method that exploits **differences in magnetism** between components. Iron, nickel, and cobalt (and their alloys) are ferromagnetic and are attracted by a magnet, whereas other common substances (sand, salt, plastic) are not. Typical application: separating iron filings from sand (e.g. the "sand + salt + iron filings" question in AO2 category 1️⃣6️⃣) — first use a **magnet** to remove the iron filings (physical separation), then dissolve the salt in water and **filter** (sand remains as the residue), and finally recover the salt by **evaporation/crystallisation**. Note that magnetic separation is a **physical method** — it does not change chemical properties; if the question asks you to "confirm a substance is iron", you must additionally use a chemical test (e.g. reaction with dilute acid producing hydrogen).

### 12.4.2 溶解与萃取 (Dissolution and Extraction)
*考纲 12.4.1(a)（Core）*

**用合适溶剂溶解 (Using a suitable solvent)**：
这是最基本、最常用的分离手段。其原理基于 **"相似相溶"** 法则——极性溶质溶于极性溶剂，非极性溶质溶于非极性溶剂。在混合物中，如果只有一种组分能溶于特定溶剂，则可通过选择性溶解将其从混合物中萃取出来。
**Using a suitable solvent**:
This is the most fundamental and commonly used separation method. Its principle is based on the **"like dissolves like"** rule — polar solutes dissolve in polar solvents, and non-polar solutes dissolve in non-polar solvents. In a mixture, if only one component is soluble in a particular solvent, it can be selectively extracted from the mixture.

### 12.4.3 过滤 (Filtration)
*考纲 12.4.1(b)（Core）*

过滤是利用**粒径差异**进行固液分离的技术。其核心原理基于**多孔介质的筛分效应**——滤纸（或滤膜）上分布着大量微米级的孔道，液体（及其中溶解的溶质）可以自由通过，而固体颗粒因尺寸大于孔道直径而被截留。
Filtration is a technique for solid-liquid separation based on **differences in particle size**. Its core principle relies on the **sieving effect of a porous medium** — filter paper (or filter membrane) contains numerous micron-sized pores through which liquid (and solutes dissolved within it) can pass freely, while solid particles are retained because their size exceeds the pore diameter.
**重力过滤 (Gravity Filtration)**：
利用液体自身的重力使其通过滤纸。折叠滤纸时形成**圆锥形**，增大过滤面积并保持一致的三层厚度结构防止破裂。过滤时，玻璃棒用于引导液体流向滤纸中心，防止液体飞溅；滤液应沿着烧杯内壁流下，以防止飞溅。滤纸的液面应**低于**滤纸边缘约 0.5 cm，否则固体颗粒可能因毛细作用爬过滤纸边缘（称为"芯吸效应"）。
**Gravity Filtration**:
The liquid passes through the filter paper under the influence of gravity alone. The filter paper is folded into a **cone** to increase the filtration area and maintain a consistent three-layer thickness to prevent tearing. During filtration, a glass rod is used to guide the liquid toward the centre of the filter paper, preventing splashing; the filtrate should flow along the inner wall of the container to prevent splashing. The liquid level in the filter paper should be **below** the paper's edge by approximately 0.5 cm; otherwise, solid particles may creep over the edge of the filter paper due to capillary action (the "wicking effect").

### 12.4.4 结晶 (Crystallisation)
*考纲 12.4.1(c)（Core）*

结晶是利用**溶解度差异**从溶液中纯化固体物质的方法。其核心原理是：不同物质在同一溶剂中的溶解度随温度变化的程度不同。
Crystallisation is a method for purifying solid substances from solution based on **differences in solubility**. Its core principle is that different substances exhibit different degrees of change in solubility with temperature in the same solvent.
缓慢冷却通常得到**较大的晶体**，因为溶质分子有足够时间按热力学最稳定方式排列；快速冷却则形成细小晶体，甚至可能包裹杂质。纯度不靠“冷却慢”保证，而要通过充分过滤、洗涤和干燥获得。
Slow cooling generally gives **larger crystals** because solute molecules have sufficient time to arrange themselves in the most thermodynamically stable manner; rapid cooling gives small crystals, which may even trap impurities. Purity is not guaranteed by slow cooling alone — it comes from thorough filtering, washing and drying.

**制备纯净晶体的标准步骤**：
1. **加热至饱和/结晶点**：将溶液加热（水浴或小火，用玻璃棒搅拌）至饱和点或结晶点；可用表面皿蘸取少量溶液冷却观察是否析出晶体，或加入晶种
2. **冷却结晶**：将饱和溶液静置缓慢冷却，使晶体充分析出
3. **过滤与洗涤**：过滤（或倾析）收集晶体，用少量冷蒸馏水（或冰水）洗涤，除去表面残留的母液
4. **干燥**：将晶体置于滤纸上吸干，在烘箱（或温暖处）干燥，得到干燥的纯净晶体样品

配套真题给分点（参照 0620/43 Oct–Nov 2024 Q4(c)、0620/41 Oct–Nov 2024 Q3(d)(iii)）：加热溶液（heat/warm the solution）→ 至饱和点/结晶点（to saturation point / crystallisation point）并冷却（allow to cool）→ 合适的干燥方法（suitable method of drying）。

**Standard procedure for preparing pure crystals**:
1. **Heat to the saturation / crystallisation point**: heat the solution (water bath or gentle flame, stirring with a glass rod) until saturation or the crystallisation point; test with a drop on a watch glass or add a seed crystal
2. **Cool to crystallise**: leave the saturated solution to cool slowly so that crystals form
3. **Filter and wash**: filter (or decant) to collect the crystals and wash them with a little cold distilled water (or ice-cold water) to remove residual mother liquor
4. **Dry**: drain on filter paper and dry in an oven (or in a warm place) to obtain dry, pure crystals

Assessment points (see 0620/43 Oct–Nov 2024 Q4(c), 0620/41 Oct–Nov 2024 Q3(d)(iii)): heat the solution (heat/warm the solution) → to saturation point / crystallisation point + allow to cool → suitable method of drying.

**定量结晶。** 某盐在恒温下的溶解度为每 100 g 水可溶 40 g 盐。某溶液含 24 g 盐。蒸发到剩 60 g 水时达到饱和（24 ÷ 40 × 100）；若最后只剩 30 g 水，最多仍溶解 12 g（40 × 30 ÷ 100），析出 12 g（24 − 12）。先识别题目给的是每份溶剂的溶解度，还是每份溶液的浓度。
**Calculate crystallisation.** At a fixed temperature, 100 g of water can dissolve 40 g of a salt. A solution contains 24 g of that salt. It reaches saturation when 60 g of water remains (24 ÷ 40 × 100). When just 30 g of water remains, 12 g stays dissolved (40 × 30 ÷ 100) and 12 g crystallises (24 − 12). Check whether the data refer to the amount of solvent or the amount of solution.

### 12.4.5 简单蒸馏 (Simple Distillation)
*考纲 12.4.1(d)（Core）*

简单蒸馏是利用**沸点差异**分离**液体与不挥发性固体**或**沸点相差很大（经验上约 $40^\circ\text{C}$ 以上，为经验规则，非考纲数值）的两种液体**的技术。其物理原理如下：
Simple distillation is a technique for separating **liquids from non-volatile solids** or **two liquids with very different boiling points** (about $40^\circ\text{C}$ or more — a working rule, not a syllabus figure) based on **boiling point differences**. Its physical principles are as follows:
- **加热阶段**：液体吸收热能，分子动能增加，当蒸气压达到外界大气压时，液体沸腾
- **蒸发阶段**：液体分子获得足够动能突破分子间吸引力，逸出液面进入气相
- **冷凝阶段**：蒸气分子遇到冷的冷凝管内壁，失去动能，分子间作用力将其拉回液态
- **收集阶段**：纯净的冷凝液（馏分）流入接收器
- **Heating phase**: The liquid absorbs thermal energy, molecular kinetic energy increases, and when the vapour pressure reaches the external atmospheric pressure, the liquid boils
- **Evaporation phase**: Liquid molecules gain sufficient kinetic energy to overcome intermolecular attractive forces, escaping from the liquid surface into the vapour phase
- **Condensation phase**: The vapour molecules encounter the cold inner wall of the condenser, lose kinetic energy, and intermolecular forces pull them back into the liquid state
- **Collection phase**: The pure condensate (distillate) flows into the receiver
**蒸馏装置的关键部件原理**：
**Principles of Key Distillation Apparatus Components**:
- **蒸馏烧瓶**：装入不超过容量 2/3 的液体，加入**沸石 (boiling chips)**。沸石的多孔结构提供了**气化核**，使气泡均匀生成，防止**暴沸 (bumping)** 现象——即局部过热导致液体突然剧烈喷溅
- **温度计**：水银球应位于蒸馏烧瓶支管的**略下方**，这样测量的是**蒸气的温度**，而非液体的温度。在蒸馏过程中，温度计读数为馏出液的沸点
- **冷凝管 (Liebig Condenser)**：冷水的**下进上出**设计使冷凝管夹套内始终充满冷水，逆流换热效率最高。冷却水从下端进入，从上端流出，形成与蒸气流动方向相反的逆向流动，最大化热交换效率
- **Distillation flask**: Filled to no more than 2/3 of its capacity, with **boiling chips** added. The porous structure of boiling chips provides **nucleation sites for vaporisation**, enabling uniform bubble formation and preventing **bumping** — a phenomenon where local superheating causes sudden, violent liquid ejection
- **Thermometer**: The bulb should be positioned **slightly below** the sidearm of the distillation flask, so that it measures the **temperature of the vapour** rather than the temperature of the liquid. During distillation, the thermometer reading indicates the boiling point of the distillate
- **Liebig Condenser**: The **bottom-in, top-out** design of the cooling water ensures the condenser jacket is always filled with cold water, maximising heat exchange efficiency. The cooling water enters from the lower end and exits from the upper end, creating a **counter-current flow** opposite to the direction of vapour flow, maximising heat transfer efficiency

### 12.4.6 分馏 (Fractional Distillation)
*考纲 12.4.1(e)（Core）*

分馏是分离**沸点相近的两种或多种液体混合物**的技术。其超越简单蒸馏的关键在于一个**分馏柱 (fractionating column)**。
Fractional distillation is a technique for separating **mixtures of two or more liquids with similar boiling points**. The key component that elevates it above simple distillation is the **fractionating column**.
**分馏柱的物理原理**：
分馏柱内部充满玻璃珠、玻璃环或不锈钢填料，提供了巨大的表面积。当混合蒸气上升时，遇到较冷的填料表面发生**部分冷凝**——高沸点组分优先冷凝成液体；冷凝液沿填料下流时，又被上升的热蒸气再次**部分蒸发**——低沸点组分优先蒸发。这一**冷凝-蒸发循环**在每一层填料上反复发生，相当于多次重复简单蒸馏。
**Physical Principle of the Fractionating Column**:
The fractionating column is packed with glass beads, glass rings, or stainless steel packing, providing a large surface area. As the mixed vapour rises, it encounters the cooler packing surface and undergoes **partial condensation** — the higher-boiling component condenses preferentially into liquid; as the condensate flows downward along the packing, it is **partially re-vaporised** by the rising hot vapour — the lower-boiling component vaporises preferentially. This **condensation-vaporisation cycle** repeats at each layer of packing, effectively performing multiple simple distillations in succession.
**温度梯度**：
分馏柱从底部到顶部存在一个**温度梯度**——底部温度最高（接近蒸馏烧瓶内液体的沸点），顶部温度最低（接近馏出液冷凝时的温度）。当混合物中各组分沸点差异较小时，这个过程尤为关键。在分馏过程中，随低沸点组分逐渐被蒸出，温度计读数会逐步升高。
**Temperature Gradient**:
A **temperature gradient** exists from bottom to top of the fractionating column — the bottom is hottest (close to the boiling point of the liquid in the distillation flask), and the top is coolest (close to the condensation temperature of the distillate). This gradient is particularly crucial when the boiling points of the components in the mixture are close together. During fractional distillation, the thermometer reading gradually rises as the lower-boiling component is progressively distilled off.

### 12.4.7 纯度的判定 (Determination of Purity)
*考纲 12.4.3（Core）*

**熔点 (Melting Point)** 和 **沸点 (Boiling Point)** 是物质最基本的物理常数，也是判断纯度的核心指标。
**Melting Point** and **Boiling Point** are the most fundamental physical constants of a substance and are core indicators for judging purity.
**熔点测定原理**：
纯物质的熔点范围非常窄（通常 $\leq 1^\circ\text{C}$），即从开始熔化到完全熔化之间的温差极小。如果含有杂质，熔点会**降低**（熔点下降，melting point depression），且**熔程变宽**（开始熔化和完全熔化之间存在较大温差）。
**Principle of Melting Point Determination**:
Pure substances have a very narrow melting range (typically $\leq 1^\circ\text{C}$), meaning the temperature difference between the onset and completion of melting is extremely small. If impurities are present, the melting point **decreases** (melting point depression), and the **melting range broadens** (a larger temperature difference between the start and end of melting).
**沸点测定原理**：
纯物质在恒定压力下具有固定的沸点。含有**不挥发**杂质时，沸点通常会**升高**（沸点升高，boiling point elevation），因为杂质降低了溶剂的蒸气压。
**Principle of Boiling Point Determination**:
A pure substance has a fixed boiling point at constant pressure. When a **non-volatile** impurity is present, the boiling point typically **increases** (boiling point elevation), because the impurity lowers the vapour pressure of the solvent.
在常压下，水的沸点为 $100^\circ\text{C}$，如果测定值偏离此值，说明水中含有杂质。值得注意的是，杂质如果挥发性高，则可能使混合物沸点低于纯物质；如果杂质不挥发，则使沸点高于纯物质。
At standard atmospheric pressure, pure water boils at $100^\circ\text{C}$. If the measured value deviates from this, it indicates the presence of impurities. Notably, if the impurity is volatile, the boiling point of the mixture may be lower than that of the pure substance; if the impurity is non-volatile, the boiling point will be higher.

## 12.5 Identification of Ions and Gases — 离子与气体的鉴定

**把两个阶段的现象分开记录。** 对已知含 Cr³⁺ 和 Br⁻ 的溶液，第一份逐滴加 NaOH 溶液，观察绿色沉淀；加至过量，沉淀溶解得到绿色溶液。另一份先加稀硝酸，再加硝酸银溶液，观察奶油色（淡黄色）(cream) 沉淀。若题目问现象，写颜色、沉淀和变化；若问离子，再写推断。参照 0620/61 May–June 2024 Q3(a–b)。
**Record two stages separately.** For a solution known to contain Cr³⁺ and Br⁻, add aqueous NaOH dropwise to the first portion and record a green precipitate. On adding excess, it dissolves to give a green solution. Acidify another portion with dilute nitric acid and add aqueous silver nitrate to get a cream (pale yellow) precipitate. Give the colour and physical change when asked for observations, and name the ion when asked for the inference. See 0620/61 May–June 2024 Q3(a–b).

### 12.5.2 阴离子鉴定的化学原理 (Chemical Principles of Anion Identification)
*考纲 12.5.1(a)–(e)（Core）；卤化银氨溶性等属拓展／选读*

#### 碳酸根 ($\text{CO}_3^{2-}$) 的鉴定
**原理**：碳酸盐与强酸（如 $\text{HCl}$）反应生成二氧化碳气体。这个反应的实质是**质子化**——酸中的 $\text{H}^+$ 与碳酸根中的氧原子结合，破坏了 $\text{CO}_3^{2-}$ 的稳定结构：
**Principle**: Carbonates react with strong acids (such as $\text{HCl}$) to produce carbon dioxide gas. The essence of this reaction is **protonation** — $\text{H}^+$ from the acid combines with oxygen atoms in the carbonate ion, disrupting the stable structure of $\text{CO}_3^{2-}$:
$$\text{CO}_3^{2-}(aq) + 2\text{H}^+(aq) \rightarrow \text{H}_2\text{CO}_3(aq) \rightarrow \text{H}_2\text{O}(l) + \text{CO}_2(g)$$
碳酸 ($\text{H}_2\text{CO}_3$) 极不稳定，在室温下迅速分解为水和二氧化碳。生成的 $\text{CO}_2$ 气体通过导管通入**石灰水 (limewater, $\text{Ca(OH)}_2$ 饱和水溶液)** 中：
Carbonic acid ($\text{H}_2\text{CO}_3$) is extremely unstable and rapidly decomposes into water and carbon dioxide at room temperature. The $\text{CO}_2$ gas produced is passed through **limewater** (a saturated aqueous solution of $\text{Ca(OH)}_2$) :
$$\text{CO}_2(g) + \text{Ca(OH)}_2(aq) \rightarrow \text{CaCO}_3(s) + \text{H}_2\text{O}(l)$$
生成的 $\text{CaCO}_3$ 是白色不溶性沉淀，导致石灰水**变浑浊**。如果继续通入过量的 $\text{CO}_2$，浑浊会再次变澄清：
The $\text{CaCO}_3$ formed is a white insoluble precipitate, causing the limewater to **turn cloudy**. If excess $\text{CO}_2$ is passed through, the cloudiness clears again:
$$\text{CaCO}_3(s) + \text{H}_2\text{O}(l) + \text{CO}_2(g) \rightarrow \text{Ca}^{2+}(aq) + 2\text{HCO}_3^-(aq)$$
这是因为碳酸钙转化为可溶性**碳酸氢钙**。注意这只是**特例**，不是通则：酸式盐并非总比正盐易溶（例如 $\text{NaHCO}_3$ 的溶解度远小于 $\text{Na}_2\text{CO}_3$）。
This is because calcium carbonate is converted into soluble **calcium hydrogencarbonate**. Note that this is a **special case**, not a general rule: an acid salt is not always more soluble than the normal salt (e.g. $\text{NaHCO}_3$ is far less soluble than $\text{Na}_2\text{CO}_3$).
#### 卤素离子 ($\text{Cl}^-$、$\text{Br}^-$、$\text{I}^-$) 的鉴定
**原理**：银离子 ($\text{Ag}^+$) 与卤素离子结合生成**不溶性卤化银沉淀**：
**Principle**: Silver ions ($\text{Ag}^+$) combine with halide ions to form **insoluble silver halide precipitates**:
$$\text{Ag}^+(aq) + \text{X}^-(aq) \rightarrow \text{AgX}(s)$$
其中 $\text{X} = \text{Cl}, \text{Br}, \text{I}$。
Where $\text{X} = \text{Cl}, \text{Br}, \text{I}$.
三种卤化银的**颜色和溶解度**存在差异，以此区分：
The three silver halides differ in **colour and solubility**, enabling differentiation:
- $\text{AgCl}$：**白色**沉淀，可溶于稀氨水
- $\text{AgBr}$：**奶油色（淡黄色）(cream)** 沉淀，部分溶于浓氨水
- $\text{AgI}$：**黄色**沉淀，不溶于氨水
- $\text{AgCl}$: **White** precipitate, soluble in dilute ammonia
- $\text{AgBr}$: **Cream** (pale yellow) precipitate, partially soluble in concentrated ammonia
- $\text{AgI}$: **Yellow** precipitate, insoluble in ammonia

以上卤化银在氨水中的溶解性为拓展／选读内容；考纲只要求掌握沉淀颜色等现象。
The solubility of the silver halides in ammonia is extension / optional content; the syllabus requires only the precipitate colours.
**为什么使用稀 $\text{HNO}_3$ 酸化？**
加入稀硝酸的目的是**排除干扰离子**。许多非卤素阴离子（如 $\text{CO}_3^{2-}$、$\text{SO}_3^{2-}$、$\text{PO}_4^{3-}$）也能与 $\text{Ag}^+$ 反应生成沉淀（如 $\text{Ag}_2\text{CO}_3$ 为白色沉淀），但这些沉淀在酸性条件下会分解（$\text{Ag}_2\text{CO}_3 + 2\text{H}^+ \rightarrow 2\text{Ag}^+ + \text{H}_2\text{O} + \text{CO}_2$），从而被消除干扰。$\text{AgCl}$、$\text{AgBr}$ 和 $\text{AgI}$ 则不溶于稀硝酸。（本段中 $\text{PO}_4^{3-}$ 干扰与 $\text{Ag}_2\text{CO}_3$ 分解属拓展／选读内容。）
**Why acidify with dilute $\text{HNO}_3$?** (The $\text{PO}_4^{3-}$ interference and $\text{Ag}_2\text{CO}_3$ decomposition below are extension / optional content.)
The purpose of adding dilute nitric acid is to **eliminate interfering ions**. Many non-halide anions (such as $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$) also react with $\text{Ag}^+$ to form precipitates (e.g., $\text{Ag}_2\text{CO}_3$ is a white precipitate), but these precipitates decompose under acidic conditions ($\text{Ag}_2\text{CO}_3 + 2\text{H}^+ \rightarrow 2\text{Ag}^+ + \text{H}_2\text{O} + \text{CO}_2$), thereby eliminating interference. $\text{AgCl}$, $\text{AgBr}$, and $\text{AgI}$ do not dissolve in dilute nitric acid.
#### 硝酸根 ($\text{NO}_3^-$) 的鉴定
**原理**：在强碱性条件下（加入 NaOH 溶液），加入**铝箔（aluminium foil）**并**小心温热（warm carefully）**，硝酸根被活泼金属铝**还原**为氨气：
**Principle**: In strongly alkaline conditions (add aqueous sodium hydroxide), **aluminium foil** is added and the mixture is **warmed carefully**; nitrate is **reduced** to ammonia gas by the active metal aluminium:
$$3\text{NO}_3^-(aq) + 8\text{Al}(s) + 5\text{OH}^-(aq) + 18\text{H}_2\text{O}(l) \rightarrow 3\text{NH}_3(g) + 8[\text{Al}(\text{OH})_4]^-(aq)$$
这个反应利用了铝的**强还原性**——铝在碱性溶液中溶解生成 $[\text{Al(OH)}_4]^-$，同时释放出电子，这些电子将 $\text{NO}_3^-$ 中的 $\text{N(V)}$ 还原为 $\text{N(-III)}$（即 $\text{NH}_3$）。生成的氨气（小心温热时逸出）用湿润红色石蕊试纸检验，试纸变蓝（碱性）。
This reaction utilises the **strong reducing power of aluminium** — aluminium dissolves in alkaline solution to form $[\text{Al(OH)}_4]^-$, simultaneously releasing electrons. These electrons reduce $\text{N(V)}$ in $\text{NO}_3^-$ to $\text{N(-III)}$ (i.e., $\text{NH}_3$). The ammonia gas produced (released on warming) is tested with damp red litmus paper, which turns blue (alkaline).
#### 硫酸根 ($\text{SO}_4^{2-}$) 的鉴定
**原理**：钡离子 ($\text{Ba}^{2+}$) 与硫酸根结合生成**不溶性硫酸钡沉淀**：
**Principle**: Barium ions ($\text{Ba}^{2+}$) combine with sulfate ions to form an **insoluble barium sulfate precipitate**:
$$\text{Ba}^{2+}(aq) + \text{SO}_4^{2-}(aq) \rightarrow \text{BaSO}_4(s)$$
$\text{BaSO}_4$ 是一种极其不溶的白色沉淀，即使在酸性条件下也完全不溶解。这一点是它与 $\text{BaCO}_3$ 或 $\text{BaSO}_3$ 的关键区别——后两者虽然也是白色沉淀，但会溶于稀硝酸。
$\text{BaSO}_4$ is an extremely insoluble white precipitate, completely insoluble even under acidic conditions. This is its key difference from $\text{BaCO}_3$ or $\text{BaSO}_3$ — while the latter two are also white precipitates, they dissolve in dilute nitric acid.
加入稀 $\text{HNO}_3$ 酸化的两个目的：
1. 排除 $\text{CO}_3^{2-}$、$\text{SO}_3^{2-}$、$\text{PO}_4^{3-}$ 等离子的干扰（这些阴离子与 $\text{Ba}^{2+}$ 生成的沉淀可溶于酸）
2. 提供酸性环境防止 $\text{BaCO}_3$ 沉淀的生成
The two purposes of acidifying with dilute $\text{HNO}_3$:
1. To eliminate interference from $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$ and other ions (their precipitates with $\text{Ba}^{2+}$ are acid-soluble)
2. To provide an acidic environment that prevents the formation of $\text{BaCO}_3$ precipitate
#### 亚硫酸根 ($\text{SO}_3^{2-}$) 的鉴定
**原理**：亚硫酸根具有**还原性**；在酸性条件下（**酸化高锰酸钾溶液，acidified aqueous potassium manganate(VII)**，通常用稀硫酸酸化；不用盐酸，因 Cl⁻ 也会被高锰酸根氧化而干扰现象），能将高锰酸根 ($\text{MnO}_4^-$) 还原为 $\text{Mn}^{2+}$：
**Principle**: Sulfite ions have **reducing properties**; in acidic conditions (**acidified aqueous potassium manganate(VII)**, usually acidified with dilute sulfuric acid — not hydrochloric acid, since Cl⁻ is also oxidised by manganate(VII) and would interfere), they reduce manganate(VII) ions ($\text{MnO}_4^-$) to $\text{Mn}^{2+}$:
$$\text{5SO}_3^{2-}(aq) + 2\text{MnO}_4^-(aq) + 6\text{H}^+(aq) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 3\text{H}_2\text{O}(l)$$
$\text{MnO}_4^-$ 呈深紫色，$\text{Mn}^{2+}$ 几乎无色，因此反应现象为**酸化高锰酸钾溶液由紫色变为无色（purple to colourless）**。这一反应的本质是 **$\text{S(IV)}$ 被氧化为 $\text{S(VI)}$**，同时 **$\text{Mn(VII)}$ 被还原为 $\text{Mn(II)}$**，是一个典型的**氧化还原反应**。
$\text{MnO}_4^-$ is deep purple in colour, while $\text{Mn}^{2+}$ is nearly colourless. Therefore, the observed phenomenon is **acidified potassium manganate(VII) solution changing from purple to colourless**. The essence of this reaction is that **$\text{S(IV)}$ is oxidised to $\text{S(VI)}$** while **$\text{Mn(VII)}$ is reduced to $\text{Mn(II)}$** — a classic **redox reaction**.

### 12.5.3 阳离子鉴定的化学原理 (Chemical Principles of Cation Identification)
*考纲 12.5.2(a)–(h)（Core）*

#### 氢氧化钠与氨水沉淀法
使用 $\text{NaOH}$ 或 $\text{NH}_3$ 溶液鉴定阳离子的核心原理是：多数过渡金属阳离子和某些主族阳离子与 $\text{OH}^-$ 反应生成**不溶性氢氧化物沉淀**，这些沉淀具有**特征颜色**。部分两性氢氧化物在过量 $\text{OH}^-$ 中可重新溶解。
The core principle of using $\text{NaOH}$ or $\text{NH}_3$ solutions to identify cations is: most transition metal cations and certain main group cations react with $\text{OH}^-$ to form **insoluble hydroxide precipitates**, which have **characteristic colours**. Some amphoteric hydroxides can re-dissolve in excess $\text{OH}^-$.
**各阳离子的特征反应原理**：
**Characteristic Reactions of Each Cation**:
**$\text{Al}^{3+}$（铝离子）**：
与少量 $\text{NaOH}$ 反应生成**白色凝胶状** $\text{Al(OH)}_3$ 沉淀：
**$\text{Al}^{3+}$ (Aluminium ions)** :
Reacts with a small amount of $\text{NaOH}$ to form a **white gelatinous** $\text{Al(OH)}_3$ precipitate:
$$\text{Al}^{3+}(aq) + 3\text{OH}^-(aq) \rightarrow \text{Al(OH)}_3(s)$$
$\text{Al(OH)}_3$ 是典型的**两性氢氧化物**，在过量 $\text{NaOH}$ 中溶解生成四羟基合铝酸根：
$\text{Al(OH)}_3$ is a classic **amphoteric hydroxide**. It dissolves in excess $\text{NaOH}$ to form tetrahydroxoaluminate ions:
$$\text{Al(OH)}_3(s) + \text{OH}^-(aq) \rightarrow [\text{Al(OH)}_4]^-(aq) \quad (\text{无色溶液})$$
这一性质源于 $\text{Al}^{3+}$ 的高电荷/半径比，使其既可以作为酸释放 $\text{H}^+$，也可以作为碱接受 $\text{H}^+$。
This property arises from the high charge-to-radius ratio of $\text{Al}^{3+}$, enabling it to act either as an acid (donating $\text{H}^+$) or as a base (accepting $\text{H}^+$).
与氨水反应：$\text{Al(OH)}_3$ 不溶于过量氨水，这一性质可用于与 $\text{Zn}^{2+}$ 区分。
Reaction with ammonia: $\text{Al(OH)}_3$ does **not** dissolve in excess ammonia — this property can be used to distinguish it from $\text{Zn}^{2+}$.
**$\text{NH}_4^+$（铵离子）**：
与 $\text{OH}^-$ 反应释放氨气：
**$\text{NH}_4^+$ (Ammonium ions)** :
Reacts with $\text{OH}^-$ to release ammonia gas:
$$\text{NH}_4^+(aq) + \text{OH}^-(aq) \rightarrow \text{NH}_3(g) + \text{H}_2\text{O}(l)$$
检验 NH₄⁺ 时，取新样品加入 NaOH 溶液并温热（与 NaOH 反应生成 NH₃），逸出的氨气使湿润的红色石蕊试纸变蓝。注意：氨水本身也能使湿润红色石蕊试纸变蓝，故检验 NH₄⁺ 不能用氨水；NH₄⁺ 与氨水一栏记为“—”（无沉淀、无氨气放出）。

To test for NH₄⁺, add aqueous sodium hydroxide and warm gently; NH₃ is given off and turns damp red litmus paper blue. Aqueous ammonia itself would also turn the paper blue, so ammonia solution is not the test reagent; for NH₄⁺ with aqueous ammonia, record "—" (no precipitate, no ammonia released).
**$\text{Ca}^{2+}$（钙离子）**：
与 $\text{OH}^-$ 反应生成白色 $\text{Ca(OH)}_2$ 沉淀。$\text{Ca(OH)}_2$ 的溶解度属于"微溶"级别（$0.16\,\text{g}/100\,\text{g}\,\text{H}_2\text{O}$ at $20^\circ\text{C}$），因此可能需要较高浓度才能观察到明显白色沉淀；生成的白沉淀在**过量 NaOH 中不溶**（insoluble in excess）；改用**氨水**时**不产生沉淀（或仅有极浅的白色浑浊：no ppt. or very slight white ppt.）**。
**$\text{Ca}^{2+}$ (Calcium ions)** :
Reacts with $\text{OH}^-$ to form a white $\text{Ca(OH)}_2$ precipitate. $\text{Ca(OH)}_2$ is classified as "slightly soluble" ($0.16\,\text{g}/100\,\text{g}\,\text{H}_2\text{O}$ at $20^\circ\text{C}$). Therefore, higher concentrations may be required to observe a clear white precipitate; the white precipitate is **insoluble in excess NaOH**; with aqueous ammonia **no precipitate (or only a very slight white precipitate: no ppt. or very slight white ppt.) is seen**.
**$\text{Cr}^{3+}$（铬(III)离子）**：
与 $\text{OH}^-$ 反应生成**灰绿色** $\text{Cr(OH)}_3$ 沉淀。$\text{Cr(OH)}_3$ 也是两性氢氧化物，在过量 $\text{NaOH}$ 中溶解生成绿色的 $[\text{Cr(OH)}_4]^-$（或 $\text{CrO}_2^-$）：
**$\text{Cr}^{3+}$ (Chromium(III) ions)** :
Reacts with $\text{OH}^-$ to form a **grey-green** $\text{Cr(OH)}_3$ precipitate. $\text{Cr(OH)}_3$ is also amphoteric, dissolving in excess $\text{NaOH}$ to form a green solution of $[\text{Cr(OH)}_4]^-$ (or $\text{CrO}_2^-$):
$$\text{Cr(OH)}_3(s) + \text{OH}^-(aq) \rightarrow [\text{Cr(OH)}_4]^-(aq)$$
在过量氨水中 $\text{Cr(OH)}_3$ **不溶解**——与 $\text{Al}^{3+}$、$\text{Zn}^{2+}$ 的可靠区分依据是过量 $\text{NaOH}$ 中的行为（$\text{Cr(OH)}_3$ 溶于过量 NaOH 生成绿色溶液）。
In excess ammonia, $\text{Cr(OH)}_3$ does **not** dissolve; the reliable distinction from $\text{Al}^{3+}$ and $\text{Zn}^{2+}$ is made on the behaviour in excess $\text{NaOH}$, in which $\text{Cr(OH)}_3$ gives a green solution.
**$\text{Cu}^{2+}$（铜(II)离子）**：
与少量 $\text{OH}^-$ 反应生成**浅蓝色 (light blue)**（常简写为蓝色）$\text{Cu(OH)}_2$ 沉淀；该沉淀**不溶于过量 NaOH**（insoluble in excess）：
**$\text{Cu}^{2+}$ (Copper(II) ions)** :
Reacts with a small amount of $\text{OH}^-$ to form a **light blue** (often simply called blue) $\text{Cu(OH)}_2$ precipitate; it is **insoluble in excess NaOH**:
$$\text{Cu}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Cu(OH)}_2(s)$$
$\text{Cu(OH)}_2$ 是浅蓝色凝胶状沉淀，在加热时分解为黑色的 $\text{CuO}$：
$\text{Cu(OH)}_2$ is a light-blue gelatinous precipitate. Upon heating, it decomposes to black $\text{CuO}$:
$$\text{Cu(OH)}_2(s) \xrightarrow{\Delta} \text{CuO}(s) + \text{H}_2\text{O}(g)$$
与过量氨水反应：$\text{Cu(OH)}_2$ 溶解形成深蓝色的 $[\text{Cu(NH}_3)_4]^{2+}$ 配合物：
Reaction with excess ammonia: $\text{Cu(OH)}_2$ dissolves to form the deep blue $[\text{Cu(NH}_3)_4]^{2+}$ complex:
$$\text{Cu(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Cu(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$
这个配合物的深蓝色是其特征性标识，来源于 $\text{Cu}^{2+}$ 离子与 $\text{NH}_3$ 分子结合后的电子跃迁。
The deep blue colour of this complex is a characteristic identifier, originating from **d-d electronic transitions** caused by **ligand field splitting**.
**$\text{Fe}^{2+}$（铁(II)离子）**：
与少量 $\text{OH}^-$ 反应生成**绿色 (green)**（常描述为暗绿色，dull green）$\text{Fe(OH)}_2$ 沉淀；该沉淀**不溶于过量 NaOH**：
**$\text{Fe}^{2+}$ (Iron(II) ions)** :
Reacts with a small amount of $\text{OH}^-$ to form a **green** (often described as dull green) $\text{Fe(OH)}_2$ precipitate; it is **insoluble in excess NaOH**:
$$\text{Fe}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_2(s)$$
改用**氨水**时同样生成**绿色（暗绿色）** $\text{Fe(OH)}_2$ 沉淀，且**不溶于过量氨水**。$\text{Fe(OH)}_2$ 在空气中不稳定，会迅速被氧气氧化为红棕色的 $\text{Fe(OH)}_3$：
**With aqueous ammonia** the same **green** (dull green) $\text{Fe(OH)}_2$ precipitate forms, and it is **insoluble in excess** ammonia. $\text{Fe(OH)}_2$ is unstable in air and is rapidly oxidised by oxygen to reddish-brown $\text{Fe(OH)}_3$:
$$4\text{Fe(OH)}_2(s) + \text{O}_2(g) + 2\text{H}_2\text{O}(l) \rightarrow 4\text{Fe(OH)}_3(s)$$
这一氧化过程体现了 **$\text{Fe}^{2+}$ 的还原性**——在空气中 $\text{Fe(II)}$ 会自发氧化为 $\text{Fe(III)}$。
This oxidation process demonstrates the **reducing nature of $\text{Fe}^{2+}$** — $\text{Fe(II)}$ spontaneously oxidises to $\text{Fe(III)}$ in the presence of air.
**$\text{Fe}^{3+}$（铁(III)离子）**：
与 $\text{OH}^-$ 反应生成**红棕色** $\text{Fe(OH)}_3$ 沉淀：
**$\text{Fe}^{3+}$ (Iron(III) ions)** :
Reacts with $\text{OH}^-$ to form a **reddish-brown** $\text{Fe(OH)}_3$ precipitate:
$$\text{Fe}^{3+}(aq) + 3\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_3(s)$$
改用**氨水**时同样生成**红棕色** $\text{Fe(OH)}_3$ 沉淀。$\text{Fe(OH)}_3$ 不与过量 $\text{NaOH}$ 或 $\text{NH}_3$ 反应（不两性），由此可与 $\text{Al}^{3+}$、$\text{Cr}^{3+}$ 区分。红棕色是 $\text{Fe(III)}$ 的强烈特征色。
With aqueous ammonia the same **reddish-brown** $\text{Fe(OH)}_3$ precipitate forms. $\text{Fe(OH)}_3$ does **not** react with excess $\text{NaOH}$ or $\text{NH}_3$ (it is not amphoteric), which distinguishes it from $\text{Al}^{3+}$ and $\text{Cr}^{3+}$. Reddish-brown is a strongly characteristic colour of $\text{Fe(III)}$.
**$\text{Zn}^{2+}$（锌离子）**：
与 $\text{OH}^-$ 反应生成**白色** $\text{Zn(OH)}_2$ 沉淀。$\text{Zn(OH)}_2$ 是两性氢氧化物，在过量 $\text{NaOH}$ 中溶解：
**$\text{Zn}^{2+}$ (Zinc ions)** :
Reacts with $\text{OH}^-$ to form a **white** $\text{Zn(OH)}_2$ precipitate. $\text{Zn(OH)}_2$ is an amphoteric hydroxide, dissolving in excess $\text{NaOH}$:
$$\text{Zn(OH)}_2(s) + 2\text{OH}^-(aq) \rightarrow [\text{Zn(OH)}_4]^{2-}(aq)$$
在过量氨水中也溶解，生成 $[\text{Zn(NH}_3)_4]^{2+}$：
It also dissolves in excess ammonia, forming $[\text{Zn(NH}_3)_4]^{2+}$:
$$\text{Zn(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Zn(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$
$\text{Zn}^{2+}$ 与 $\text{Al}^{3+}$ 均可溶于过量 $\text{NaOH}$，但 $\text{Zn}^{2+}$ 溶于过量氨水而 $\text{Al}^{3+}$ 不溶，这是区分二者的关键。
Both $\text{Zn}^{2+}$ and $\text{Al}^{3+}$ dissolve in excess $\text{NaOH}$, but $\text{Zn}^{2+}$ dissolves in excess ammonia while $\text{Al}^{3+}$ does not — this is the key distinction between them.

**比较滴加顺序。** 少量氨水滴入 Zn²⁺ 溶液时形成白色 Zn(OH)₂ 沉淀；继续加氨水至过量，沉淀溶解。反过来把很少量 Zn²⁺ 滴入已有过量氨的溶液，可能看不到沉淀。若问 Cr³⁺ 与氨水的产物，写“灰绿色的氢氧化铬(III)沉淀”，把颜色和化合物名称都写出。
**Compare the order of addition.** Adding a little aqueous ammonia to Zn²⁺ solution forms a white Zn(OH)₂ precipitate. Adding excess ammonia dissolves it. If a small amount of Zn²⁺ is added to a solution already containing excess ammonia, no precipitate may be visible. For Cr³⁺ with aqueous ammonia, “a grey-green precipitate of chromium(III) hydroxide” gives both the colour and the compound name.

### 12.5.4 焰色测试 (Flame Tests) — 观察与判断
*考纲 12.5.4(a)–(e)（Core）*

**操作**：把**铂丝或镍铬丝**蘸取**浓盐酸**后灼烧，直至火焰无色（以此洗净金属丝），再蘸取样品（或其溶液），伸入无色火焰中，记录火焰颜色。
**Procedure**: dip a **platinum or nichrome wire** in **concentrated hydrochloric acid**, heat it in the flame until the flame is colourless (this cleans the wire), then dip the wire in the sample (or its solution), hold it in the non-luminous flame and record the flame colour.

| 金属离子 | 火焰颜色 |
|---------|---------|
| $\text{Li}^+$ | **红色 (red)**（同义补充：深红色 crimson） |
| $\text{Na}^+$ | **黄色 (yellow)** |
| K⁺ | **淡紫色 (lilac)** |
| $\text{Ca}^{2+}$ | **橙红色 (orange-red)** |
| $\text{Ba}^{2+}$ | **浅绿色 (light green)** |
| $\text{Cu}^{2+}$ | **蓝绿色 (blue-green)** *(拓展／选读)* |

> **Cu²⁺ 的蓝绿色焰色属拓展／选读。** 考纲 12.5.4(a)–(e) 只列 Li⁺、Na⁺、K⁺、Ca²⁺、Ba²⁺ 五种阳离子；Cu²⁺ 的焰色不在要求之内，作同族对照了解即可。

| Metal Ion | Flame Colour |
|-----------|-------------|
| $\text{Li}^+$ | **Red** (crimson) |
| $\text{Na}^+$ | **Yellow** |
| K⁺ | **Lilac** |
| $\text{Ca}^{2+}$ | **Orange-red** |
| $\text{Ba}^{2+}$ | **Light green** |
| $\text{Cu}^{2+}$ | **Blue-green** *(extension / optional)* |

> **Cu²⁺ blue-green is extension / optional.** Syllabus 12.5.4(a)–(e) lists only Li⁺, Na⁺, K⁺, Ca²⁺ and Ba²⁺; the Cu²⁺ flame colour is not required — know it as a same-group comparison.

**选用**　钠的黄焰干扰观察时，可用钴玻璃辅助观察钾的焰色。

**Optional aid** — Cobalt glass can reduce interference from the yellow sodium flame when observing potassium.

### 12.5.5 气体鉴定的化学原理 (Chemical Principles of Gas Identification)
*考纲 12.5.3(a)–(f)（Core）*

#### 氨气 ($\text{NH}_3$)
氨气是**碱性气体**。将其暴露于**湿润的红色石蕊试纸**时，氨气溶解在试纸的水分中形成 $\text{OH}^-$ 离子：
Ammonia is an **alkaline gas**. When exposed to **damp red litmus paper**, the ammonia dissolves in the moisture on the paper to form $\text{OH}^-$ ions:
$$\text{NH}_3(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{NH}_4^+(aq) + \text{OH}^-(aq)$$
$\text{OH}^-$ 使石蕊试纸由红色变为蓝色。这个反应的平衡常数 $K_b = 1.8 \times 10^{-5}$（$25^\circ\text{C}$），表明氨水是**弱碱**，但已足够使指示剂变色。试纸必须保持**湿润**，因为干燥的 $\text{NH}_3$ 分子不能产生 $\text{OH}^-$ 离子，也无法与石蕊分子发生有效相互作用。
The $\text{OH}^-$ ions change the litmus paper from red to blue. The equilibrium constant for this reaction is $K_b = 1.8 \times 10^{-5}$ ($25^\circ\text{C}$), indicating that ammonia solution is a **weak base**, but still sufficient to change the indicator's colour. The paper must be kept **damp** because dry $\text{NH}_3$ molecules cannot produce $\text{OH}^-$ ions nor effectively interact with the litmus molecules.
#### 二氧化碳 ($\text{CO}_2$)
二氧化碳通入石灰水（$\text{Ca(OH)}_2$ 饱和溶液）时的反应已在阴离子鉴定部分详细讨论。这里的核心原理是**沉淀生成与溶解的可逆性**——这是 $\text{CO}_2$ 所独有的特征，氧气的测试不会产生沉淀，氢气的测试也不会使石灰水变浑浊后变澄清。
The reaction when carbon dioxide is passed through limewater ($\text{Ca(OH)}_2$ saturated solution) has been discussed in detail in the anion identification section. The core principle here is the **reversibility of precipitate formation and dissolution** — this is unique to $\text{CO}_2$; the test for oxygen produces no precipitate, and the test for hydrogen does not cause limewater to turn cloudy and then clear again.
#### 氯气 ($\text{Cl}_2$)
氯气具有**氧化性**和**酸性**。将湿润的石蕊试纸暴露于氯气中：
1. 氯气溶于水生成盐酸和次氯酸：
Chlorine has **oxidising** and **acidic** properties. When damp litmus paper is exposed to chlorine gas:
1. Chlorine dissolves in water to form hydrochloric acid and hypochlorous acid:
$$\text{Cl}_2(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{HCl}(aq) + \text{HOCl}(aq)$$
2. $\text{HCl}$ 的酸性使石蕊试纸先**变红**
3. $\text{HOCl}$（次氯酸）具有强氧化性，能将石蕊色素**漂白**，使试纸变为白色
2. The acidity of $\text{HCl}$ causes the litmus paper to **turn red** first
3. $\text{HOCl}$ (hypochlorous acid) is a strong oxidising agent that **bleaches** the litmus pigment, turning the paper white
这一"先红后白"的连续现象是氯气的**特征反应**。$\text{SO}_2$ 也能使湿润石蕊变红，并具有漂白性，但作用较慢且漂白不如 $\text{Cl}_2$ 彻底；区分二者以 $\text{Cl}_2$ 使湿润石蕊先变红后变白、而 $\text{SO}_2$ 使酸化 $\text{KMnO}_4$ 溶液由紫变无色（§12.5.5 SO₂ 检验）为准。
This "red first, then white" sequential phenomenon is the **characteristic reaction of chlorine**. $\text{SO}_2$ can also turn damp litmus red and has bleaching properties, but it acts more slowly and less completely than $\text{Cl}_2$; to distinguish them, $\text{Cl}_2$ turns damp litmus red then white, whereas $\text{SO}_2$ turns acidified potassium manganate(VII) solution from purple to colourless (the SO₂ test in Section 12.5.5).
#### 氢气 ($\text{H}_2$)
氢气具有**可燃性**。将**点燃的木条**伸入氢气中（或靠近氢气源），氢气与空气中的氧气反应：
Hydrogen is **combustible**. When a **lighted splint** is inserted into hydrogen (or brought near a source of hydrogen), the hydrogen reacts with oxygen in the air:
$$2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(g)$$
反应速率极快，放出大量热，气体体积急剧膨胀，产生**尖锐的爆鸣声 (squeaky pop)**。这个声音的本质是**化学反应波**——火焰前锋在混合气体中快速传播，导致局部压力骤增产生的声波。
The reaction rate is extremely fast, releasing a large amount of heat. The gas volume expands sharply, producing a **sharp squeaky pop sound**. The essence of this sound is a **chemical reaction wave** — the flame front propagates rapidly through the mixed gases, causing a sudden local pressure increase that generates sound waves.
#### 氧气 ($\text{O}_2$)
氧气支持**燃烧**。将**带余烬的木条 (glowing splint)** 伸入氧气中，氧气作为助燃剂加速了木条的燃烧：
Oxygen supports **combustion**. When a **glowing splint** is inserted into oxygen, the oxygen acts as a combustion supporter, accelerating the burning of the splint:
$$\text{C}(s) + \text{O}_2(g) \rightarrow \text{CO}_2(g)$$
纯氧中的氧气浓度（100%）远高于空气中的氧气浓度（约21%），因此燃烧速率急剧加快，表现为木条**复燃**（重新产生火焰）。带余烬而非明火的木条能确保不会先烧完余烬，使现象更明显。
The oxygen concentration in pure oxygen (100%) is far higher than that in air (approximately 21%). Therefore, the rate of combustion increases dramatically, manifested as the splint **relighting** (re-igniting with a flame). Using a glowing rather than a flaming splint ensures that the splint does not burn out prematurely, making the phenomenon more distinct.
这个反应利用了**浓度效应对反应速率的影响**——根据碰撞理论，纯氧中 $\text{O}_2$ 的浓度约为空气中的 5 倍（100% 对 21%），$\text{C}$ 与 $\text{O}_2$ 的有效碰撞频率也相应增大，反应速率显著提升。
This reaction illustrates the **effect of concentration on reaction rate** — according to collision theory, when the oxygen concentration is about five times that in air (100% against about 21%), the effective collision frequency between $\text{C}$ and $\text{O}_2$ also increases correspondingly, significantly enhancing the reaction rate.
#### 二氧化硫 ($\text{SO}_2$)
二氧化硫具有**还原性**（与亚硫酸根类似）。将其通入**酸化高锰酸钾溶液**中：
Sulfur dioxide possesses **reducing properties** (similar to sulfite ions). When passed through **acidified potassium manganate(VII) solution**:
$$\text{5SO}_2(g) + 2\text{MnO}_4^-(aq) + 2\text{H}_2\text{O}(l) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 4\text{H}^+(aq)$$
$\text{MnO}_4^-$（紫色）被 $\text{SO}_2$ 还原为几乎无色的 $\text{Mn}^{2+}$，因此溶液**从紫色变为无色**。这一反应与亚硫酸根的鉴定完全一致，是 $\text{SO}_2$ 还原性的体现。
$\text{MnO}_4^-$ (purple) is reduced by $\text{SO}_2$ to nearly colourless $\text{Mn}^{2+}$, so the solution **changes from purple to colourless**. This reaction is identical to the identification of sulfite ions, reflecting the reducing nature of $\text{SO}_2$.

## Paper 2 / Paper 4 题型对照 (Question Types)

> 依据 0620（2026–2028）学习目标归纳，是题型地图，不是真题。

| Paper 2（选择题） | Paper 4（结构题） |
| --- | --- |
| 仪器识别/选择：现有 P2 真题库涉及滴定管、移液管、量筒；秒表、温度计、天平、气体注射器命名暂无直接题（gas syringe 仅见气体体积计算语境） | 命名仪器；说明实验方法与仪器的优缺点（按考纲归纳，现有 17 套 P4 真题库暂无直接对应题） |
| 选择分离方法 | 针对给定混合物提出/命名分离方法（现有 P4 真题库仅见以 name the process 形式考蒸馏/分馏的回忆题）；描述并解释溶剂、过滤、结晶、简单蒸馏与分馏（按考纲归纳，现有 P4 真题库暂无“描述并解释”直接题） |
| 读色谱图 | 有色与无色物质的色谱（定位剂）；计算 $R_f$ |
| 纯度 | 用熔点、沸点信息判断纯度（按考纲归纳，现有 P4 真题库暂无直接对应题） |
| 滴定的步骤与装置；终点 | 描述滴定（滴定管、移液管、指示剂、终点） |
| 气体检验（现有 P2 真题库仅见 1 道间接 NH₃ 题；木条/石灰水检验暂无直接题） | NH₃、CO₂、Cl₂、H₂、O₂、SO₂ 的检验 |
| 阴离子检验 | 硫酸根（Ba(NO₃)₂ 白色沉淀）与 SO₂ 检验（酸化 KMnO₄ 紫→无色）有直接题；碳酸根、Cl⁻/Br⁻/I⁻、硝酸根（铝箔+NaOH）、亚硫酸根按考纲归纳，现有 P4 真题库暂无直接题 |
| 阳离子检验 | 现有 P4 真题库直接涉及 Cr³⁺、Zn²⁺、Fe²⁺；用 NaOH 与氨水检验 Al³⁺、NH₄⁺、Ca²⁺、Cr³⁺、Cu²⁺、Fe²⁺、Fe³⁺、Zn²⁺ 按考纲归纳，其余离子暂无直接题 |
| 焰色试验 | 现有 P4 真题库直接涉及 K⁺（lilac）、Na⁺（yellow）；Li⁺、Na⁺、K⁺、Ca²⁺、Ba²⁺ 按考纲归纳（考纲 12.5.4(a)–(e)），Li⁺/Ca²⁺/Ba²⁺ 暂无直接题；Cu²⁺（蓝绿色）属拓展／选读 |
| — | 由滴定体积与浓度做滴定计算 |

> 注：上表“暂无直接题”的标注来自本仓库所收 25 套真题（P2 六套、P4 十七套等）的检索统计，仅代表现有题库的下限，零命中不等于不考；标为“按考纲归纳”的条目仍属考纲要求，应照常掌握。

---


## 附：实验综合指南

### A. 中学化学常用玻璃仪器与用途

| 仪器名称 | 图示/描述 | 主要用途 | 使用要点 |
|---------|---------|---------|---------|
| 试管 (Test tube) | 细长玻璃管 | 少量试剂的反应容器 | 液体不超过 1/3；加热时试管口不对人 |
| 烧杯 (Beaker) | 圆柱形，有嘴 | 溶解、混合、加热大量液体 | 加热需垫石棉网；搅拌时玻璃棒不碰壁 |
| 锥形瓶 (Conical flask) | 圆锥形，平底 | 滴定反应容器、摇动混合 | 可用于加热（垫石棉网）；滴定专用 |
| 圆底烧瓶 (Round-bottom flask) | 球形，圆底 | 回流、蒸馏 | 加热需垫石棉网或用水浴；不可直接明火 |
| 量筒 (Measuring cylinder) | 圆柱形量具 | 量取液体体积 | 不可加热；读数时视线与凹液面最低点平齐 |
| 滴定管 (Burette) | 细长，有活塞 | 精确量取滴加液体（精度 0.05 cm³） | 使用前润洗；排气泡；读数记至 0.05 cm³ |
| 移液管 (Pipette) | 细长，中间膨大 | 精确量取固定体积液体 | 用洗耳球吸液；最后残留液不可吹出 |
| 容量瓶 (Volumetric flask) | 梨形，细颈 | 配制精确浓度溶液 | 定容时视线平齐刻度线；**定容后**塞紧瓶塞、倒转摇匀 |
| 漏斗 (Funnel) | 锥形 | 过滤、转移液体 | 过滤时"一贴二低三靠" |
| 分液漏斗 (Separating funnel) | 梨形，有活塞 | 分离不互溶的两种液体 | 使用前检查活塞；下层液体从下口放出 |
| 蒸发皿 (Evaporating dish) | 扁平，浅口瓷皿 | 溶液的蒸发浓缩 | 加热时用玻璃棒搅拌防飞溅；近干时停止加热 |
| 坩埚 (Crucible) | 小杯状瓷皿 | 高温加热固体 | 配合泥三角使用；用坩埚钳夹取 |
| 冷凝管 (Condenser) | 双层玻璃管 | 蒸馏时冷却蒸气 | 冷却水下进上出（逆流换热）|
| 干燥管 (Drying tube) | 管状，内装干燥剂 | 干燥气体 | 干燥剂颗粒大小适中，气体流速不宜过快 |
| 表面皿 (Watch glass) | 圆形凸面玻璃 | 覆盖容器、少量固体称量 | 不可加热 |

### B. 实验安全操作要点（考试高频考点）

| 安全事项 | 具体要求 | 化学原理/原因 |
|---------|---------|-------------|
| 加热试管 | 试管口**不对人**；先预热再集中加热 | 液体暴沸可能喷出伤人 |
| 酒精灯使用 | 用**灯帽**盖灭，不可用嘴吹 | 吹气可能将火焰吹入灯内引起爆炸 |
| 易燃液体 | 远离明火；在水浴中加热 | 乙醇、乙醚等蒸气遇火即燃 |
| 浓酸/浓碱 | 稀释浓酸时**酸入水**（缓慢将酸加入水中搅拌） | 大量放热，"酸入水"可防止局部过热沸腾飞溅 |
| 有毒气体 | 在通风橱中操作 | $\text{Cl}_2$、$\text{SO}_2$、$\text{H}_2\text{S}$、$\text{CO}$、$\text{Br}_2$ 等均有毒 |
| 化学品标签 | 所有试剂瓶必须标注名称和浓度 | 防止误用造成事故 |
| 易燃气体 | 使用前检验纯度 | $\text{H}_2$、$\text{CH}_4$ 等与空气混合达爆炸极限 |
| 重金属盐 | 避免直接接触，用后洗手 | $\text{Pb}^{2+}$、$\text{Hg}^{2+}$、$\text{Cd}^{2+}$ 等有毒 |
| 废弃液处理 | 不可倒入水槽，应分类回收 | 腐蚀管道、污染环境、可能发生危险反应 |

### C. 实验结果的表示——有效数字与误差

**有效数字 (Significant Figures)**：

在化学实验数据中，有效数字反映测量的**精度**。规则包括：

- 所有**非零数字**均为有效数字（1234 → 4 位）
- 数字之间的**零**为有效数字（1002 → 4 位）
- 小数点后末尾的**零**为有效数字（1.200 → 4 位）
- 数字前的**零**不计数（0.0012 → 2 位）
- **科学计数法**可明确有效数字（$1.20 \times 10^3$ → 3 位）

**实验计算中的有效数字规则**：
- **加减法**：以小数点后位数最少的数为准 $12.5 + 1.23 = 13.7$
- **乘除法**：以有效数字位数最少的数为准 $12.5 \times 1.2 = 15$（而非 15.0）

**准确度与精密度**：
- **准确度 (Accuracy)**：测量值与真实值的接近程度——由**系统误差**决定
- **精密度 (Precision)**：多次测量值之间的一致程度——由**随机误差**决定

**误差分类**：

| 误差类型 | 来源 | 特征 | 改善方法 |
|---------|------|------|---------|
| **系统误差** | 仪器未校准、方法缺陷 | 单向偏差（总是偏大或偏小）| 校准仪器、改进方法 |
| **随机误差** | 操作者判断波动、环境微变 | 大小方向不定 | 多次测量取平均 |

### D. 常见实验考点的标准答法模板

**问：为什么量取液体时不能用待量取的液体润洗量筒？**
答：*因为量筒的设计是"量入式"——刻度已考虑了内壁残留液体。润洗会使内壁附着的液体多于设计状态，导致量取的液体体积偏大。*

**问：为什么滴定管在使用前要用待装液润洗？**
答：*如果不润洗，内壁残留的水分会稀释滴定剂，导致消耗的滴定剂体积偏大，使计算结果偏高。*

**问：为什么过滤操作中液面要低于滤纸边缘？**
答：*如果液面高于滤纸边缘，液体可能直接从滤纸与漏斗的缝隙流过（不经滤纸过滤），导致滤液浑浊。*

**问：为什么蒸发结晶时不能把水完全蒸干？**
答：*当大部分水蒸发后，残留的水分用余热即可蒸干。若继续加热至完全蒸干，晶体可能因过热而飞溅，且杂质会一同析出。*

**问：为什么配制溶液时容量瓶不能直接加热？**
答：*容量瓶为精密量器，加热会导致玻璃膨胀变形，使容积不准确。配制时若需加热溶解溶质，应先在烧杯中溶解并冷却至室温后再转移至容量瓶。*

### E. 气体的制备与收集方法（拓展／选读）

**E.1 气体发生装置的选择**

在中学化学中，气体的制备通常使用**启普发生器 (Kipp's Apparatus)** 或**简易气体发生装置**（锥形瓶+分液漏斗+导管+橡皮塞）。

| 反应状态 | 示例 | 发生装置 |
|---------|------|---------|
| 固体 + 液体（不加热） | $\text{CaCO}_3 + \text{HCl} \rightarrow \text{CO}_2$ | 锥形瓶 + 分液漏斗 |
| 固体 + 液体（可加热） | $\text{MnO}_2 + \text{HCl} \rightarrow \text{Cl}_2$ | 圆底烧瓶 + 分液漏斗 + 酒精灯 |
| 固体 + 固体（加热） | $\text{KClO}_3 + \text{MnO}_2 \xrightarrow{\Delta} \text{O}_2$ | 试管 + 酒精灯（固体加热装置）|
| 液体 + 液体（加热） | $\text{C}_2\text{H}_5\text{OH} + \text{H}_2\text{SO}_4 \xrightarrow{\Delta} \text{C}_2\text{H}_4$ | 圆底烧瓶 + 酒精灯 + 温度计 |

**E.2 气体的收集方法**

**方法一：排水集气法 (Collection over Water)**

适用于**难溶于水或微溶于水**的气体：$\text{O}_2$、$\text{H}_2$、$\text{CO}$、$\text{CH}_4$、$\text{NO}$（但 $\text{NO}$ 遇 $\text{O}_2$ 迅速被氧化为 $\text{NO}_2$ 故仍需小心）。

**装置**：水槽 + 装满水的集气瓶（用玻璃片盖住瓶口，倒扣入水中）→ 导管伸入瓶口下方 → 气体进入集气瓶后排出瓶内的水

**纯度判断**：当集气瓶口有气泡逸出时，说明气体已收集满。此时在水面下用玻璃片盖住瓶口，取出正放（密度大于空气的气体）或继续倒置（密度小于空气的气体）。

**优点**：收集到的气体**纯度高**（不含空气）；可观察气泡速度判断气体生成速率。

**缺点**：气体必须不溶于水且不与水反应；气体潮湿（含水蒸气）。

**方法二：向上排空气法 (Upward Delivery)**

适用于**密度比空气大**的气体：$\text{CO}_2$、$\text{Cl}_2$、$\text{SO}_2$、$\text{HCl}$、$\text{O}_2$。

**装置**：集气瓶正放 → 导管插入瓶底（气体从下方进入，将空气从瓶口推出）

**验满方法**：
- $\text{CO}_2$：用燃着的木条放在瓶口——**木条熄灭**
- $\text{O}_2$：用带火星的木条放在瓶口——**木条复燃**
- $\text{Cl}_2$：用湿润的淀粉碘化钾试纸放在瓶口——**试纸变蓝**

**优点**：操作简单；气体干燥。

**缺点**：纯度不如排水法（空气不易排尽）；$\text{Cl}_2$、$\text{SO}_2$、$\text{HCl}$ 等有毒气体需在通风橱中操作且尾气需处理。

**方法三：向下排空气法 (Downward Delivery)**

适用于**密度比空气小**的气体：$\text{H}_2$、$\text{NH}_3$、$\text{CH}_4$。

**装置**：集气瓶倒置 → 导管插入瓶底（气体从下方进入，将空气从瓶口向下推出）

**验满方法**：
- $\text{H}_2$：点燃木条放在瓶口——**爆鸣声**
- $\text{NH}_3$：湿润红色石蕊试纸放在瓶口——**变蓝**

**E.3 收集方法速查**

| 气体 | 收集方法 | 验满 / 检验 |
|------|-------------|---------|
| $\text{O}_2$ | 排水法或向上排空气法 | 带火星木条复燃 |
| $\text{H}_2$ | 排水法或向下排空气法 | 点燃爆鸣声 |
| $\text{CO}_2$ | 向上排空气法 | 石灰水变浑浊 |
| $\text{NH}_3$ | 向下排空气法 | 红色石蕊试纸变蓝 |
| $\text{Cl}_2$ | 向上排空气法 | 淀粉碘化钾试纸变蓝 |
| $\text{SO}_2$ | 向上排空气法 | $\text{KMnO}_4$ 紫色褪去 |

以上气体制备与收集装置属于拓展／选读内容：本考纲第 12 章条款只列气体检验（§12.5.5），未列出气体制备试剂、方程式或发生装置；气体的鉴定以 §12.5.5 的检验与现象为准。

### F. 色谱法的详细操作步骤

**F.1 纸色谱 (Paper Chromatography) 原理**（选读）

**色谱法 (Chromatography)** 是一种基于**分配平衡**的分离技术。其核心原理是：不同物质在**固定相 (Stationary Phase)** 和**移动相 (Mobile Phase)** 之间的分配系数不同，因此在流动过程中迁移速率不同，从而实现分离。

在纸色谱中：
- **固定相**：滤纸纤维素中吸附的水分子
- **移动相**：有机溶剂或水（称为**展开剂/developing solvent**）
- **分配平衡**：溶质在移动相中溶解并随其移动，与固定在滤纸上的水分子之间不断建立分配平衡

**F.2 纸色谱的详细操作步骤**

**实验目的**：分离混合色素（如墨水、食品色素、植物色素）并计算各成分的 $R_f$ 值。

**装置**：层析缸（或大试管 + 橡皮塞）、色谱滤纸（或普通滤纸）、毛细管、展开剂、剪刀、尺子、铅笔

**详细步骤**：

| 步序 | 操作 | 要点说明 |
|------|------|---------|
| 1 | 裁取一张长约 10 cm、宽约 6 cm 的滤纸条 | 滤纸宽度以能放入层析缸/试管且不碰壁为准 |
| 2 | 在距滤纸底边约 1.5 cm 处用**铅笔**轻画一条**基线**（start line）| 必须用铅笔——墨水会被展开剂溶解，干扰实验结果 |
| 3 | 在基线上用**毛细管**分别点样——样品之间间隔约 1 cm | 每个样点直径不超过 2-3 mm；可用吹风机吹干后重复点样多次以增大浓度 |
| 4 | 在层析缸底部加入展开剂（高度不超过基线）| 展开剂液面必须**低于基线**，否则样品会直接溶解到展开剂中 |
| 5 | 将滤纸条悬挂在层析缸中（基线下端浸入展开剂中）| 滤纸条不可触碰缸壁，展开剂通过毛细作用上升 |
| 6 | 盖上层析缸盖子（密封），静置 | 展开剂蒸气使缸内形成饱和蒸气氛围 |
| 7 | 当展开剂上升至距滤纸顶端约 1 cm 处时取出滤纸 | 立即用铅笔标记**溶剂前沿 (solvent front)** 的位置 |
| 8 | 在通风处晾干滤纸 | 使展开剂挥发，固定色素斑点 |
| 9 | 用铅笔圈出各色斑的中心，计算 $R_f$ 值 | $R_f = \frac{\text{色斑中心到基线的距离}}{\text{溶剂前沿到基线的距离}}$ |

**F.3 关键操作原理**

**为什么基线必须用铅笔？**
墨水和圆珠笔中的色素会溶于展开剂中，在色谱图上产生额外的斑点，干扰样品的分析。铅笔的碳不溶于任何溶剂，不会对实验结果产生影响。

**为什么展开剂液面必须低于基线？**
如果样点直接浸入展开剂中，样品中的各组分会在展开剂中直接溶解扩散而非通过色谱过程分离，导致斑点扩散变宽，无法有效分离。

**为什么层析缸要密封？**
密封使缸内空间被展开剂蒸气饱和，防止展开剂在滤纸表面挥发过快导致溶剂前沿不平整（边缘上升速度大于中央，形成"弧线"前沿）。

**F.4 $R_f$ 值的意义与影响因素**

$R_f$ 值（保留因子/比移值）在固定条件下是物质的**特征值**，用于**鉴定未知物质**。

$$R_f = \frac{\text{色斑中心到基线的距离}}{\text{溶剂前沿到基线的距离}}$$

**影响 $R_f$ 值的因素**（注意：$R_f$ 值不是绝对的！不同条件下数据不同）：
- **展开剂的组成**（不同极性/配比的溶剂产生不同 $R_f$ 值）
- **温度**（温度影响分配系数）
- **滤纸的种类**（不同品牌的滤纸含水量和厚度不同）
- **pH 值**（对于酸碱指示剂等可电离物质，pH 影响其电荷状态，进而影响分配行为）

**F.5 色谱法的应用**

- **定性分析**：将未知样品的色谱图与已知标准样品的色谱图对比，若 $R_f$ 值相同，则可能为同一物质
- **纯度检测**：纯物质在色谱图上只产生一个斑点；多个斑点说明有杂质
- **分离提纯**：制备色谱法可分离混合物成分，供进一步分析使用
- **食品/药品分析**：检测食品中的添加剂、药物中的杂质

**示例**：如果某混合物的色谱图分离出三个不同颜色的斑点，$R_f$ 值分别为 0.25、0.50 和 0.75，说明该混合物至少含有三种不同的成分。

---

---
