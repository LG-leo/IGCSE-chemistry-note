# Topic 12: Experimental Techniques and Chemical Analysis — 深度原理扩展

---


## 12.1 Experimental Design — 实验设计


### 12.1.1 实验测量的基础概念 (Fundamental Concepts of Experimental Measurements)

化学是一门**定量科学**，任何实验都离不开对物理量的精确测量。测量的本质是将待测物理量与一个**标准单位**进行比较。在化学实验中，最基本、最核心的可测量物理量包括：**时间 (time)**、**温度 (temperature)**、**质量 (mass)** 和 **体积 (volume)**。每个物理量的测量都对应着特定设计的仪器，而仪器的选择直接决定了测量结果的**精度 (precision)** 和**准确度 (accuracy)**。
Chemistry is a **quantitative science**, and every experiment relies on the precise measurement of physical quantities. The essence of measurement is comparing a quantity to be measured against a **standard unit**. In chemical experiments, the most fundamental and core measurable physical quantities include: **time**, **temperature**, **mass**, and **volume**. Each physical quantity corresponds to specifically designed instruments, and the choice of instrument directly determines the **precision** and **accuracy** of the measurement results.


### 12.1.2 时间测量仪器 (Time Measurement Instruments)

**秒表 (Stop-watch)** 是化学动力学实验中最核心的时间测量工具。其工作原理基于**石英晶体的压电效应**——当施加电场时，石英晶体以极其稳定的频率振动，通过计数振动次数来实现精确计时。秒表的最小分度值（通常为 0.01 s 或 0.1 s）决定了测量的**分辨率 (resolution)**，但在实际操作中，人为反应延迟（通常在 0.2-0.3 s 之间）才是制约测量精度的主要因素。因此，当反应速率极快时，应当采用**数据采集器 (data logger)** 配合传感器进行自动计时，以消除人为误差。
**Stop-watches** are the most essential time-measuring tools in chemical kinetics experiments. Their operating principle is based on the **piezoelectric effect of quartz crystals** — when an electric field is applied, the quartz crystal vibrates at an extremely stable frequency. By counting these vibrations, precise time measurement is achieved. The smallest scale division of a stop-watch (typically 0.01 s or 0.1 s) determines the **resolution** of the measurement. However, in practical operation, human reaction delay (typically between 0.2–0.3 s) is the main factor limiting measurement precision. Therefore, when reaction rates are very fast, **data loggers** with sensors should be used for automatic timing to eliminate human error.


### 12.1.3 温度测量仪器 (Temperature Measurement Instruments)

**温度计 (Thermometer)** 的测温原理基于物质的热膨胀性质。常见的**液体玻璃温度计**利用汞或酒精的热胀冷缩——温度升高时，液体体积膨胀，沿毛细管上升；温度降低时，液体体积收缩，液柱下降。温度计的**量程 (range)** 和**分度值 (scale division)** 必须与实验需求匹配：
**Thermometers** operate on the principle of **thermal expansion** of substances. Common **liquid-in-glass thermometers** utilise the expansion of mercury or alcohol — when temperature rises, the liquid volume increases and the column rises along the capillary tube; when temperature falls, the liquid contracts and the column descends. The **range** and **scale division** of a thermometer must match the experimental requirements:

- **普通温度计**：量程 $-10^\circ\text{C}$ 至 $110^\circ\text{C}$，分度值 $1^\circ\text{C}$，适用于日常实验
- **Ordinary thermometer**: Range $-10^\circ\text{C}$ to $110^\circ\text{C}$, scale division $1^\circ\text{C}$, suitable for routine experiments
- **贝克曼温度计 (Beckmann thermometer)**：分度值可达 $0.01^\circ\text{C}$，专用于精密量热实验
- **Beckmann thermometer**: Scale division up to $0.01^\circ\text{C}$, specifically designed for precise calorimetric experiments

温度测量的一个核心原理是**热平衡 (thermal equilibrium)**——温度计必须与被测系统充分接触，直至两者的温度完全相同，此时读数才代表系统的真实温度。如果温度计从系统中取出后读数，由于环境温度的影响，读数将偏离真实值。
A core principle of temperature measurement is **thermal equilibrium** — the thermometer must be in full contact with the system being measured until the temperatures of both are identical. Only then does the reading represent the true temperature of the system. If the thermometer is read after being removed from the system, the reading will deviate from the true value due to the influence of the ambient temperature.

**温度校准**是一个不可忽略的问题。温度计的刻度基于**固定点校准法**——以水的冰点（$0^\circ\text{C}$）和沸点（$100^\circ\text{C}$，标准大气压下）作为两个基准点。如果温度计的读数在此两点处存在偏差，则所有测量值都需进行校正。
**Temperature calibration** is a non-negligible issue. Thermometer scales are based on the **fixed-point calibration method** — using the freezing point ($0^\circ\text{C}$) and boiling point ($100^\circ\text{C}$, under standard atmospheric pressure) of water as two reference points. If the thermometer reading deviates at these two points, all measured values require correction.


### 12.1.4 质量测量仪器 (Mass Measurement Instruments)

**天平 (Balance)** 的测量原理经历了从机械到电子的演变。在 IGCSE 层面主要使用两种：
**Balances** have evolved from mechanical to electronic principles. At the IGCSE level, two main types are used:

**电子天平 (Electronic Balance / Digital Balance)** 的工作原理基于**电磁力补偿 (electromagnetic force compensation)**——当待测物体置于秤盘上时，传感器检测到位移，电磁线圈产生一个与重力大小相等、方向相反的力使秤盘恢复到原始位置，这个补偿电流的大小与质量成正比。电子天平的分度值通常为 $0.01\,\text{g}$ 或 $0.001\,\text{g}$。
**Electronic Balances (Digital Balances)** operate on the principle of **electromagnetic force compensation** — when an object is placed on the pan, a sensor detects displacement, and an electromagnetic coil generates a force equal in magnitude but opposite in direction to gravity, restoring the pan to its original position. The magnitude of this compensating current is proportional to the mass. The scale division of an electronic balance is typically $0.01\,\text{g}$ or $0.001\,\text{g}$.

使用天平时必须理解以下原理：
When using a balance, the following principles must be understood:
- **校准 (Calibration)**：天平在使用前必须用标准砝码校准，因为重力加速度随地理位置而变化
- **Calibration**: The balance must be calibrated with standard masses before use because gravitational acceleration varies with geographical location
- **水平调节 (Levelling)**：天平必须放置在水平台面上，否则重力分量会导致系统性误差
- **Levelling**: The balance must be placed on a level surface; otherwise, gravitational components will cause systematic errors
- **零点漂移 (Zero Drift)**：电子元器件受温度影响可能产生零点漂移，因此称量前必须先归零
- **Zero Drift**: Electronic components may experience zero drift due to temperature effects, so the balance must be zeroed before each weighing
- **误差传递 (Error Propagation)**：当使用"差量法"（称量反应前后的质量差，如测量 $\text{CO}_2$ 气体逸出量）时，两次称量的误差会叠加
- **Error Propagation**: When using the "method of differences" (weighing before and after a reaction, e.g., measuring $\text{CO}_2$ gas release), the errors from two weighings are superimposed


### 12.1.5 体积测量仪器 (Volume Measurement Instruments)

体积测量是化学实验中最精细的操作环节，不同的仪器在设计原理上存在本质差异。
Volume measurement is one of the most precise operations in chemical experiments, with different instruments having fundamentally different design principles.

**滴定管 (Burette)**：
**Burette**:
滴定管是用于精确**放出**可变体积液体的仪器，其设计基于以下原理：
A burette is an instrument for precisely **dispensing** variable volumes of liquid. Its design is based on the following principles:
- 细长的均匀玻璃管使得单位体积对应的液柱高度变化显著，从而提高读数精度
- The slender, uniformly-bore glass tube ensures significant changes in liquid column height per unit volume, thereby improving reading precision
- **活栓 (stopcock)** 控制流速，可精确到一滴（约 $0.05\,\text{cm}^3$）
- The **stopcock** controls flow rate, with precision down to one drop (approximately $0.05\,\text{cm}^3$)
- 读数时需观察**弯月面 (meniscus)** 的最低点，这是由于水的内聚力大于水与玻璃的附着力，在玻璃表面形成下凹弯月面（汞则形成上凸弯月面）
- Readings must be taken at the **lowest point of the meniscus**; this is because the cohesive forces within water are greater than the adhesive forces between water and glass, forming a concave meniscus (mercury forms a convex meniscus)
- 标准滴定管容量为 $50.00\,\text{cm}^3$，分度值为 $0.1\,\text{cm}^3$，可估读到 $0.01\,\text{cm}^3$
- Standard burettes have a capacity of $50.00\,\text{cm}^3$ with a scale division of $0.1\,\text{cm}^3$, and can be estimated to $0.01\,\text{cm}^3$

$$\text{读取体积} = V_{\text{终}} - V_{\text{始}}$$

**容量移液管 (Volumetric Pipette)**：
**Volumetric Pipette**:
移液管是用于精确**移取**固定体积液体的仪器。其原理是利用**虹吸作用**——当液体被吸入刻度线上方后，通过控制食指的密封程度使液面缓慢下降到刻度线，此时移液管内含有恰好标定体积的液体。释放时，液体依靠重力自然流出，残留在管尖的一小部分液体**不应吹出**，因为移液管在校准时已将这一残留量纳入考虑。常见规格有 $10.00\,\text{cm}^3$、$20.00\,\text{cm}^3$ 和 $25.00\,\text{cm}^3$。
A volumetric pipette is an instrument for precisely **transferring** a fixed volume of liquid. Its principle utilises **siphoning action** — after liquid is drawn above the calibration mark, controlling the sealing of the fingertip allows the liquid level to slowly descend to the mark. At this point, the pipette contains precisely the calibrated volume. When released, the liquid flows out by gravity. The small amount remaining at the tip **must not be blown out**, because the pipette's calibration already accounts for this residual amount. Common sizes include $10.00\,\text{cm}^3$, $20.00\,\text{cm}^3$, and $25.00\,\text{cm}^3$.

**量筒 (Measuring Cylinder)**：
**Measuring Cylinder**:
量筒用于粗略测量液体体积，其设计基于**阿基米德排水原理的逆向应用**——一定体积的液体在柱形容器中占据与之成正比的高度。量筒的分度值远大于滴定管和移液管，通常为 $1\,\text{cm}^3$ 或 $0.5\,\text{cm}^3$，适合不需要高精度的操作。使用时必须放置在水平台面上垂直读数，视线与弯月面最低点平齐（**视差消除**）。
Measuring cylinders are used for approximate volume measurements. Their design is based on the **reverse application of Archimedes' displacement principle** — a given volume of liquid occupies a height proportional to it in a cylindrical container. The scale division of a measuring cylinder is much larger than that of a burette or volumetric pipette, typically $1\,\text{cm}^3$ or $0.5\,\text{cm}^3$, making it suitable for operations not requiring high precision. When in use, it must be placed on a level surface and read vertically, with the line of sight level with the lowest point of the meniscus (**parallax elimination**).

**气体注射器 (Gas Syringe)**：
**Gas Syringe**:
气体注射器是专门用于测量**气体体积**的仪器。其核心结构是一个带有活塞的密封玻璃筒，当气体通过导管进入注射器时，推动活塞向外移动，通过刻度读取气体体积。气体注射器的最大优势在于可以在**密闭系统**中实时监控气体产生量，适用于反应速率研究。典型容量为 $100\,\text{cm}^3$ 或 $50\,\text{cm}^3$，分度值为 $1\,\text{cm}^3$。
A gas syringe is a specialised instrument for measuring **gas volumes**. Its core structure is a sealed glass barrel with a plunger. When gas enters the syringe through tubing, it pushes the plunger outward, and the volume is read from the scale. The greatest advantage of the gas syringe is that it allows **real-time monitoring** of gas production within a **closed system**, making it suitable for reaction rate studies. Typical capacities are $100\,\text{cm}^3$ or $50\,\text{cm}^3$, with a scale division of $1\,\text{cm}^3$.

使用气体注射器时必须考虑**温度效应**——温度变化会使气体体积改变，即使物质总量 $n$ 不变。因此，在比较不同时间点的体积读数时，必须确保温度恒定，或进行温度校正。
If the temperature changes during the experiment, even if the amount of substance $n$ remains constant, the volume $V$ will change due to variations in $T$. Therefore, when comparing volume readings at different times, the temperature must be kept constant, or a temperature correction must be applied.

### 12.1.6 实验方案的优劣评价原则 (Principles for Evaluating Experimental Methods)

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


### 12.1.7 溶液的基本概念 (Basic Concepts of Solutions)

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


### 12.1.8 数据表设计与异常值处理（Designing Data Tables & Handling Anomalous Results） (Designing Data Tables and Handling Anomalous Results)

**数据表的基本规范**（Paper 5/6 直接考"设计表格"）：
**Basic rules for data tables** (Paper 5/6 directly asks you to "design a table"):
- **列标题必须包含物理量名称和单位**，单位用斜杠表示：如 `Volume of gas / cm³`、`Mass / g`、`Time / s`
- **Column headings must include both the physical quantity and its unit**, with the unit written after a slash: e.g. `Volume of gas / cm³`, `Mass / g`, `Time / s`
- 表格的**第一列通常是自变量**（实验者改变的量），后续列是因变量（被测量的量）
- The **first column is usually the independent variable** (the quantity the experimenter changes); subsequent columns are dependent variables (quantities measured)
- 因变量的多次重复读数应**分行排列**（如 Reading 1, 2, 3），最后一列留出 **Mean（平均值）**
- Repeated readings of the dependent variable should be **listed in separate rows** (e.g. Reading 1, 2, 3), with a final column left for the **Mean**
- 数字的小数位数应与仪器精度一致（如滴定管读到 0.05 cm³ 或 0.10 cm³，不可写 0.123 cm³）
- The number of decimal places must match the precision of the apparatus (e.g. a burette is read to 0.05 cm³ or 0.10 cm³, never 0.123 cm³)

**平均值与异常值**：
**Means and anomalous results**:
- 重复测量的目的是**减小随机误差**，取平均值是最常用的手段
- The purpose of repeating measurements is to **reduce random errors**; taking the mean is the most common technique
- **异常值（anomalous result / outlier）**：与其余数据明显不一致的读数，通常由操作失误（读错刻度、漏加试剂、仪器抖动）造成
- **Anomalous result (outlier)**: a reading clearly inconsistent with the rest, usually caused by operator error (misreading the scale, missing a reagent, shaking the apparatus)
- 异常值的处理：**在表格中照实记录**（不可随意涂改），计算平均值时**排除**，并在答案中说明"该值被判定为异常值并舍弃"
- Handling: **record it honestly in the table** (never falsify it), **exclude it when calculating the mean**, and state in your answer that "this value was judged anomalous and discarded"
- 判定标准（简化版）：与平均值偏差明显超过其余数据离散程度的值；或超出合理物理范围的值
- Simple criterion: a value whose deviation from the mean clearly exceeds the scatter of the remaining data, or one that falls outside a physically reasonable range

**有效数字的一致性**：同一列数据的有效数字位数应一致（如 24.0、23.9、24.1），不可混用 24 与 23.95。
**Consistency of significant figures**: values in the same column should have the same number of significant figures (e.g. 24.0, 23.9, 24.1) — never mix 24 with 23.95.


### 12.1.9 百分比误差与不确定度（Percentage Error and Uncertainty）

**不确定度（uncertainty）**：任何测量仪器都有精度限制，仪器的最小刻度决定了一次读数的**最大可能误差**。常见仪器的读数精度（IGCSE 常考）：
**Uncertainty**: every measuring instrument has a precision limit; the smallest scale division determines the **maximum possible error** of one reading. Common instrument precisions (frequently examined):

| 仪器 | 一次读数不确定度 | 说明 |
|------|----------------|------|
| 量筒（measuring cylinder）| ±0.5 cm³ | 粗量器 |
| 滴定管（burette）| ±0.05 cm³ | 需读数两次（初读+终读），总不确定度 ±0.10 cm³ |
| 移液管（pipette）| ±0.06 cm³ | 单刻度，精度高 |
| 温度计 | ±0.5 °C | 取决于刻度间隔 |
| 电子天平 | ±0.01 g 或 ±0.001 g | 取决于量程与精度 |

| Instrument | Uncertainty per reading | Notes |
|------|----------------|------|
| Measuring cylinder | ±0.5 cm³ | rough measure |
| Burette | ±0.05 cm³ | read twice (initial + final), total uncertainty ±0.10 cm³ |
| Pipette | ±0.06 cm³ | single graduation, high precision |
| Thermometer | ±0.5 °C | depends on the scale interval |
| Digital balance | ±0.01 g or ±0.001 g | depends on range and precision |

**百分比误差公式**：
**Percentage error formula**:

$$\text{Percentage error} = \frac{\text{uncertainty}}{\text{measured value}} \times 100\%$$

**示例**：用 ±0.5 cm³ 的量筒量取 25.0 cm³ 液体，百分比误差 = 0.5/25.0 × 100% = 2.0%。若改用 ±0.06 cm³ 的移液管，误差降为 0.24%。
**Example**: measuring 25.0 cm³ with a ±0.5 cm³ measuring cylinder gives a percentage error of 0.5/25.0 × 100% = 2.0%. Using a ±0.06 cm³ pipette instead reduces the error to 0.24%.

**减小百分比误差的方法**：
**Ways to reduce percentage error**:
1. **量取更大的体积/质量**（误差分母增大）——如用 25.0 cm³ 移液管代替 10.0 cm³
1. **Measure larger volumes/masses** (the denominator of the error increases) — e.g. use a 25.0 cm³ pipette instead of a 10.0 cm³ one
2. **选用更精确的仪器**（误差分子减小）
2. **Choose more precise apparatus** (the numerator of the error decreases)
3. **重复测量取平均**（减小随机误差，不减小系统误差）
3. **Repeat measurements and take the mean** (reduces random error, not systematic error)
4. **加热至恒重**（确保反应/干燥完全，避免称量误差）
4. **Heat to constant mass** (ensures the reaction/drying is complete, avoiding weighing errors)
5. **使用 data logger 和数据传感器**（自动记录，消除人为读数误差）
5. **Use a data logger and data sensors** (automatic recording, eliminating human reading errors)

**系统误差 vs 随机误差**（与 12.1.6 呼应）：
**Systematic vs random errors** (echoing 12.1.6):
- **系统误差**：由仪器未校准、方法缺陷、试剂不纯造成，使结果**总是偏高或总是偏低**，重复测量无法消除
- **Systematic error**: caused by uncalibrated instruments, flawed methods, or impure reagents; the result is **always too high or always too low**; repeating measurements cannot eliminate it
- **随机误差**：由读数、环境微小波动造成，方向随机，**取平均可减小**
- **Random error**: caused by reading and small environmental fluctuations; direction is random; **taking the mean reduces it**

---


## 12.2 Acid-Base Titrations — 酸碱滴定


### 12.2.1 滴定法的基本原理 (Fundamental Principles of Titration)

酸碱滴定是一种**定量分析技术 (quantitative analytical technique)**，其核心原理基于**中和反应 (neutralisation reaction)**：
Acid-base titration is a **quantitative analytical technique** whose core principle is based on the **neutralisation reaction**:

$$\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$$

滴定的本质是：将已知浓度的溶液（**滴定剂/titrant**）从滴定管中逐步加入到已知体积的未知浓度溶液中（**分析物/analyte**），通过观察**指示剂 (indicator)** 的颜色变化来确定反应恰好完全的那一刻——即**计量点 (stoichiometric point / equivalence point)**。
The essence of titration is: a solution of known concentration (the **titrant**) is gradually added from a burette to a known volume of a solution of unknown concentration (the **analyte**). By observing the colour change of an **indicator**, the moment when the reaction is exactly complete is identified — this is the **stoichiometric point (equivalence point)**.


### 12.2.2 滴定装置的核心组件 (Core Components of the Titration Apparatus)

**滴定管 (Burette)**：
**Burette**:
滴定管的设计体现了几何精度与流体力学原理的结合。管身的均匀内径确保每单位高度对应的体积变化一致，从而将体积读数转化为线性位移进行测量。滴定管的精密刻度使得操作者可以精确控制加入液体的量，最小可达约 $0.05\,\text{cm}^3$（一滴）。读数时，必须将滴定管**垂直固定**在铁架台上，眼睛水平对齐弯月面最低点，以消除**视差 (parallax error)**。
The design of the burette embodies a combination of geometric precision and fluid dynamics principles. The uniform internal diameter ensures that the volume change per unit height is consistent throughout, effectively converting volume measurements into linear displacement readings. The precision scale allows the operator to control the added liquid with great accuracy, down to approximately $0.05\,\text{cm}^3$ (one drop). When reading, the burette must be **vertically clamped** to a stand, with the eye level with the lowest point of the meniscus to eliminate **parallax error**.

**容量移液管 (Volumetric Pipette)**与**洗耳球 (Pipette Filler)**：
**Volumetric Pipette and Pipette Filler**:
移液管通过精确的容积标定来保证取液精度。使用洗耳球吸取液体的过程中，必须遵守一个关键原则：**绝不能直接用嘴吸取**，这是出于安全考虑，防止酸、碱或有毒液体进入口腔。移液管的使用流程隐含了**润洗 (rinsing)** 原理——在正式取液前，先用待取液体润洗移液管 2-3 次，目的是除去管内残留的水分，避免稀释待测溶液。这一操作的物理原理是：残留水分会改变原溶液的浓度，破坏定量分析的基础。
The volumetric pipette ensures precise liquid transfer through accurate volume calibration. When using a filler to draw up liquid, one crucial principle must be followed: **the mouth must never be used for pipetting**. This is a safety consideration to prevent acids, alkalis, or toxic liquids from entering the mouth. The procedure of using a pipette embodies the principle of **rinsing** — before drawing the test liquid, the pipette is rinsed 2–3 times with the liquid to be measured. The purpose is to remove residual water inside the pipette, preventing dilution of the test solution. The physical rationale is that residual water would alter the concentration of the original solution, undermining the basis of quantitative analysis.

**锥形瓶 (Conical Flask / Erlenmeyer Flask)**：
**Conical Flask (Erlenmeyer Flask)** :
锥形瓶的设计具有特殊的功能性考量：其窄口设计在摇动时有效防止液体飞溅；锥形瓶底部宽阔，便于用磁力搅拌器搅拌或用手摇动，使滴定剂与分析物充分混合。滴定时应当在锥形瓶下方放置**白纸**，以便更清晰观察指示剂颜色变化。
The conical flask has specific functional design considerations: its narrow neck effectively prevents liquid splashing during swirling; its wide base facilitates thorough mixing of the titrant and analyte, either by magnetic stirrer or manual swirling. During titration, a **white tile** should be placed under the conical flask to make the indicator colour change more clearly visible.


### 12.2.3 滴定指示剂的原理 (Principles of Titration Indicators)

酸碱指示剂本身是**弱有机酸或弱碱**，其分子结构在 **共轭酸形式 (HIn)** 与**共轭碱形式 (In$^-$)** 之间具有不同的颜色。这两种形式之间存在一个**质子转移平衡**：
Acid-base indicators are themselves **weak organic acids or bases**, whose molecular structures exhibit different colours between their **conjugate acid form (HIn)** and **conjugate base form (In$^-$)** . A **proton transfer equilibrium** exists between these two forms:

$$\text{HIn}(aq) \rightleftharpoons \text{H}^+(aq) + \text{In}^-(aq)$$

$$\text{颜色 A} \quad \quad \text{颜色 B}$$

根据 Le Chatelier 原理：
According to Le Chatelier's principle:
- 在酸性环境中（高 $[\text{H}^+]$），平衡向左移动，**颜色 A** 占主导
- In an acidic environment (high $[\text{H}^+]$), the equilibrium shifts left, and **Colour A** dominates
- 在碱性环境中（低 $[\text{H}^+]$），平衡向右移动，**颜色 B** 占主导
- In an alkaline environment (low $[\text{H}^+]$), the equilibrium shifts right, and **Colour B** dominates

指示剂的**变色范围 (colour change interval)** 由其解离常数 $K_{\text{In}}$ 决定：
The **colour change interval** of an indicator is determined by its dissociation constant $K_{\text{In}}$:

$$K_{\text{In}} = \frac{[\text{H}^+][\text{In}^-]}{[\text{HIn}]}$$

人类肉眼在 $[\text{In}^-]/[\text{HIn}] \approx 10$ 或 $\approx 0.1$ 时才能可靠地察觉到颜色变化，对应的 pH 范围约为：
The human eye can reliably detect colour changes only when $[\text{In}^-]/[\text{HIn}] \approx 10$ or $\approx 0.1$, corresponding to a pH range of approximately:

$$\text{pH} = \text{p}K_{\text{In}} \pm 1$$

选择指示剂的核心原则是：指示剂的**变色范围**必须完全或大部分落在滴定**突跃范围**（计量点附近 pH 急剧变化的区间）之内。
The core principle for selecting an indicator is: the **colour change interval** of the indicator must completely or largely fall within the **titration jump range** (the range near the equivalence point where pH changes abruptly).


### 12.2.4 滴定终点的判定 (Determining the End-Point)

**终点 (end-point)** 是指示剂发生颜色变化时对应的那一刻，而**计量点 (equivalence point)** 是理论上酸和碱恰好完全反应的那一点。滴定分析的理想目标是使这两个点**尽可能重合**。终点的判定方式因指示剂类型而异：
The **end-point** is the moment when the indicator changes colour, while the **equivalence point** is the theoretical point at which the acid and base have exactly completely reacted. The goal of titration analysis is to make these two points **coincide as closely as possible**. The method of determining the end-point varies depending on the type of indicator:

- **酚酞 (Thymolphthalein)**：在酸性溶液中无色，在碱性溶液中变为蓝色。终点是从无色到第一次出现稳定的淡蓝色。
- **Thymolphthalein**: Colourless in acidic solutions, turns blue in alkaline solutions. The end-point is from colourless to the first appearance of a stable pale blue colour.
- **甲基橙 (Methyl orange)**：在酸性溶液中红色，在碱性溶液中黄色。终点是从红色经橙色变为黄色。
- **Methyl orange**: Red in acidic solutions, yellow in alkaline solutions. The end-point is from red, through orange, to yellow.

操作中的关键技巧：当接近终点时，应当 **"半滴半滴"地加入**滴定剂——先打开活栓让半滴液体挂在滴定管尖端，用锥形瓶内壁接触这半滴液体，再用洗瓶冲洗内壁并摇匀。这种操作大幅提高了终点的精确定位能力。
A key operational technique: when approaching the end-point, the titrant should be added **"half-drop by half-drop"** — first open the stopcock to let half a drop hang at the tip of the burette, touch this half-drop to the inner wall of the conical flask, then rinse the wall with deionised water and swirl. This operation significantly improves the precision of locating the end-point.


### 12.2.5 滴定误差的物理化学来源 (Physicochemical Sources of Titration Errors)

滴定中的误差来源极其多样，理解其原理是提高实验质量的前提：
Understanding the diverse sources of error in titration is a prerequisite for improving experimental quality:

**操作误差**：
**Operational Errors**:
- **读数误差**：视线未与弯月面最低点平齐导致视差
- **Reading error**: Line of sight not level with the lowest point of the meniscus, causing parallax
- **滴定管漏液**：活栓未完全关闭，导致滴定剂持续漏出
- **Burette leakage**: Stopcock not fully closed, causing continuous leakage of titrant
- **锥形瓶摇动不充分**：局部过度滴定，导致终点提前判断
- **Insufficient swirling**: Local overtitration, leading to premature end-point determination
- **滴定速度过快**：来不及充分混合和反应，导致终点"漂移"
- **Excessive titration speed**: Insufficient mixing and reaction time, causing end-point "drift"

**系统误差**：
**Systematic Errors**:
- **指示剂选择不当**：指示剂变色范围与滴定突跃范围不匹配
- **Inappropriate indicator selection**: Indicator colour change interval does not match the titration jump range
- **滴定剂浓度标定不准**：基准物质纯度不够或干燥不充分
- **Inaccurate titrant concentration calibration**: Insufficient purity or drying of the primary standard substance
- **温度效应**：温度变化影响溶液体积（热胀冷缩）和反应平衡
- **Temperature effects**: Temperature changes affect solution volume (thermal expansion/contraction) and reaction equilibrium
- **$\text{CO}_2$ 干扰**：空气中的 $\text{CO}_2$ 溶于水形成碳酸，消耗滴定剂
- **$\text{CO}_2$ interference**: Carbon dioxide from the air dissolves in water to form carbonic acid, consuming titrant

**终点判断误差**：
**End-Point Judgement Errors**:
- 不同操作者对颜色的感知存在差异
- Different operators perceive colours differently
- 指示剂本身也是一种弱酸碱，会消耗极少量滴定剂（称为**指示剂空白**）
- The indicator itself is a weak acid or base and consumes a very small amount of titrant (called the **indicator blank**)


### 12.2.6 滴定分析中隐含的核心定量关系 (Core Quantitative Relationships in Titration Analysis)

滴定分析的定量基础是**化学计量关系**。对于反应：
The quantitative basis of titration analysis is **stoichiometric relationships**. For the reaction:

$$a\text{A} + b\text{B} \rightarrow \text{products}$$

在计量点时：
At the equivalence point:

$$n_A : n_B = a : b$$

$$\frac{c_A V_A}{a} = \frac{c_B V_B}{b}$$

其中 $c$ 为浓度（mol/dm³），$V$ 为体积（dm³）。这个关系式是整个容量分析的数学灵魂，它将可测量的物理量（体积）与不可直接测量的量（浓度）联系了起来。
Where $c$ is concentration (mol/dm³) and $V$ is volume (dm³). This relationship is the mathematical heart of all volumetric analysis, linking a measurable physical quantity (volume) to a quantity that cannot be directly measured (concentration).


### 12.2.7 滴定曲线（Titration / pH Curves） (Titration (pH) Curves)

滴定曲线是**以加入滴定剂的体积为横轴、溶液 pH 为纵轴**绘制的曲线——它是滴定分析中最重要的图形工具，也是 P3/P4 常考图表题。
A titration curve is a graph of **solution pH against the volume of titrant added** — the most important graphical tool in titration analysis. It converts the "acid-base neutralisation" process into a readable curve that directly determines **indicator selection**.

**曲线基本形状**：
**Basic shape of the curve**:
- **横轴**：加入的滴定剂体积（cm³）
- **Horizontal axis**: volume of titrant added (cm³)
- **纵轴**：溶液 pH
- **Vertical axis**: pH of the solution
- 在**等当点附近**，pH 发生**急剧变化**（陡峭的"突跃"段）。突跃越陡越宽，指示剂选择越容易。
Near the equivalence point, the pH undergoes a **sharp change** (the **sharp jump / break**). The steeper and wider the vertical portion of the jump, the easier the indicator selection becomes.

**三种典型滴定曲线**（Extended 重点）：
**Three typical titration curves** (Extended focus):

| 滴定类型 | 等当点 pH | 突跃范围 | 适用指示剂 |
|---------|----------|---------|-----------|
| 强酸 + 强碱 | pH = 7 | 约 pH 4–10（宽） | 甲基橙或酚酞均可 |
| 强碱滴定弱酸（如 NaOH + CH₃COOH） | pH > 7（约 8–9） | 碱性区（约 pH 7–11） | 只能选酚酞（变色范围 8.2–10） |
| 强酸滴定弱碱（如 HCl + NH₃） | pH < 7（约 5–6） | 酸性区（约 pH 3–7） | 只能选甲基橙（变色范围 3.1–4.4） |

| Titration type | pH at equivalence point | Break range | Suitable indicator |
|---------|----------|---------|-----------|
| Strong acid + strong base | pH = 7 | approx. pH 4–10 (wide) | methyl orange or phenolphthalein |
| Strong base titrating weak acid (e.g. NaOH + CH₃COOH) | pH > 7 (approx. 8–9) | alkaline region (approx. pH 7–11) | only phenolphthalein (range 8.2–10.0) |
| Strong acid titrating weak base (e.g. HCl + NH₃) | pH < 7 (approx. 5–6) | acidic region (approx. pH 3–7) | only methyl orange (range 3.1–4.4) |

**指示剂选择的核心原则**：指示剂的**变色范围必须完全落在突跃范围之内**。若指示剂变色范围与突跃范围不重叠，终点颜色变化将不明显，导致读数误差。
**Core principle of indicator selection**: the indicator's **colour-change range must fall completely within the sharp break range**. If the two ranges are misaligned, the end-point colour change will be unclear or impossible to judge.

**AO2 衔接**：滴定曲线题是 P3/P4 的常客——给出一条 pH 曲线，要求你判断：滴定类型（强强 / 强弱）、等当点位置、选择合适指示剂，或画出给定类型滴定的曲线形状。
**Link to AO2**: Titration curve questions are regulars in Papers 3/4 — given a pH curve, you may be asked to: identify the titration type (from the equivalence-point pH and the starting pH), read the equivalence-point volume, and select an indicator from the break range. This belongs to category 2️⃣ ("graphs/curves") of the AO2 framework.

---


## 12.3 Chromatography — 色谱法


### 12.3.1 色谱分离的物理化学原理 (Physicochemical Principles of Chromatographic Separation)

色谱法是一类基于**组分在固定相与流动相之间分配差异**的分离技术。在 IGCSE 层面聚焦于**纸色谱 (paper chromatography)**，其核心原理涉及以下几个层面：
Chromatography is a class of separation techniques based on **differences in the distribution of components between a stationary phase and a mobile phase**. At the IGCSE level, the focus is on **paper chromatography**, whose core principles involve several layers:

**分配平衡 (Partition Equilibrium)**：
**Partition Equilibrium**:
当一种物质溶解在溶剂中，溶剂作为**流动相 (mobile phase)** 沿**固定相 (stationary phase)**（滤纸纤维中吸附的水分）移动时，溶质分子在流动相与固定相之间建立**动态分配平衡**：
When a substance dissolves in a solvent, and the solvent acts as the **mobile phase** moving along the **stationary phase** (water molecules adsorbed onto cellulose fibres of the filter paper), the solute molecules establish a **dynamic partition equilibrium** between the mobile and stationary phases:

$$\text{Solute}_{\text{(mobile phase)}} \rightleftharpoons \text{Solute}_{\text{(stationary phase)}}$$

这个平衡遵循**分配平衡 (Partition Equilibrium)** 的原理：
This equilibrium obeys the **partition law** (also known as the distribution law):

$$K = \frac{[\text{Solute}]_{\text{stationary phase}}}{[\text{Solute}]_{\text{mobile phase}}}$$

其中 $K$ 是**分配系数 (partition coefficient)**。$K$ 值越大的物质，倾向于更多地停留在固定相中，因此移动得越慢；$K$ 值越小的物质，倾向于更多地随流动相移动，因此移动得越快。
Where $K$ is the **partition coefficient**. Substances with larger $K$ values tend to remain more in the stationary phase and therefore move more slowly; substances with smaller $K$ values tend to move more with the mobile phase and therefore move more quickly.

**毛细作用 (Capillary Action)**：
**Capillary Action**:
溶剂沿滤纸向上移动的驱动力是**毛细作用**。当滤纸浸入溶剂时，溶剂分子与滤纸纤维之间的**附着力 (adhesion)** 大于溶剂分子之间的**内聚力 (cohesion)**，导致溶剂被"吸入"纤维的微小间隙中。这一过程由**杨-拉普拉斯方程 (Young-Laplace equation)** 描述：
The driving force for the upward movement of the solvent along the filter paper is **capillary action**. When the filter paper is immersed in the solvent, the **adhesive forces** between the solvent molecules and the paper fibres are greater than the **cohesive forces** between the solvent molecules themselves, causing the solvent to be "sucked" into the microscopic gaps between fibres. This process is described by the **Young-Laplace equation**:

$$\Delta P = \frac{2\gamma \cos\theta}{r}$$

其中 $\Delta P$ 为毛细管压力差，$\gamma$ 为表面张力，$\theta$ 为接触角，$r$ 为毛细管半径。滤纸的纤维间隙越小，毛细作用越强，溶剂上升越快。
Where $\Delta P$ is the capillary pressure difference, $\gamma$ is the surface tension, $\theta$ is the contact angle, and $r$ is the capillary radius. The smaller the fibre gaps in the filter paper, the stronger the capillary action, and the faster the solvent rises.


### 12.3.2 纸色谱的操作原理 (Operational Principles of Paper Chromatography)

纸色谱的操作看似简单，实则每一步都基于特定的化学原理：
While the operation of paper chromatography may appear simple, each step is based on specific chemical principles:

**点的制备 (Spotting)**：
**Spotting**:
将待测样品溶液点在距滤纸底部约 1-2 cm 处的**起始线 (baseline)** 上。之所以不能用铅笔以外的工具划线，是因为墨水中的颜料本身会被溶剂溶解并迁移，干扰色谱结果。每次点样后必须等溶剂完全挥发再重复点样，以**浓缩**样品，提高后续检测的灵敏度。
The sample solution is spotted onto a **baseline** approximately 1–2 cm from the bottom of the filter paper. The reason a pencil (not ink) must be used for marking the baseline is that ink pigments themselves would dissolve in the solvent and migrate, interfering with the chromatographic results. After each spotting, the solvent must be allowed to fully evaporate before repeating the spotting, in order to **concentrate** the sample and improve subsequent detection sensitivity.

**展开 (Development)**：
**Development**:
将滤纸放入密闭的层析缸中，使溶剂液面低于起始线。这一条件的设置极其关键——如果溶剂液面高于起始线，样品将直接溶解在溶剂槽中而非被携带沿滤纸移动，分离便失去了意义。密闭环境的目的是使缸内空气被溶剂蒸气**饱和**，防止溶剂从滤纸中过度蒸发，确保流动相持续稳定地向上移动。
The filter paper is placed in a sealed chromatography tank, with the solvent level below the baseline. This condition is extremely critical — if the solvent level is above the baseline, the sample would directly dissolve into the solvent reservoir rather than being carried along the filter paper, rendering separation meaningless. The purpose of the sealed environment is to **saturate** the air inside the tank with solvent vapour, preventing excessive evaporation of solvent from the filter paper and ensuring the mobile phase continues to move upward steadily.

**分离的本质**：
**The Essence of Separation**:
混合物中各组分沿着层析方向移动的距离不同，根本原因是各组分在固定相与流动相之间的**分配系数 $K$ 不同**。这一差异可以源于：
The fundamental reason why different components in a mixture travel different distances along the chromatography direction is that each component has a **different partition coefficient $K$** between the stationary and mobile phases. This difference can originate from:

1. **极性差异**：极性越大的物质与固定相（极性水分子）的相互作用越强，因此移动距离较短（$R_f$ 较小）
1. **Polarity differences**: The more polar a substance, the stronger its interaction with the stationary phase (polar water molecules), resulting in shorter travel distance (smaller $R_f$)
2. **分子大小**：较小的分子更容易溶解在流动相中并随其迁移
2. **Molecular size**: Smaller molecules dissolve more readily in the mobile phase and migrate with it
3. **氢键能力**：能与固定相形成氢键的基团（如 $-\text{OH}$）会减缓移动速度
3. **Hydrogen bonding ability**: Functional groups capable of hydrogen bonding with the stationary phase (e.g., $-\text{OH}$) slow down movement


### 12.3.3 $R_f$ 值的物理意义 (Physical Meaning of the $R_f$ Value)

**$R_f$ 值 (Retention Factor / Retardation Factor)** 是描述物质在特定色谱系统中迁移行为的特征常数：
The **$R_f$ value (Retention Factor / Retardation Factor)** is a characteristic constant describing the migration behaviour of a substance in a specific chromatographic system:

$$R_f = \frac{\text{distance travelled by substance}}{\text{distance travelled by solvent front}}$$

$R_f$ 值本质上反映了物质在**两种不混溶相之间分配**的比例。$R_f$ 总是介于 0 和 1 之间：
The $R_f$ value essentially reflects the **proportion of the substance partitioned between two immiscible phases**. $R_f$ always lies between 0 and 1:

- $R_f \approx 0$：物质被强烈吸附在固定相上，几乎不随流动相移动
- $R_f \approx 0$: The substance is strongly adsorbed to the stationary phase and hardly moves with the mobile phase
- $R_f \approx 1$：物质几乎完全溶解在流动相中，随溶剂前沿一起移动
- $R_f \approx 1$: The substance is almost completely dissolved in the mobile phase and moves with the solvent front
- $R_f \approx 0.5$：物质在固定相和流动相间大致均等分配
- $R_f \approx 0.5$: The substance is approximately equally distributed between the stationary and mobile phases

$R_f$ 值是**系统依赖性参数**——同一个物质在不同的溶剂体系、不同的温度、不同的滤纸类型下，$R_f$ 值都不同。因此，鉴定物质时必须使用**已知标准物质 (reference standard)** 在**完全相同条件**下进行平行实验，通过对比 $R_f$ 值来确认物质身份。
The $R_f$ value is a **system-dependent parameter** — the same substance will have different $R_f$ values under different solvent systems, temperatures, and types of filter paper. Therefore, identification of a substance requires parallel experiments using **known reference standards** under **identical conditions**, comparing $R_f$ values to confirm identity.


### 12.3.4 纯物质与混合物的色谱鉴别 (Chromatographic Identification of Pure Substances and Mixtures)

在色谱图上：
On a chromatogram:
- **纯物质**：在特定条件下只产生**一个斑点**，对应唯一的 $R_f$ 值
- **Pure substance**: Produces only **one spot** under specific conditions, corresponding to a single unique $R_f$ value
- **混合物**：产生**多个斑点**，每个斑点对应一个组分
- **Mixture**: Produces **multiple spots**, each spot corresponding to one component
- **未知物鉴定**：如果未知物与已知标准物在相同条件下具有相同的 $R_f$ 值，则可初步判断二者为同一物质
- **Unknown identification**: If an unknown substance and a known standard have the same $R_f$ value under identical conditions, they can be preliminarily identified as the same substance


### 12.3.5 无色物质的检测原理 (Principles for Detecting Colourless Substances)

当待分离物质本身为无色时，必须使用**定位剂 (locating agent)** 使斑点显现。定位剂的作用原理通常是**化学反应显色**——通过喷雾或浸渍使定位剂与物质反应生成有颜色的产物。例如，氨基酸可用茚三酮 (ninhydrin) 喷雾后加热显色，其原理是茚三酮与氨基酸中的氨基反应生成紫色化合物。定位剂的另一个关键特性是**非选择性**——它应当能与同系列中所有成员反应，而不是只与个别物质反应。
When the substance to be separated is itself colourless, a **locating agent** must be used to make the spots visible. The principle of a locating agent is typically based on **chemical reaction colour development** — by spraying or dipping, the locating agent reacts with the substance to produce a coloured compound. For example, amino acids can be detected by spraying with ninhydrin and heating; the principle is that ninhydrin reacts with the amino group ($-\text{NH}_2$) of the amino acid to produce a purple compound. Another key characteristic of locating agents is **non-selectivity** — they should react with all members of the same series, not just with individual substances.


### 12.3.6 色谱法的更广泛原理 (Broader Principles of Chromatography)

纸色谱只是色谱法的一个入门形式。更广义的色谱原理可以推广到：
Paper chromatography is merely an introductory form of chromatography. The broader principles can be extended to:

**吸附色谱 (Adsorption Chromatography)**：利用固体吸附剂（如硅胶、氧化铝）对物质的不同吸附能力进行分离。吸附过程本质上是一个**表面相互作用**——吸附剂表面的活性位点与溶质分子之间的极性相互作用。这个过程的吸附等温线可以用**Langmuir 吸附模型**或**Freundlich 吸附模型**来描述。
**Adsorption Chromatography**: Separates substances based on their differential adsorption capacity onto a solid adsorbent (such as silica gel or alumina). The adsorption process is essentially a **surface interaction** — polar interactions between active sites on the adsorbent surface and the solute molecules. The adsorption isotherm can be described by the **Langmuir adsorption model** or the **Freundlich adsorption model**.

**柱色谱 (Column Chromatography)**：将吸附剂装入玻璃柱中，从顶端加入样品和洗脱剂。不同组分因吸附能力不同而依次从柱底流出，形成**洗脱曲线 (elution curve / chromatogram)**。每得到一个纯组分的过程称为一个**馏分 (fraction)** 的收集。
**Column Chromatography**: The adsorbent is packed into a glass column, and the sample and eluent (mobile phase) are added from the top. Different components elute from the bottom of the column sequentially based on their adsorption strengths, forming an **elution curve (chromatogram)**. Each pure component collected is called a **fraction**.

**薄层色谱 (Thin Layer Chromatography, TLC)**：将吸附剂涂布在玻璃或铝板上代替滤纸，具有分离速度快、分辨率高、显色方便的优点，且 $R_f$ 值定义与纸色谱一致。
**Thin Layer Chromatography (TLC)** : The adsorbent is coated onto a glass or aluminium plate instead of filter paper. It offers advantages of faster separation, higher resolution, and easier visualisation, with the $R_f$ value defined identically to paper chromatography.

---


## 12.4 Separation and Purification — 分离与纯化


### 12.4.1 分离方法的物理化学基础 (Physicochemical Basis of Separation Methods)

混合物分离的终极目标是将目标组分从其他物质中**纯化**出来。所有分离方法的本质都是利用混合物中各组分**物理性质**的差异，通过施加某种驱动力来实现空间上的分离。这些物理性质包括：**溶解度**、**沸点**、**粒径**、**密度**、**极性**、**挥发性**、**磁性** 和 **带电性** 等。
The ultimate goal of separating a mixture is to **purify** the target component from other substances. The essence of all separation methods is to exploit **differences in physical properties** among the components of a mixture by applying some driving force to achieve spatial separation. These physical properties include: **solubility**, **boiling point**, **particle size**, **density**, **polarity**, **volatility**, **magnetism**, and **electrical charge**, among others.

**磁力分离（Magnetic Separation）**：利用组分的**磁性差异**进行分离的方法。铁、镍、钴（及其合金）具有铁磁性，能被磁铁吸引，而其他常见物质（沙、盐、塑料）不能。典型应用：分离铁屑与沙的混合物（如 AO2 框架第 1️⃣6️⃣ 类的"沙 + 盐 + 铁屑"综合题）——先用**磁铁**吸出铁屑（物理分离），再用水溶解盐并**过滤**（沙为残留物），最后**蒸发结晶**回收盐。注意：磁力分离是**物理方法**，不改变物质化学性质；若题目要求"确认某物质是铁"，还需进一步用化学检验（如与稀酸反应产生氢气）。
**Magnetic Separation**: a method that exploits **differences in magnetism** between components. Iron, nickel, and cobalt (and their alloys) are ferromagnetic and are attracted by a magnet, whereas other common substances (sand, salt, plastic) are not. Typical application: separating iron filings from sand (e.g. the "sand + salt + iron filings" question in AO2 category 1️⃣6️⃣) — first use a **magnet** to remove the iron filings (physical separation), then dissolve the salt in water and **filter** (sand remains as the residue), and finally recover the salt by **evaporation/crystallisation**. Note that magnetic separation is a **physical method** — it does not change chemical properties; if the question asks you to "confirm a substance is iron", you must additionally use a chemical test (e.g. reaction with dilute acid producing hydrogen).


### 12.4.2 溶解与萃取 (Dissolution / Extraction) (Dissolution and Extraction)

**用合适溶剂溶解 (Using a suitable solvent)**：
**Using a suitable solvent**:
这是最基本、最常用的分离手段。其原理基于 **"相似相溶"** 法则——极性溶质溶于极性溶剂，非极性溶质溶于非极性溶剂。在混合物中，如果只有一种组分能溶于特定溶剂，则可通过选择性溶解将其从混合物中萃取出来。
This is the most fundamental and commonly used separation method. Its principle is based on the **"like dissolves like"** rule — polar solutes dissolve in polar solvents, and non-polar solutes dissolve in non-polar solvents. In a mixture, if only one component is soluble in a particular solvent, it can be selectively extracted from the mixture.


### 12.4.3 过滤 (Filtration)

过滤是利用**粒径差异**进行固液分离的技术。其核心原理基于**多孔介质的筛分效应**——滤纸（或滤膜）上分布着大量微米级的孔道，液体（及其中溶解的溶质）可以自由通过，而固体颗粒因尺寸大于孔道直径而被截留。
Filtration is a technique for solid-liquid separation based on **differences in particle size**. Its core principle relies on the **sieving effect of a porous medium** — filter paper (or filter membrane) contains numerous micron-sized pores through which liquid (and solutes dissolved within it) can pass freely, while solid particles are retained because their size exceeds the pore diameter.

**重力过滤 (Gravity Filtration)**：
**Gravity Filtration**:
利用液体自身的重力使其通过滤纸。折叠滤纸时形成**圆锥形**，增大过滤面积并保持一致的三层厚度结构防止破裂。过滤时，玻璃棒用于引导液体流向滤纸中心，防止液体飞溅；滤液应沿着烧杯内壁流下，以防止飞溅。滤纸的液面应**低于**滤纸边缘约 0.5 cm，否则固体颗粒可能因毛细作用爬过滤纸边缘（称为"芯吸效应"）。
The liquid passes through the filter paper under the influence of gravity alone. The filter paper is folded into a **cone** to increase the filtration area and maintain a consistent three-layer thickness to prevent tearing. During filtration, a glass rod is used to guide the liquid toward the centre of the filter paper, preventing splashing; the filtrate should flow along the inner wall of the container to prevent splashing. The liquid level in the filter paper should be **below** the paper's edge by approximately 0.5 cm; otherwise, solid particles may creep over the edge of the filter paper due to capillary action (the "wicking effect").

**减压过滤 (Vacuum Filtration / Suction Filtration)**：
**Vacuum Filtration (Suction Filtration)** :
在滤瓶上连接抽气泵降低滤瓶内压强，利用大气压强制液体通过滤纸。根据：
A vacuum pump connected to the filter flask reduces the pressure inside the flask, using atmospheric pressure to force the liquid through the filter paper. According to:

$$\Delta P = P_{\text{atm}} - P_{\text{vacuum}}$$

压强差越大，过滤速率越快。减压过滤适用于需要快速分离或在过滤过程中需要干燥固体颗粒的场景。但需要注意：对于颗粒极细的沉淀，过大的压差可能使颗粒堵塞滤纸孔道，反而降低过滤效率。
The greater the pressure difference, the faster the filtration rate. Vacuum filtration is suitable when rapid separation is required or when the solid needs to be dried during the filtration process. However, caution is needed: for very fine precipitates, excessive pressure difference may cause particles to block the pores of the filter paper, actually reducing filtration efficiency.


### 12.4.4 结晶 (Crystallisation)

结晶是利用**溶解度差异**从溶液中纯化固体物质的方法。其核心原理是：不同物质在同一溶剂中的溶解度随温度变化的程度不同。
Crystallisation is a method for purifying solid substances from solution based on **differences in solubility**. Its core principle is that different substances exhibit different degrees of change in solubility with temperature in the same solvent.

**结晶的驱动力——过饱和度 (Supersaturation)**：
**The Driving Force for Crystallisation — Supersaturation**:
结晶必须在**过饱和溶液**中才能发生。当溶液被冷却或溶剂被蒸发时，溶液达到过饱和状态，溶质开始有序排列形成晶核。
Crystallisation can only occur from a **supersaturated solution**. Supersaturation is a **metastable state** — the concentration of solute exceeds the equilibrium solubility at that temperature, but crystals have not yet spontaneously precipitated. As the solution is cooled or the solvent is evaporated, the driving force for the system to transition from the metastable state to thermodynamic equilibrium increases, eventually reaching a critical point where crystal nuclei begin to form.

**晶核形成与晶体生长**：
**Nucleation**:
结晶的第一步是形成**晶核 (nucleus)**——溶质分子在溶液中有序排列形成极小的晶体。一旦晶核形成，溶质分子继续在晶核表面排列，晶体逐渐增大。晶体生长的速率受两个因素控制：
The first step of crystallisation is the formation of a **nucleus** — solute molecules randomly collide and aggregate in solution to form extremely small ordered assemblies. Nucleation must overcome an **energy barrier**, because the newly formed solid-liquid interface requires additional surface energy. The magnitude of this energy barrier is described by the **Gibbs-Thomson relation**:
1. **质量传递 (mass transport)**：溶质从体相溶液到晶体表面的扩散速率
Where $\gamma$ is the interfacial tension, $V_m$ is the molar volume, and $S$ is the supersaturation ratio. The greater the supersaturation, the lower the energy barrier, and the faster the nucleation rate.
2. **表面集成 (surface integration)**：溶质分子在晶体表面找到恰当位置并嵌入晶格的速率
**Crystal Growth**:

缓慢冷却可以获得大而纯的晶体，因为溶质分子有足够时间按热力学最稳定方式排列；快速冷却则导致细小晶体形成，甚至可能包裹杂质。
Once nuclei are formed, solute molecules diffuse from the solution to the crystal surface and embed themselves into the crystal lattice, gradually enlarging the crystal. The rate of crystal growth is controlled by two factors:

1. **Mass transport**: The rate of diffusion of solute from the bulk solution to the crystal surface
2. **Surface integration**: The rate at which solute molecules find appropriate positions on the crystal surface and embed into the lattice
Slow cooling yields large, pure crystals because solute molecules have sufficient time to arrange themselves in the most thermodynamically stable manner; rapid cooling results in small crystals, which may even trap impurities.

### 12.4.5 简单蒸馏 (Simple Distillation)

简单蒸馏是利用**沸点差异**分离**液体与不挥发性固体**或**沸点相差很大（$\geq 40^\circ\text{C}$）的两种液体**的技术。其物理原理如下：
Simple distillation is a technique for separating **liquids from non-volatile solids** or **two liquids with very different boiling points** ($\geq 40^\circ\text{C}$ difference) based on **boiling point differences**. Its physical principles are as follows:

- **加热阶段**：液体吸收热能，分子动能增加，当蒸气压达到外界大气压时，液体沸腾
- **Heating phase**: The liquid absorbs thermal energy, molecular kinetic energy increases, and when the vapour pressure reaches the external atmospheric pressure, the liquid boils
- **蒸发阶段**：液体分子获得足够动能突破分子间吸引力，逸出液面进入气相
- **Evaporation phase**: Liquid molecules gain sufficient kinetic energy to overcome intermolecular attractive forces, escaping from the liquid surface into the vapour phase
- **冷凝阶段**：蒸气分子遇到冷的冷凝管内壁，失去动能，分子间作用力将其拉回液态
- **Condensation phase**: The vapour molecules encounter the cold inner wall of the condenser, lose kinetic energy, and intermolecular forces pull them back into the liquid state
- **收集阶段**：纯净的冷凝液（馏分）流入接收器
- **Collection phase**: The pure condensate (distillate) flows into the receiver

**蒸馏装置的关键部件原理**：
**Principles of Key Distillation Apparatus Components**:

- **蒸馏烧瓶**：装入不超过容量 2/3 的液体，加入**沸石 (boiling chips)**。沸石的多孔结构提供了**气化核**，使气泡均匀生成，防止**暴沸 (bumping)** 现象——即局部过热导致液体突然剧烈喷溅
- **Distillation flask**: Filled to no more than 2/3 of its capacity, with **boiling chips** added. The porous structure of boiling chips provides **nucleation sites for vaporisation**, enabling uniform bubble formation and preventing **bumping** — a phenomenon where local superheating causes sudden, violent liquid ejection
- **温度计**：水银球应位于蒸馏烧瓶支管的**略下方**，这样测量的是**蒸气的温度**，而非液体的温度。在蒸馏过程中，温度计读数为馏出液的沸点
- **Thermometer**: The bulb should be positioned **slightly below** the sidearm of the distillation flask, so that it measures the **temperature of the vapour** rather than the temperature of the liquid. During distillation, the thermometer reading indicates the boiling point of the distillate
- **冷凝管 (Liebig Condenser)**：冷水的**下进上出**设计使冷凝管夹套内始终充满冷水，逆流换热效率最高。冷却水从下端进入，从上端流出，形成与蒸气流动方向相反的逆向流动，最大化热交换效率
- **Liebig Condenser**: The **bottom-in, top-out** design of the cooling water ensures the condenser jacket is always filled with cold water, maximising heat exchange efficiency. The cooling water enters from the lower end and exits from the upper end, creating a **counter-current flow** opposite to the direction of vapour flow, maximising heat transfer efficiency


### 12.4.6 分馏 (Fractional Distillation)

分馏是分离**沸点相近的两种或多种液体混合物**的技术。其超越简单蒸馏的关键在于一个**分馏柱 (fractionating column)**。
Fractional distillation is a technique for separating **mixtures of two or more liquids with similar boiling points**. The key component that elevates it above simple distillation is the **fractionating column**.

**分馏柱的物理原理——理论塔板 (Theoretical Plates)**：
**Physical Principle of the Fractionating Column — Theoretical Plates**:
分馏柱内部充满玻璃珠、玻璃环或不锈钢填料，提供了巨大的表面积。当混合蒸气上升时，遇到较冷的填料表面发生**部分冷凝**——高沸点组分优先冷凝成液体；冷凝液沿填料下流时，又被上升的热蒸气再次**部分蒸发**——低沸点组分优先蒸发。这一**冷凝-蒸发循环**在每一层填料上反复发生，相当于多次重复简单蒸馏。
The fractionating column is packed with glass beads, glass rings, or stainless steel packing, providing a large surface area. As the mixed vapour rises, it encounters the cooler packing surface and undergoes **partial condensation** — the higher-boiling component condenses preferentially into liquid; as the condensate flows downward along the packing, it is **partially re-vaporised** by the rising hot vapour — the lower-boiling component vaporises preferentially. This **condensation-vaporisation cycle** repeats at each layer of packing, effectively performing multiple simple distillations in succession.

每一次冷凝-蒸发循环称为一个**理论塔板 (theoretical plate)**。分馏柱的分馏效率用**理论塔板数 (number of theoretical plates, $N$)** 表示：
Each condensation-vaporisation cycle is called a **theoretical plate**. The efficiency of a fractionating column is expressed by the **number of theoretical plates ($N$)** :

$$N = \frac{L}{HETP}$$

其中 $L$ 为柱长，$HETP$ 为**等板高度 (Height Equivalent to a Theoretical Plate)**。理论塔板数越多，分离效率越高。
Where $L$ is the column length and $\text{HETP}$ is the **Height Equivalent to a Theoretical Plate**. The greater the number of theoretical plates, the higher the separation efficiency.

**温度梯度**：
**Temperature Gradient**:
分馏柱从底部到顶部存在一个**温度梯度**——底部温度最高（接近蒸馏烧瓶内液体的沸点），顶部温度最低（接近馏出液冷凝时的温度）。当混合物中各组分沸点差异较小时，这个过程尤为关键。在分馏过程中，随低沸点组分逐渐被蒸出，温度计读数会逐步升高。
A **temperature gradient** exists from bottom to top of the fractionating column — the bottom is hottest (close to the boiling point of the liquid in the distillation flask), and the top is coolest (close to the condensation temperature of the distillate). This gradient is particularly crucial when the boiling points of the components in the mixture are close together. During fractional distillation, the thermometer reading gradually rises as the lower-boiling component is progressively distilled off.


### 12.4.7 纯度的判定 (Determination of Purity)

**熔点 (Melting Point)** 和 **沸点 (Boiling Point)** 是物质最基本的物理常数，也是判断纯度的核心指标。
**Melting Point** and **Boiling Point** are the most fundamental physical constants of a substance and are core indicators for judging purity.

**熔点测定原理**：
**Principle of Melting Point Determination**:
纯物质的熔点范围非常窄（通常 $\leq 1^\circ\text{C}$），即从开始熔化到完全熔化之间的温差极小。如果含有杂质，熔点会**降低**（熔点下降现象，**Freezing Point Depression**），且**熔程变宽**（开始熔化和完全熔化之间存在较大温差）。
Pure substances have a very narrow melting range (typically $\leq 1^\circ\text{C}$), meaning the temperature difference between the onset and completion of melting is extremely small. If impurities are present, the melting point **decreases** (Freezing Point Depression), and the **melting range broadens** (a larger temperature difference between the start and end of melting).

这个现象的热力学解释是：杂质破坏了纯物质晶体结构的规则性，使得晶体中分子的**逃逸能垒降低**，因此只需更少的热能就能破坏晶格。
The thermodynamic explanation for this phenomenon is: impurities disrupt the regularity of the pure substance's crystal lattice, lowering the **escape energy barrier** for molecules within the crystal, so less thermal energy is required to break down the crystal lattice.

**沸点测定原理**：
**Principle of Boiling Point Determination**:
纯物质在恒定压力下具有固定的沸点。含有杂质时，沸点通常会**升高**（沸点升高现象，**Boiling Point Elevation**），因为杂质的存在降低了溶剂的蒸气压。
A pure substance has a fixed boiling point at constant pressure. When impurities are present, the boiling point typically **increases** (Boiling Point Elevation), because the presence of impurities lowers the vapour pressure of the solvent.

根据**拉乌尔定律 (Raoult's Law)**：
According to **Raoult's Law**:

$$P_{\text{solution}} = \chi_{\text{solvent}} \cdot P_{\text{pure solvent}}$$

其中 $\chi_{\text{solvent}}$ 为溶剂的摩尔分数，$P_{\text{pure solvent}}$ 为纯溶剂的蒸气压。当溶质存在时，$\chi_{\text{solvent}} < 1$，因此 $P_{\text{solution}} < P_{\text{pure solvent}}$，溶液需要更高的温度才能使蒸气压达到外界大气压从而沸腾。
Where $\chi_{\text{solvent}}$ is the mole fraction of the solvent, and $P_{\text{pure solvent}}$ is the vapour pressure of the pure solvent. When a solute is present, $\chi_{\text{solvent}} < 1$, so $P_{\text{solution}} < P_{\text{pure solvent}}$. The solution requires a higher temperature for its vapour pressure to reach the external atmospheric pressure and thus boil.

在常压下，水的沸点为 $100^\circ\text{C}$，如果测定值偏离此值，说明水中含有杂质。值得注意的是，杂质如果挥发性高，则可能使混合物沸点低于纯物质；如果杂质不挥发，则使沸点高于纯物质。
At standard atmospheric pressure, pure water boils at $100^\circ\text{C}$. If the measured value deviates from this, it indicates the presence of impurities. Notably, if the impurity is volatile, the boiling point of the mixture may be lower than that of the pure substance; if the impurity is non-volatile, the boiling point will be higher.

---


## 12.5 Identification of Ions and Gases — 离子与气体的鉴定


### 12.5.1 定性分析的化学逻辑 (The Chemical Logic of Qualitative Analysis)

定性分析的目的是确定样品中**存在哪些**离子或分子，而非它们的含量。其方法学基础是**特征化学反应**——每种离子（或气体）与特定试剂反应时会生成具有**唯一可观测特征**的产物。这些特征可以是：**沉淀的颜色**、**气体的释放**、**颜色的变化**或**火焰的颜色**。
The purpose of qualitative analysis is to determine **which** ions or molecules are present in a sample, not their quantities. Its methodological foundation is **characteristic chemical reactions** — each ion (or gas), when reacted with a specific reagent, produces a product with **unique observable features**. These features can be: **the colour of a precipitate**, **the release of a gas**, **a colour change**, or **a flame colour**.

一个精密的定性分析方案通常采用**排除法逻辑**——先用分组试剂将离子分成几个大类，再在每一类中用特异性试剂逐一确认。这种系统分析策略源于 Fresenius 创立的经典定性分析方案。
A well-designed qualitative analysis scheme typically employs **logical elimination** — first using group reagents to classify ions into broad categories, then within each category using specific reagents to confirm each ion individually. This systematic analytical strategy originates from the classical qualitative analysis scheme developed by Fresenius.

**考试实战：定性分析表（Notes for use in qualitative analysis）**：
**Exam technique: the qualitative analysis notes table**:
Paper 6（Alternative to Practical）**随卷提供**一张完整的定性分析表，列出所有阳离子、阴离子和气体的检验方法、试剂与预期现象。这意味着：
Paper 6 (Alternative to Practical) **provides a complete qualitative analysis notes table** with the paper, listing the tests, reagents, and expected observations for all cations, anions, and gases. This means:
- 离子/气体检验的**操作步骤无需死记**——考试时可以查表
- The **procedures for ion/gas tests do not need to be memorised** — you can consult the table during the exam
- 但你必须**会读表、会套用**：题目会给出"试剂 + 现象"反推离子，或给出"未知物 + 现象"要求设计下一步检验
- But you must be able to **read and apply the table**: questions give "reagent + observation" and ask you to deduce the ion, or give "unknown + observation" and ask you to design the next test
- 作答格式固定为三步：**加试剂（add reagent）→ 观察现象（observation）→ 下结论（conclusion）**，现象必须写具体（颜色、气体、沉淀的溶解性），不可只写"有反应"
- The answer format is a fixed three-step structure: **add reagent → observation → conclusion**. Observations must be specific (colour, gas evolved, solubility of precipitate) — never write just "a reaction occurred"


### 12.5.2 阴离子鉴定的化学原理 (Chemical Principles of Anion Identification)

#### 碳酸根 ($\text{CO}_3^{2-}$) 的鉴定
#### Carbonate ($\text{CO}_3^{2-}$)

**原理**：碳酸盐与强酸（如 $\text{HCl}$）反应生成二氧化碳气体。这个反应的实质是**质子化**——酸中的 $\text{H}^+$ 与碳酸根中的氧原子结合，破坏了 $\text{CO}_3^{2-}$ 的稳定结构：
**Principle**: Carbonates react with strong acids (such as $\text{HCl}$) to produce carbon dioxide gas. The essence of this reaction is **protonation** — $\text{H}^+$ from the acid combines with oxygen atoms in the carbonate ion, disrupting the stable structure of $\text{CO}_3^{2-}$:

$$\text{CO}_3^{2-}(aq) + 2\text{H}^+(aq) \rightarrow \text{H}_2\text{CO}_3(aq) \rightarrow \text{H}_2\text{O}(l) + \text{CO}_2(g)$$

碳酸 ($\text{H}_2\text{CO}_3$) 极不稳定，在室温下迅速分解为水和二氧化碳。生成的 $\text{CO}_2$ 气体通过导管通入**石灰水 (limewater, $\text{Ca(OH)}_2$ 饱和水溶液)** 中：
Carbonic acid ($\text{H}_2\text{CO}_3$) is extremely unstable and rapidly decomposes into water and carbon dioxide at room temperature. The $\text{CO}_2$ gas produced is passed through **limewater** (a saturated aqueous solution of $\text{Ca(OH)}_2$) :

$$\text{CO}_2(g) + \text{Ca(OH)}_2(aq) \rightarrow \text{CaCO}_3(s) + \text{H}_2\text{O}(l)$$

生成的 $\text{CaCO}_3$ 是白色不溶性沉淀，导致石灰水**变浑浊**。如果继续通入过量的 $\text{CO}_2$，浑浊会再次变澄清：
The $\text{CaCO}_3$ formed is a white insoluble precipitate, causing the limewater to **turn cloudy**. If excess $\text{CO}_2$ is passed through, the cloudiness clears again:

$$\text{CaCO}_3(s) + \text{H}_2\text{O}(l) + \text{CO}_2(g) \rightarrow \text{Ca}^{2+}(aq) + 2\text{HCO}_3^-(aq)$$

这是因为碳酸钙转化为可溶性**碳酸氢钙**。这一可逆过程体现了 **"酸式盐一般比正盐溶解度大"** 的化学原理。
This is because calcium carbonate is converted into soluble **calcium hydrogencarbonate**. This reversible process demonstrates the principle that **"acid salts are generally more soluble than normal salts"** .

#### 卤素离子 ($\text{Cl}^-$、$\text{Br}^-$、$\text{I}^-$) 的鉴定
#### Halide Ions ($\text{Cl}^-$, $\text{Br}^-$, $\text{I}^-$)

**原理**：银离子 ($\text{Ag}^+$) 与卤素离子结合生成**不溶性卤化银沉淀**：
**Principle**: Silver ions ($\text{Ag}^+$) combine with halide ions to form **insoluble silver halide precipitates**:

$$\text{Ag}^+(aq) + \text{X}^-(aq) \rightarrow \text{AgX}(s)$$

其中 $\text{X} = \text{Cl}, \text{Br}, \text{I}$。
Where $\text{X} = \text{Cl}, \text{Br}, \text{I}$.

三种卤化银的**颜色和溶解度**存在差异，以此区分：
The three silver halides differ in **colour and solubility**, enabling differentiation:

- $\text{AgCl}$：**白色**沉淀，可溶于稀氨水（形成 $[\text{Ag(NH}_3)_2]^+$ 配合离子）
- $\text{AgCl}$: **White** precipitate, soluble in dilute ammonia (forming $[\text{Ag(NH}_3)_2]^+$ complex ions)
- $\text{AgBr}$：**淡黄色 (cream)** 沉淀，部分溶于浓氨水
- $\text{AgBr}$: **Cream** precipitate, partially soluble in concentrated ammonia
- $\text{AgI}$：**黄色**沉淀，不溶于氨水
- $\text{AgI}$: **Yellow** precipitate, insoluble in ammonia

**为什么使用稀 $\text{HNO}_3$ 酸化？**
**Why acidify with dilute $\text{HNO}_3$?**
加入稀硝酸的目的是**排除干扰离子**。许多非卤素阴离子（如 $\text{CO}_3^{2-}$、$\text{SO}_3^{2-}$、$\text{PO}_4^{3-}$）也能与 $\text{Ag}^+$ 反应生成沉淀（如 $\text{Ag}_2\text{CO}_3$ 为白色沉淀），但这些沉淀在酸性条件下会分解（$\text{Ag}_2\text{CO}_3 + 2\text{H}^+ \rightarrow 2\text{Ag}^+ + \text{H}_2\text{O} + \text{CO}_2$），从而被消除干扰。$\text{AgCl}$、$\text{AgBr}$ 和 $\text{AgI}$ 则不溶于稀硝酸。
The purpose of adding dilute nitric acid is to **eliminate interfering ions**. Many non-halide anions (such as $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$) also react with $\text{Ag}^+$ to form precipitates (e.g., $\text{Ag}_2\text{CO}_3$ is a white precipitate), but these precipitates decompose under acidic conditions ($\text{Ag}_2\text{CO}_3 + 2\text{H}^+ \rightarrow 2\text{Ag}^+ + \text{H}_2\text{O} + \text{CO}_2$), thereby eliminating interference. $\text{AgCl}$, $\text{AgBr}$, and $\text{AgI}$ do not dissolve in dilute nitric acid.

#### 硝酸根 ($\text{NO}_3^-$) 的鉴定
#### Nitrate ($\text{NO}_3^-$)

**原理**：硝酸根在强碱性条件下被活泼金属（铝）**还原**为氨气：
**Principle**: In strongly alkaline conditions, nitrate is **reduced** to ammonia gas by an active metal (aluminium):

$$\text{3NO}_3^-(aq) + 8\text{Al}(s) + 5\text{OH}^-(aq) + 2\text{H}_2\text{O}(l) \rightarrow 3\text{NH}_3(g) + 8\text{AlO}_2^-(aq)$$

这个反应利用了铝的**强还原性**——铝在碱性溶液中溶解生成 $[\text{Al(OH)}_4]^-$，同时释放出电子，这些电子将 $\text{NO}_3^-$ 中的 $\text{N(V)}$ 还原为 $\text{N(-III)}$（即 $\text{NH}_3$）。生成的氨气用湿润红色石蕊试纸检验，试纸变蓝（碱性）。
This reaction utilises the **strong reducing power of aluminium** — aluminium dissolves in alkaline solution to form $[\text{Al(OH)}_4]^-$, simultaneously releasing electrons. These electrons reduce $\text{N(V)}$ in $\text{NO}_3^-$ to $\text{N(-III)}$ (i.e., $\text{NH}_3$). The ammonia gas produced is tested with damp red litmus paper, which turns blue (alkaline).

#### 硫酸根 ($\text{SO}_4^{2-}$) 的鉴定
#### Sulfate ($\text{SO}_4^{2-}$)

**原理**：钡离子 ($\text{Ba}^{2+}$) 与硫酸根结合生成**不溶性硫酸钡沉淀**：
**Principle**: Barium ions ($\text{Ba}^{2+}$) combine with sulfate ions to form an **insoluble barium sulfate precipitate**:

$$\text{Ba}^{2+}(aq) + \text{SO}_4^{2-}(aq) \rightarrow \text{BaSO}_4(s)$$

$\text{BaSO}_4$ 是一种极其不溶的白色沉淀（$K_{sp} = 1.1 \times 10^{-10}$），即使在酸性条件下也完全不溶解。这一点是它与 $\text{BaCO}_3$ 或 $\text{BaSO}_3$ 的关键区别——后两者虽然也是白色沉淀，但会溶于稀硝酸。
$\text{BaSO}_4$ is an extremely insoluble white precipitate ($K_{sp} = 1.1 \times 10^{-10}$), completely insoluble even under acidic conditions. This is its key difference from $\text{BaCO}_3$ or $\text{BaSO}_3$ — while the latter two are also white precipitates, they dissolve in dilute nitric acid.

加入稀 $\text{HNO}_3$ 酸化的两个目的：
The two purposes of acidifying with dilute $\text{HNO}_3$:
1. 排除 $\text{CO}_3^{2-}$、$\text{SO}_3^{2-}$、$\text{PO}_4^{3-}$ 等离子的干扰（这些阴离子与 $\text{Ba}^{2+}$ 生成的沉淀可溶于酸）
1. To eliminate interference from $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$ and other ions (their precipitates with $\text{Ba}^{2+}$ are acid-soluble)
2. 提供酸性环境防止 $\text{BaCO}_3$ 沉淀的生成
2. To provide an acidic environment that prevents the formation of $\text{BaCO}_3$ precipitate

#### 亚硫酸根 ($\text{SO}_3^{2-}$) 的鉴定
#### Sulfite ($\text{SO}_3^{2-}$)

**原理**：亚硫酸根具有**还原性**，能将高锰酸根 ($\text{MnO}_4^-$) 还原为 $\text{Mn}^{2+}$：
**Principle**: Sulfite ions have **reducing properties** and can reduce manganate(VII) ions ($\text{MnO}_4^-$) to $\text{Mn}^{2+}$:

$$\text{5SO}_3^{2-}(aq) + 2\text{MnO}_4^-(aq) + 6\text{H}^+(aq) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 3\text{H}_2\text{O}(l)$$

$\text{MnO}_4^-$ 呈深紫色，$\text{Mn}^{2+}$ 几乎无色，因此反应现象为**紫色高锰酸钾溶液褪色**。这一反应的本质是 **$\text{S(IV)}$ 被氧化为 $\text{S(VI)}$**，同时 **$\text{Mn(VII)}$ 被还原为 $\text{Mn(II)}$**，是一个典型的**氧化还原反应**。
$\text{MnO}_4^-$ is deep purple in colour, while $\text{Mn}^{2+}$ is nearly colourless. Therefore, the observed phenomenon is **purple potassium manganate(VII) solution turning colourless**. The essence of this reaction is that **$\text{S(IV)}$ is oxidised to $\text{S(VI)}$** while **$\text{Mn(VII)}$ is reduced to $\text{Mn(II)}$** — a classic **redox reaction**.


### 12.5.3 阳离子鉴定的化学原理 (Chemical Principles of Cation Identification)

#### 氢氧化钠与氨水沉淀法
#### Sodium Hydroxide and Ammonia Precipitation Methods

使用 $\text{NaOH}$ 或 $\text{NH}_3$ 溶液鉴定阳离子的核心原理是：多数过渡金属阳离子和某些主族阳离子与 $\text{OH}^-$ 反应生成**不溶性氢氧化物沉淀**，这些沉淀具有**特征颜色**。部分两性氢氧化物在过量 $\text{OH}^-$ 中可重新溶解。
The core principle of using $\text{NaOH}$ or $\text{NH}_3$ solutions to identify cations is: most transition metal cations and certain main group cations react with $\text{OH}^-$ to form **insoluble hydroxide precipitates**, which have **characteristic colours**. Some amphoteric hydroxides can re-dissolve in excess $\text{OH}^-$.

**各阳离子的特征反应原理**：
**Characteristic Reactions of Each Cation**:

**$\text{Al}^{3+}$（铝离子）**：
**$\text{Al}^{3+}$ (Aluminium ions)** :
与少量 $\text{NaOH}$ 反应生成**白色凝胶状** $\text{Al(OH)}_3$ 沉淀：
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
**$\text{NH}_4^+$ (Ammonium ions)** :
与 $\text{OH}^-$ 反应释放氨气：
Reacts with $\text{OH}^-$ to release ammonia gas:

$$\text{NH}_4^+(aq) + \text{OH}^-(aq) \rightarrow \text{NH}_3(g) + \text{H}_2\text{O}(l)$$

这是**弱碱被强碱置换**的反应。氨气具有特征性刺激性气味，能使湿润红色石蕊试纸变蓝。加热可加速反应，因为氨气在水中的溶解度随温度升高而降低。
This is a reaction where a **weak base is displaced by a strong base**. Ammonia gas has a characteristic pungent odour and turns damp red litmus paper blue. Heating accelerates the reaction because the solubility of ammonia in water decreases with increasing temperature.

**$\text{Ca}^{2+}$（钙离子）**：
**$\text{Ca}^{2+}$ (Calcium ions)** :
与 $\text{OH}^-$ 反应生成白色 $\text{Ca(OH)}_2$ 沉淀。$\text{Ca(OH)}_2$ 的溶解度属于"微溶"级别（$0.16\,\text{g}/100\,\text{g}\,\text{H}_2\text{O}$ at $20^\circ\text{C}$），因此沉淀通常不如 $\text{Mg(OH)}_2$ 致密，可能需要较高浓度才能观察到明显沉淀。
Reacts with $\text{OH}^-$ to form a white $\text{Ca(OH)}_2$ precipitate. $\text{Ca(OH)}_2$ is classified as "slightly soluble" ($0.16\,\text{g}/100\,\text{g}\,\text{H}_2\text{O}$ at $20^\circ\text{C}$). Therefore, the precipitate is typically less dense than $\text{Mg(OH)}_2$ and may require higher concentrations to be clearly observable.

**$\text{Cr}^{3+}$（铬(III)离子）**：
**$\text{Cr}^{3+}$ (Chromium(III) ions)** :
与 $\text{OH}^-$ 反应生成**灰绿色** $\text{Cr(OH)}_3$ 沉淀。$\text{Cr(OH)}_3$ 也是两性氢氧化物，在过量 $\text{NaOH}$ 中溶解生成绿色的 $[\text{Cr(OH)}_4]^-$（或 $\text{CrO}_2^-$）：
Reacts with $\text{OH}^-$ to form a **grey-green** $\text{Cr(OH)}_3$ precipitate. $\text{Cr(OH)}_3$ is also amphoteric, dissolving in excess $\text{NaOH}$ to form a green solution of $[\text{Cr(OH)}_4]^-$ (or $\text{CrO}_2^-$):

$$\text{Cr(OH)}_3(s) + \text{OH}^-(aq) \rightarrow [\text{Cr(OH)}_4]^-(aq)$$

在过量氨水中 $\text{Cr(OH)}_3$ 略有溶解形成紫色溶液（配合物形成），但非考试重点。
In excess ammonia, $\text{Cr(OH)}_3$ dissolves slightly to form a purple solution (complex formation), though this is not a focus of examinations.

**$\text{Cu}^{2+}$（铜(II)离子）**：
**$\text{Cu}^{2+}$ (Copper(II) ions)** :
与 $\text{OH}^-$ 反应生成**蓝色** $\text{Cu(OH)}_2$ 沉淀：
Reacts with $\text{OH}^-$ to form a **blue** $\text{Cu(OH)}_2$ precipitate:

$$\text{Cu}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Cu(OH)}_2(s)$$

$\text{Cu(OH)}_2$ 是蓝色凝胶状沉淀，在加热时分解为黑色的 $\text{CuO}$：
$\text{Cu(OH)}_2$ is a blue gelatinous precipitate. Upon heating, it decomposes to black $\text{CuO}$:

$$\text{Cu(OH)}_2(s) \xrightarrow{\Delta} \text{CuO}(s) + \text{H}_2\text{O}(g)$$

与过量氨水反应：$\text{Cu(OH)}_2$ 溶解形成深蓝色的 $[\text{Cu(NH}_3)_4]^{2+}$ 配合物：
Reaction with excess ammonia: $\text{Cu(OH)}_2$ dissolves to form the deep blue $[\text{Cu(NH}_3)_4]^{2+}$ complex:

$$\text{Cu(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Cu(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$

这个配合物的深蓝色是其特征性标识，来源于 $\text{Cu}^{2+}$ 离子与 $\text{NH}_3$ 分子结合后的电子跃迁。
The deep blue colour of this complex is a characteristic identifier, originating from **d-d electronic transitions** caused by **ligand field splitting**.

**$\text{Fe}^{2+}$（铁(II)离子）**：
**$\text{Fe}^{2+}$ (Iron(II) ions)** :
与 $\text{OH}^-$ 反应生成**暗绿色** $\text{Fe(OH)}_2$ 沉淀：
Reacts with $\text{OH}^-$ to form a **dull green** $\text{Fe(OH)}_2$ precipitate:

$$\text{Fe}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_2(s)$$

$\text{Fe(OH)}_2$ 在空气中不稳定，会迅速被氧气氧化为红棕色的 $\text{Fe(OH)}_3$：
$\text{Fe(OH)}_2$ is unstable in air and is rapidly oxidised by oxygen to reddish-brown $\text{Fe(OH)}_3$:

$$4\text{Fe(OH)}_2(s) + \text{O}_2(g) + 2\text{H}_2\text{O}(l) \rightarrow 4\text{Fe(OH)}_3(s)$$

这一氧化过程体现了 **$\text{Fe}^{2+}$ 的还原性**——在空气中 $\text{Fe(II)}$ 会自发氧化为 $\text{Fe(III)}$。
This oxidation process demonstrates the **reducing nature of $\text{Fe}^{2+}$** — $\text{Fe(II)}$ spontaneously oxidises to $\text{Fe(III)}$ in the presence of air.

**$\text{Fe}^{3+}$（铁(III)离子）**：
**$\text{Fe}^{3+}$ (Iron(III) ions)** :
与 $\text{OH}^-$ 反应生成**红棕色** $\text{Fe(OH)}_3$ 沉淀：
Reacts with $\text{OH}^-$ to form a **reddish-brown** $\text{Fe(OH)}_3$ precipitate:

$$\text{Fe}^{3+}(aq) + 3\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_3(s)$$

$\text{Fe(OH)}_3$ 不与过量 $\text{NaOH}$ 或 $\text{NH}_3$ 反应（不两性），这与其他三价阳离子不同。红棕色是 $\text{Fe(III)}$ 的强烈特征色。
$\text{Fe(OH)}_3$ does **not** react with excess $\text{NaOH}$ or $\text{NH}_3$ (it is not amphoteric), distinguishing it from other trivalent cations. Reddish-brown is a strongly characteristic colour of $\text{Fe(III)}$.

**$\text{Zn}^{2+}$（锌离子）**：
**$\text{Zn}^{2+}$ (Zinc ions)** :
与 $\text{OH}^-$ 反应生成**白色** $\text{Zn(OH)}_2$ 沉淀。$\text{Zn(OH)}_2$ 是两性氢氧化物，在过量 $\text{NaOH}$ 中溶解：
Reacts with $\text{OH}^-$ to form a **white** $\text{Zn(OH)}_2$ precipitate. $\text{Zn(OH)}_2$ is an amphoteric hydroxide, dissolving in excess $\text{NaOH}$:

$$\text{Zn(OH)}_2(s) + 2\text{OH}^-(aq) \rightarrow [\text{Zn(OH)}_4]^{2-}(aq)$$

在过量氨水中也溶解，生成 $[\text{Zn(NH}_3)_4]^{2+}$：
It also dissolves in excess ammonia, forming $[\text{Zn(NH}_3)_4]^{2+}$:

$$\text{Zn(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Zn(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$

$\text{Zn}^{2+}$ 与 $\text{Al}^{3+}$ 均可溶于过量 $\text{NaOH}$，但 $\text{Zn}^{2+}$ 溶于过量氨水而 $\text{Al}^{3+}$ 不溶，这是区分二者的关键。
Both $\text{Zn}^{2+}$ and $\text{Al}^{3+}$ dissolve in excess $\text{NaOH}$, but $\text{Zn}^{2+}$ dissolves in excess ammonia while $\text{Al}^{3+}$ does not — this is the key distinction between them.


### 12.5.4 焰色测试的原子物理原理 (Atomic Physics Principles of Flame Tests)

**焰色测试 (Flame Test)** 的原理涉及**原子发射光谱学 (atomic emission spectroscopy)** 的最基础形式。
The principle of the **Flame Test** involves the most fundamental form of **atomic emission spectroscopy**.

当金属离子或其化合物被引入火焰时，能量从火焰传递到金属原子，使原子外层的**电子从基态 (ground state) 跃迁到激发态 (excited state)**：
When a metal ion or its compound is introduced into a flame, energy is transferred from the flame to the metal atoms, causing**outer-shell electrons** to **transition from the ground state to an excited state**:

$$\text{M}(g) + \text{能量} \rightarrow \text{M}^*(g)$$

激发态原子的寿命极短（约 $10^{-8}\,\text{s}$），电子会**自发辐射 (spontaneous emission)** 回基态，释放出多余的能量：
Excited state atoms have an extremely short lifetime (approximately $10^{-8}\,\text{s}$). The electrons return to the ground state via **spontaneous emission**, releasing the excess energy:

$$\text{M}^*(g) \rightarrow \text{M}(g) + h\nu$$

根据**普朗克关系式 (Planck's relation)**，释放光子的能量与频率之间的关系为：
According to **Planck's relation**, the relationship between the energy of the emitted photon and its frequency is:

$$E = h\nu = \frac{hc}{\lambda}$$

其中：
Where:
- $E$ = 光子能量 (J)
- $E$ = photon energy (J)
- $h$ = 普朗克常数 ($6.626 \times 10^{-34}\,\text{J}\cdot\text{s}$)
- $h$ = Planck's constant ($6.626 \times 10^{-34}\,\text{J}\cdot\text{s}$)
- $\nu$ = 光频率 (Hz)
- $\nu$ = light frequency (Hz)
- $c$ = 光速 ($3.00 \times 10^8\,\text{m/s}$)
- $c$ = speed of light ($3.00 \times 10^8\,\text{m/s}$)
- $\lambda$ = 光波长 (m)
- $\lambda$ = light wavelength (m)

每种金属元素的**电子能级结构是唯一的**（由其核电荷数和电子排布决定），因此跃迁时释放的光子具有**特征波长**，表现为**特征火焰颜色**：
Each metallic element has a **unique electronic energy level structure** (determined by its nuclear charge and electron configuration), so the photons emitted during transitions have **characteristic wavelengths**, manifested as **characteristic flame colours**:

| 金属离子 | 火焰颜色 | 波长 $\lambda$ (nm) | 对应跃迁 |
|---------|---------|-------------------|---------|
| $\text{Li}^+$ | **深红色 (crimson)** | ~670 | $2p \rightarrow 2s$ |
| $\text{Na}^+$ | **黄色 (yellow)** | ~589 (双线) | $3p \rightarrow 3s$ |
| $\text{K}^+$ | **紫色 (lilac)** | ~768, 404 | $4p \rightarrow 4s$ |
| $\text{Ca}^{2+}$ | **砖红色 (brick red)** | ~622, 553 | $4p \rightarrow 4s$ |
| $\text{Ba}^{2+}$ | **苹果绿色 (apple green)** | ~524, 514 | $6p \rightarrow 5d$ |
| $\text{Cu}^{2+}$ | **蓝绿色 (blue-green)** | ~515, 450 | 多电子跃迁 |

| Metal Ion | Flame Colour | Wavelength $\lambda$ (nm) | Corresponding Transition |
|-----------|-------------|--------------------------|------------------------|
| $\text{Li}^+$ | **Crimson** | ~670 | $2p \rightarrow 2s$ |
| $\text{Na}^+$ | **Yellow** | ~589 (doublet) | $3p \rightarrow 3s$ |
| $\text{K}^+$ | **Lilac** | ~768, 404 | $4p \rightarrow 4s$ |
| $\text{Ca}^{2+}$ | **Brick red** | ~622, 553 | $4p \rightarrow 4s$ |
| $\text{Ba}^{2+}$ | **Apple green** | ~524, 514 | $6p \rightarrow 5d$ |
| $\text{Cu}^{2+}$ | **Blue-green** | ~515, 450 | Multiple electron transitions |

**为什么钠的黄色最亮？**
**Why is the yellow colour of sodium the brightest?**
钠的 $3p \rightarrow 3s$ 跃迁对应的两条谱线（$589.0\,\text{nm}$ 和 $589.6\,\text{nm}$，称为**钠D线**）恰好处于人眼视觉敏感度最高的光谱区域。同时，钠原子的电离能相对较低，容易被激发，因此即使样品中含有微量钠杂质，其黄色也会**掩盖其他元素的颜色**。这就是为什么在观察钾的紫色时必须透过**钴玻璃 (cobalt glass)**——钴玻璃吸收黄光而允许紫光通过。
The two spectral lines (589.0 nm and 589.6 nm, known as the **sodium D-lines**) corresponding to the $3p \rightarrow 3s$ transition in sodium happen to fall within the region of highest human visual sensitivity. Moreover, sodium atoms have a relatively low ionisation energy and are easily excited. Therefore, even trace amounts of sodium impurity in a sample can **overwhelm the colours of other elements**. This is why **cobalt glass** must be used when observing potassium's lilac colour — cobalt glass absorbs yellow light while allowing purple light to pass through.


### 12.5.5 气体鉴定的化学原理 (Chemical Principles of Gas Identification)

#### 氨气 ($\text{NH}_3$)
#### Ammonia ($\text{NH}_3$)

氨气是**碱性气体**。将其暴露于**湿润的红色石蕊试纸**时，氨气溶解在试纸的水分中形成 $\text{OH}^-$ 离子：
Ammonia is an **alkaline gas**. When exposed to **damp red litmus paper**, the ammonia dissolves in the moisture on the paper to form $\text{OH}^-$ ions:

$$\text{NH}_3(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{NH}_4^+(aq) + \text{OH}^-(aq)$$

$\text{OH}^-$ 使石蕊试纸由红色变为蓝色。这个反应的平衡常数 $K_b = 1.8 \times 10^{-5}$（$25^\circ\text{C}$），表明氨水是**弱碱**，但已足够使指示剂变色。试纸必须保持**湿润**，因为干燥的 $\text{NH}_3$ 分子不能产生 $\text{OH}^-$ 离子，也无法与石蕊分子发生有效相互作用。
The $\text{OH}^-$ ions change the litmus paper from red to blue. The equilibrium constant for this reaction is $K_b = 1.8 \times 10^{-5}$ ($25^\circ\text{C}$), indicating that ammonia solution is a **weak base**, but still sufficient to change the indicator's colour. The paper must be kept **damp** because dry $\text{NH}_3$ molecules cannot produce $\text{OH}^-$ ions nor effectively interact with the litmus molecules.

#### 二氧化碳 ($\text{CO}_2$)
#### Carbon Dioxide ($\text{CO}_2$)

二氧化碳通入石灰水（$\text{Ca(OH)}_2$ 饱和溶液）时的反应已在阴离子鉴定部分详细讨论。这里的核心原理是**沉淀生成与溶解的可逆性**——这是 $\text{CO}_2$ 所独有的特征，氧气的测试不会产生沉淀，氢气的测试也不会使石灰水变浑浊后变澄清。
The reaction when carbon dioxide is passed through limewater ($\text{Ca(OH)}_2$ saturated solution) has been discussed in detail in the anion identification section. The core principle here is the **reversibility of precipitate formation and dissolution** — this is unique to $\text{CO}_2$; the test for oxygen produces no precipitate, and the test for hydrogen does not cause limewater to turn cloudy and then clear again.

#### 氯气 ($\text{Cl}_2$)
#### Chlorine ($\text{Cl}_2$)

氯气具有**氧化性**和**酸性**。将湿润的石蕊试纸暴露于氯气中：
Chlorine has **oxidising** and **acidic** properties. When damp litmus paper is exposed to chlorine gas:
1. 氯气溶于水生成盐酸和次氯酸：
1. Chlorine dissolves in water to form hydrochloric acid and hypochlorous acid:

$$\text{Cl}_2(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{HCl}(aq) + \text{HOCl}(aq)$$

2. $\text{HCl}$ 的酸性使石蕊试纸先**变红**
2. The acidity of $\text{HCl}$ causes the litmus paper to **turn red** first
3. $\text{HOCl}$（次氯酸）具有强氧化性，能将石蕊色素**漂白**，使试纸变为白色
3. $\text{HOCl}$ (hypochlorous acid) is a strong oxidising agent that **bleaches** the litmus pigment, turning the paper white

这一"先红后白"的连续现象是氯气的**特征反应**，也是区分氯气与其他酸性气体（如 $\text{SO}_2$，$\text{SO}_2$ 也能使试纸变红但不完全漂白）的关键。
This "red first, then white" sequential phenomenon is the **characteristic reaction of chlorine**. It is also the key distinction between chlorine and other acidic gases (such as $\text{SO}_2$ — $\text{SO}_2$ can also turn litmus red but does not fully bleach it).

#### 氢气 ($\text{H}_2$)
#### Hydrogen ($\text{H}_2$)

氢气具有**可燃性**。将**点燃的木条**伸入氢气中（或靠近氢气源），氢气与空气中的氧气反应：
Hydrogen is **combustible**. When a **lighted splint** is inserted into hydrogen (or brought near a source of hydrogen), the hydrogen reacts with oxygen in the air:

$$2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(g)$$

反应速率极快，放出大量热，气体体积急剧膨胀，产生**尖锐的爆鸣声 (squeaky pop)**。这个声音的本质是**化学反应波**——火焰前锋在混合气体中快速传播，导致局部压力骤增产生的声波。
The reaction rate is extremely fast, releasing a large amount of heat. The gas volume expands sharply, producing a **sharp squeaky pop sound**. The essence of this sound is a **chemical reaction wave** — the flame front propagates rapidly through the mixed gases, causing a sudden local pressure increase that generates sound waves.

#### 氧气 ($\text{O}_2$)
#### Oxygen ($\text{O}_2$)

氧气支持**燃烧**。将**带余烬的木条 (glowing splint)** 伸入氧气中，氧气作为助燃剂加速了木条的燃烧：
Oxygen supports **combustion**. When a **glowing splint** is inserted into oxygen, the oxygen acts as a combustion supporter, accelerating the burning of the splint:

$$\text{C}(s) + \text{O}_2(g) \rightarrow \text{CO}_2(g)$$

纯氧中的氧气浓度（100%）远高于空气中的氧气浓度（约21%），因此燃烧速率急剧加快，表现为木条**复燃**（重新产生火焰）。带余烬而非明火的木条能确保不会先烧完余烬，使现象更明显。
The oxygen concentration in pure oxygen (100%) is far higher than that in air (approximately 21%). Therefore, the rate of combustion increases dramatically, manifested as the splint **relighting** (re-igniting with a flame). Using a glowing rather than a flaming splint ensures that the splint does not burn out prematurely, making the phenomenon more distinct.

这个反应利用了**浓度效应对反应速率的影响**——根据碰撞理论，氧气浓度增大5倍，$\text{C}$ 与 $\text{O}_2$ 的有效碰撞频率也相应增大，反应速率显著提升。
This reaction illustrates the **effect of concentration on reaction rate** — according to collision theory, when the oxygen concentration increases five-fold, the effective collision frequency between $\text{C}$ and $\text{O}_2$ also increases correspondingly, significantly enhancing the reaction rate.

#### 二氧化硫 ($\text{SO}_2$)
#### Sulfur Dioxide ($\text{SO}_2$)

二氧化硫具有**还原性**（与亚硫酸根类似）。将其通入**酸化高锰酸钾溶液**中：
Sulfur dioxide possesses **reducing properties** (similar to sulfite ions). When passed through **acidified potassium manganate(VII) solution**:

$$\text{5SO}_2(g) + 2\text{MnO}_4^-(aq) + 2\text{H}_2\text{O}(l) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 4\text{H}^+(aq)$$

$\text{MnO}_4^-$（紫色）被 $\text{SO}_2$ 还原为几乎无色的 $\text{Mn}^{2+}$，因此溶液**从紫色变为无色**。这一反应与亚硫酸根的鉴定完全一致，是 $\text{SO}_2$ 还原性的体现。
$\text{MnO}_4^-$ (purple) is reduced by $\text{SO}_2$ to nearly colourless $\text{Mn}^{2+}$, so the solution **changes from purple to colourless**. This reaction is identical to the identification of sulfite ions, reflecting the reducing nature of $\text{SO}_2$.

---


### 12.5.6 定性分析的系统逻辑 (The Systematic Logic of Qualitative Analysis)

定性分析并非孤立的单个测试，而是一整套**逻辑判断体系**。在设计鉴定方案时，需要遵循以下原则：
Qualitative analysis is not a collection of isolated tests, but an entire system of **logical judgement**. When designing an identification scheme, the following principles must be followed:

**干扰排除原则**：一种试剂可能与多种离子反应产生相似的现象，因此必须通过**序列排除**的方式逐步缩小可能范围。例如，在阴离子鉴定中，先用稀酸测试 $\text{CO}_3^{2-}$（产生气体），再用 $\text{Ba}^{2+}$ 在酸性条件下测试 $\text{SO}_4^{2-}$（产生不溶于酸的沉淀），最后用 $\text{Ag}^+$ 测试卤素离子。
**The Principle of Interference Elimination**: A single reagent may react with multiple ions to produce similar phenomena. Therefore, the range of possibilities must be gradually narrowed through **sequential elimination**. For example, in anion identification, first test for $\text{CO}_3^{2-}$ with dilute acid (produces gas), then test for $\text{SO}_4^{2-}$ with $\text{Ba}^{2+}$ under acidic conditions (produces acid-insoluble precipitate), and finally test for halide ions with $\text{Ag}^+$.

**对照实验原则**：任何观察到的现象都应通过**空白对照**和**已知标准对照**来验证，以排除试剂污染或操作失误导致的假阳性或假阴性。
**The Principle of Control Experiments**: Any observed phenomenon should be verified through **blank controls** and **known reference standards** to eliminate the possibility of false positives or false negatives caused by reagent contamination or operational errors.

**浓度敏感性原则**：某些反应需要足够高的离子浓度才能产生明显现象。例如，$\text{Ca}^{2+}$ 与 $\text{OH}^-$ 的沉淀因 $\text{Ca(OH)}_2$ 微溶，在稀溶液中可能不产生沉淀，此时应通过**浓缩**样品来确认。
**The Principle of Concentration Sensitivity**: Certain reactions require sufficiently high ion concentrations to produce observable phenomena. For example, the precipitation of $\text{Ca}^{2+}$ with $\text{OH}^-$ may not be observable in dilute solutions due to the slight solubility of $\text{Ca(OH)}_2$. In such cases, confirmation should be sought by **concentrating** the sample.

**特异性与灵敏度的权衡**：一个理想的鉴定反应应同时具有**高特异性**（仅目标离子产生该现象）和**高灵敏度**（微量也能检测到）。在实际中，往往需要多个反应互相印证。
**The Trade-off between Specificity and Sensitivity**: An ideal identification reaction should possess both **high specificity** (only the target ion produces the phenomenon) and **high sensitivity** (detectable even in trace amounts). In practice, multiple mutually corroborating reactions are often required.

---

> **结语**：Topic 12 (Experimental Techniques and Chemical Analysis) 是整个 IGCSE Chemistry 中实践性最强、与日常化学实验联系最紧密的板块。从最基本的测量原理，到精密的滴定分析，再到系统的离子鉴定方案，每一项技术背后都蕴含着深刻的物理化学原理——**分配平衡** ($R_f$ 值的本质)、**沉淀-溶解平衡**（离子鉴定的基础）、**酸碱质子转移**（滴定与指示剂的灵魂）、以及**原子能级跃迁**（焰色测试的物理根源）。理解这些原理的内在逻辑，远比机械记忆操作步骤更为重要——它让你在面对任何未知样品时，都能从第一性原理出发，设计出可靠的鉴定方案。
> **Concluding Remarks**: Topic 12 (Experimental Techniques and Chemical Analysis) is the most practically oriented section of the entire IGCSE Chemistry syllabus and the one most closely connected to everyday laboratory chemistry. From the most fundamental principles of measurement, through precise titration analysis, to systematic ion identification schemes, every technique is underpinned by profound physicochemical principles — **partition equilibrium** (the essence of $R_f$ values), **precipitation-dissolution equilibrium** (the basis of ion identification), **acid-base proton transfer** (the soul of titration and indicators), and **atomic energy level transitions** (the physical origin of flame tests). Understanding the internal logic of these principles is far more important than rote memorisation of operational procedures — it equips you, when faced with any unknown sample, to design a reliable identification scheme starting from first principles.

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
| 滴定管 (Burette) | 细长，有活塞 | 精确量取滴加液体（精度 0.05 cm³） | 使用前润洗；排气泡；读数估读至 0.01 cm³ |
| 移液管 (Pipette) | 细长，中间膨大 | 精确量取固定体积液体 | 用洗耳球吸液；最后残留液不可吹出 |
| 容量瓶 (Volumetric flask) | 梨形，细颈 | 配制精确浓度溶液 | 定容时视线平齐刻度线；摇匀后再定容 |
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


### E. 气体的制备与收集方法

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

**E.3 常见气体的制备反应与收集方法速查**

| 气体 | 实验室制备反应 | 收集方法 | 验满/检验 |
|------|-------------|---------|---------|
| $\text{O}_2$ | $2\text{H}_2\text{O}_2 \xrightarrow{\text{MnO}_2} 2\text{H}_2\text{O} + \text{O}_2$ 或 $2\text{KMnO}_4 \xrightarrow{\Delta} \text{K}_2\text{MnO}_4 + \text{MnO}_2 + \text{O}_2$ | 排水法或向上排空气法 | 带火星木条复燃 |
| $\text{H}_2$ | $\text{Zn} + \text{H}_2\text{SO}_4 \rightarrow \text{ZnSO}_4 + \text{H}_2$ | 排水法或向下排空气法 | 点燃爆鸣声 |
| $\text{CO}_2$ | $\text{CaCO}_3 + 2\text{HCl} \rightarrow \text{CaCl}_2 + \text{H}_2\text{O} + \text{CO}_2$ | 向上排空气法 | 石灰水变浑浊 |
| $\text{NH}_3$ | $2\text{NH}_4\text{Cl} + \text{Ca(OH)}_2 \xrightarrow{\Delta} \text{CaCl}_2 + 2\text{H}_2\text{O} + 2\text{NH}_3$ | 向下排空气法 | 红色石蕊试纸变蓝 |
| $\text{Cl}_2$ | $\text{MnO}_2 + 4\text{HCl} \xrightarrow{\Delta} \text{MnCl}_2 + 2\text{H}_2\text{O} + \text{Cl}_2$ | 向上排空气法 | 淀粉碘化钾试纸变蓝 |
| $\text{SO}_2$ | $\text{Na}_2\text{SO}_3 + \text{H}_2\text{SO}_4 \rightarrow \text{Na}_2\text{SO}_4 + \text{H}_2\text{O} + \text{SO}_2$ | 向上排空气法 | $\text{KMnO}_4$ 紫色褪去 |


### F. 色谱法的详细操作步骤

**F.1 纸色谱 (Paper Chromatography) 原理**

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

$$R_f = \frac{\text{distance travelled by substance}}{\text{distance travelled by solvent front}}$$

**影响 $R_f$ 值的因素**（已知：$R_f$ 值不是绝对的！不同条件下数据不同）：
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


