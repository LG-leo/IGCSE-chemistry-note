# Topic 12: Experimental Techniques and Chemical Analysis — In-Depth Principles

---

## Study sequence

> Note: the section numbers in these notes (e.g. 12.1.2) are internal numbering and do not always match the syllabus clause numbers; see the italic syllabus annotation under each heading for the clause actually covered.

1. **Core · Choose the apparatus or technique from the task.** Identify the quantity to measure, the intended product, and the property that makes separation possible. After filtering, name which material is in the residue and which is in the filtrate.
2. **Core · Record what was actually observed.** In qualitative analysis, use a fresh portion for each test. Record precipitate colour when adding reagent dropwise and what happens in excess as separate observations. For chromatography start with the baseline and compare spots on the same run.
3. **Supplement and practical application · Use data to justify conclusions.** Calculate $R_f$ from the baseline, apply Topic 3 stoichiometry to titration data, and practise planning routes that recover every requested substance. In Paper 6 use the supplied qualitative notes to check the reagent and the expected observation.

## 12.1 Experimental Design

### 12.1.1 Fundamental Concepts of Experimental Measurements
*Syllabus 12.1.1 (Core)*

Chemistry is a **quantitative science**, and every experiment relies on the precise measurement of physical quantities. The essence of measurement is comparing a quantity to be measured against a **standard unit**. In chemical experiments, the most fundamental and core measurable physical quantities include: **time**, **temperature**, **mass**, and **volume**. Each physical quantity corresponds to specifically designed instruments, and the choice of instrument directly determines the **precision** and **accuracy** of the measurement results.

### 12.1.2 Time Measurement Instruments
*Syllabus 12.1.1(a) (Core)*

**Stop-watches** are the most essential time-measuring tools in chemical kinetics experiments. The smallest scale division of a stop-watch (typically 0.01 s or 0.1 s) determines the **resolution** of the measurement. However, in practical operation, human reaction delay (typically between 0.2–0.3 s) is the main factor limiting measurement precision. Therefore, when reaction rates are very fast, **data loggers** with sensors should be used for automatic timing to eliminate human error.

### 12.1.3 Temperature Measurement Instruments
*Syllabus 12.1.1(b) (Core)*

**Thermometers** operate on the principle of **thermal expansion** of substances. Common **liquid-in-glass thermometers** utilise the expansion of mercury or alcohol — when temperature rises, the liquid volume increases and the column rises along the capillary tube; when temperature falls, the liquid contracts and the column descends. The **range** and **scale division** of a thermometer must match the experimental requirements:

- **Ordinary thermometer**: Range $-10^\circ\text{C}$ to $110^\circ\text{C}$, scale division $1^\circ\text{C}$, suitable for routine experiments

A core principle of temperature measurement is **thermal equilibrium** — the thermometer must be in full contact with the system being measured until the temperatures of both are identical. Only then does the reading represent the true temperature of the system. If the thermometer is read after being removed from the system, the reading will deviate from the true value due to the influence of the ambient temperature.

**Temperature calibration** is a non-negligible issue. Thermometer scales are based on the **fixed-point calibration method** — using the freezing point ($0^\circ\text{C}$) and boiling point ($100^\circ\text{C}$, under standard atmospheric pressure) of water as two reference points. If the thermometer reading deviates at these two points, all measured values require correction.

### 12.1.4 Mass Measurement Instruments
*Syllabus 12.1.1(c) (Core)*

**Balances** have evolved from mechanical to electronic principles. At the IGCSE level, two main types are used:

**Electronic Balances (Digital Balances)** display the mass directly on a digital readout. The scale division of an electronic balance is typically $0.01\,\text{g}$ or $0.001\,\text{g}$.

When using a balance, the following principles must be understood:

- **Calibration**: The balance must be calibrated with standard masses before use because gravitational acceleration varies with geographical location
- **Levelling**: The balance must be placed on a level surface; otherwise, gravitational components will cause systematic errors
- **Zero Drift**: Electronic components may experience zero drift due to temperature effects, so the balance must be zeroed before each weighing
- **Error Propagation**: When using the "method of differences" (weighing before and after a reaction, e.g., measuring $\text{CO}_2$ gas release), the errors from two weighings are superimposed

### 12.1.5 Volume Measurement Instruments
*Syllabus 12.1.1(d)(e)(f)(g) (Core)*

Volume measurement is one of the most precise operations in chemical experiments, with different instruments having fundamentally different design principles.

**Burette**:
A burette is an instrument for precisely **dispensing** variable volumes of liquid. Its design is based on the following principles:
- The slender, uniformly-bore glass tube ensures significant changes in liquid column height per unit volume, thereby improving reading precision
- The **stopcock** controls flow rate, with precision down to one drop (approximately $0.05\,\text{cm}^3$)
- Readings must be taken at the **lowest point of the meniscus**; water forms a concave meniscus because the **adhesive forces between water and glass are greater than the cohesive forces between water molecules**, so the water creeps up the wall of the tube (mercury is the opposite — cohesion beats adhesion, giving a convex meniscus)
- Standard burettes have a capacity of $50.00\,\text{cm}^3$ with a scale division of $0.1\,\text{cm}^3$; readings are recorded **to 0.05 cm³** (the second decimal place is estimated as 0 or 5)

$$\text{Volume dispensed} = V_{\text{final}} - V_{\text{initial}}$$

**Volumetric Pipette**:
A volumetric pipette is an instrument for precisely **transferring** a fixed volume of liquid. Its principle utilises **siphoning action** — after liquid is drawn above the calibration mark, controlling the sealing of the fingertip allows the liquid level to slowly descend to the mark. At this point, the pipette contains precisely the calibrated volume. When released, the liquid flows out by gravity. The small amount remaining at the tip **must not be blown out**, because the pipette's calibration already accounts for this residual amount. Common sizes include $10.00\,\text{cm}^3$, $20.00\,\text{cm}^3$, and $25.00\,\text{cm}^3$.

**Measuring Cylinder**:
Measuring cylinders are used for approximate volume measurements. Their design is simply **geometry**: the tube has a uniform cross-section, so the volume of liquid is proportional to the height of the column ($V = \pi r^2 h$) and the volume can be read directly from a scale. The scale division of a measuring cylinder is much larger than that of a burette or volumetric pipette, typically $1\,\text{cm}^3$ or $0.5\,\text{cm}^3$, making it suitable for operations not requiring high precision. When in use, it must be placed on a level surface and read vertically, with the line of sight level with the lowest point of the meniscus (**parallax elimination**).

**Gas Syringe**:
A gas syringe is a specialised instrument for measuring **gas volumes**. Its core structure is a sealed glass barrel with a plunger. When gas enters the syringe through tubing, it pushes the plunger outward, and the volume is read from the scale. The greatest advantage of the gas syringe is that it allows **real-time monitoring** of gas production within a **closed system**, making it suitable for reaction rate studies. Typical capacities are $100\,\text{cm}^3$ or $50\,\text{cm}^3$, with a scale division of $1\,\text{cm}^3$.

If the temperature changes during the experiment, even if the amount of substance $n$ remains constant, the volume $V$ will change due to variations in $T$. Therefore, when comparing volume readings at different times, the temperature must be kept constant, or a temperature correction must be applied.

### 12.1.6 Principles for Evaluating Experimental Methods
*Syllabus 12.1.2 (Core)*

Evaluating the merits of an experimental method requires consideration from multiple dimensions:

**Precision**: The **degree of consistency** among repeated measurements, reflecting the magnitude of **random errors**. High precision means small dispersion among measured values, but does not necessarily mean they are close to the true value.

**Accuracy**: The **degree of closeness** between measured values and the **true value**, reflecting the magnitude of **systematic errors**. High accuracy means the measured values are collectively close to the true value.

**Reliability**: The **reproducibility** of experimental results. A reliable experiment should yield consistent results at different times and when performed by different operators.

**Validity and Suitability**: Whether the experimental method truly measures what it claims to measure, and whether it is suitable for the specific experimental conditions (e.g., temperature range, concentration range, reaction rate, etc.).

**Safety**: Whether the chemical substances and operational steps involved in the experiment present any hazards.

**Economic and Time Efficiency**: The cost, time required, and availability of necessary apparatus and equipment.

**Examples of advantages and disadvantages of specific apparatus and methods (Syllabus 12.1.2)**:

- **Measuring cylinder vs burette / volumetric pipette**: a measuring cylinder is less precise (±0.5 cm³) but quick and suitable for rough volumes; a burette is precise (±0.05 cm³) but needs rinsing, bubble removal and two readings, and is slower; a volumetric pipette is the most precise for a fixed volume (±0.06 cm³) but delivers only one nominal volume
- **Electronic balance vs mechanical balance**: an electronic balance gives a direct, precise reading (0.01 g or 0.001 g); a mechanical balance is less precise and depends more on levelling and calibration
- **Gas syringe vs measuring cylinder / collection over water**: a gas syringe allows real-time readings in a closed system, but is more expensive and has a limited capacity; collection over water or a measuring cylinder is simpler, but the gas is damp and continuous real-time readings are difficult
- **Filtration vs decanting**: filtration gives a clear filtrate and recovers the solid, but is slower; decanting is quick but separation is incomplete
- **Water-bath heating vs direct heating**: a water bath heats evenly and is safer for flammable liquids, but heating is slower and the temperature is limited by the boiling point of water

**Answer example**: when asked "How can the apparatus be changed to give more accurate results?", a suitable answer is "use a burette instead of a measuring cylinder" (see 0620/61 May–June 2024 Q2(f)(iii)). Identify the source of error in the original method first, then give the more precise alternative.

### 12.1.7 Basic Concepts of Solutions
*Syllabus 12.1.3(a)–(f) (Core)*

Understanding the strict definitions of solution-related terminology is a prerequisite for correct experimental operation and data analysis.

**Solvent**: The substance that dissolves other substances, typically the component present in the largest quantity in an experiment. In aqueous solutions, water is the solvent. The choice of solvent is based on the **"like dissolves like" principle** — polar solvents dissolve polar solutes, and non-polar solvents dissolve non-polar solutes.

**Solute**: The substance that is dissolved in the solvent. Solutes can be solids, liquids, or gases. When a solute dissolves, its particles (molecules or ions) become surrounded by solvent molecules — a process called **solvation**.

**Solution**: A **homogeneous mixture** formed by the uniform dispersion of a solute in a solvent. The components of a solution are mixed uniformly at the molecular or ionic level, with no phase separation.

**Saturated Solution**: A solution in which, at a **specified temperature**, the solvent has dissolved the **maximum concentration** of solute possible. At this point, a **dynamic equilibrium** is established between the undissolved solute and the dissolved solute:

$$\text{Solute (undissolved)} \rightleftharpoons \text{Solute (dissolved)}$$

The essence of this equilibrium is that the rate at which solute dissolves from the solid surface equals the rate at which solute returns from the solution to the solid surface (**crystallisation rate**). The saturation concentration varies with temperature — for most solids, solubility increases with temperature. Solubility is expressed quantitatively as:

$$\text{Solubility} = \frac{\text{mass of solute (g)}}{\text{100 g solvent}} \quad \text{at a specified temperature}$$

**Residue**: The substance that **remains** after evaporation, distillation, filtration, or any similar separation process. In filtration, the residue is the insoluble solid retained on the filter paper; in evaporation, the residue is the solid left after the solvent has been boiled off.

**Filtrate**: The clear liquid or solution that has **passed through a filter**. The filtrate contains all particles capable of passing through the pores of the filter paper — i.e., the solvent and all soluble solutes.

### 12.1.8 Designing Data Tables and Handling Anomalous Results (extension / optional)
*Syllabus No separate clause: extension / optional background (data handling)*

**Basic rules for data tables** (Paper 5/6 directly asks you to "design a table"):
- **Column headings must include both the physical quantity and its unit**, with the unit written after a slash: e.g. `Volume of gas / cm³`, `Mass / g`, `Time / s`
- The **first column is usually the independent variable** (the quantity the experimenter changes); subsequent columns are dependent variables (quantities measured)
- Repeated readings of the dependent variable should be **listed in separate rows** (e.g. Reading 1, 2, 3), with a final column left for the **Mean**
- The number of decimal places must match the precision of the apparatus (e.g. a burette is read to 0.05 cm³ or 0.10 cm³, never 0.123 cm³)

**Means and anomalous results**:
- The purpose of repeating measurements is to **reduce random errors**; taking the mean is the most common technique
- **Anomalous result (outlier)**: a reading clearly inconsistent with the rest, usually caused by operator error (misreading the scale, missing a reagent, shaking the apparatus)
- Handling: **record it honestly in the table** (never falsify it), **exclude it when calculating the mean**, and state in your answer that "this value was judged anomalous and discarded"
- Simple criterion: a value whose deviation from the mean clearly exceeds the scatter of the remaining data, or one that falls outside a physically reasonable range

**Consistency of significant figures**: values in the same column should have the same number of significant figures (e.g. 24.0, 23.9, 24.1) — never mix 24 with 23.95.

### 12.1.9 Percentage Error and Uncertainty (extension / optional)
*Syllabus No separate clause: extension / optional background (data handling)*

**Uncertainty**: every measuring instrument has a precision limit; the smallest scale division determines the **maximum possible error** of one reading. Common instrument precisions (frequently examined):

| Instrument | Uncertainty per reading | Notes |
|------|----------------|------|
| Measuring cylinder | ±0.5 cm³ | rough measure |
| Burette | ±0.05 cm³ | read twice (initial + final), total uncertainty ±0.10 cm³ |
| Pipette | ±0.06 cm³ | single graduation, high precision |
| Thermometer | ±0.5 °C | depends on the scale interval |
| Digital balance | ±0.01 g or ±0.001 g | depends on range and precision |

**Percentage error formula**:

$$\text{Percentage error} = \frac{\text{uncertainty}}{\text{measured value}} \times 100\%$$

**Example**: measuring 25.0 cm³ with a ±0.5 cm³ measuring cylinder gives a percentage error of 0.5/25.0 × 100% = 2.0%. Using a ±0.06 cm³ pipette instead reduces the error to 0.24%.

**Worked example — burette uncertainty on a titre**: each reading is ±0.05 cm³ and a titre needs two readings, so the total uncertainty is ±0.10 cm³; for a titre of 24.20 cm³ the percentage error is $(0.10 \div 24.20) \times 100\% = 0.41\%$.

**Ways to reduce percentage error**:
1. **Measure larger volumes/masses** (the denominator of the error increases) — e.g. use a 25.0 cm³ pipette instead of a 10.0 cm³ one
2. **Choose more precise apparatus** (the numerator of the error decreases)
3. **Repeat measurements and take the mean** (reduces random error, not systematic error)
4. **Heat to constant mass** (ensures the reaction/drying is complete, avoiding weighing errors)
5. **Use a data logger and data sensors** (automatic recording, eliminating human reading errors)

**Systematic vs random errors** (echoing 12.1.6):
- **Systematic error**: caused by uncalibrated instruments, flawed methods, or impure reagents; the result is **always too high or always too low**; repeating measurements cannot eliminate it
- **Random error**: caused by reading and small environmental fluctuations; direction is random; **taking the mean reduces it**

---

## 12.2 Acid-Base Titrations

### 12.2.1 Fundamental Principles of Titration
*Syllabus 12.2.1 / 12.2.2 (Core)*

Acid-base titration is a **quantitative analytical technique** whose core principle is based on the **neutralisation reaction**:

$$\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$$

The essence of titration is: a solution of known concentration (the **titrant**) is gradually added from a burette to a known volume of a solution of unknown concentration (the **analyte**). By observing the colour change of an **indicator**, the moment when the reaction is just complete is identified — this is the point the titration is aiming at.

### 12.2.2 Core Components of the Titration Apparatus
*Syllabus 12.2.1(a)(b)(c) (Core)*

**Burette**:
The design of the burette embodies a combination of geometric precision and fluid dynamics principles. The uniform internal diameter ensures that the volume change per unit height is consistent throughout, effectively converting volume measurements into linear displacement readings. The precision scale allows the operator to control the added liquid with great accuracy, down to approximately $0.05\,\text{cm}^3$ (one drop). When reading, the burette must be **vertically clamped** to a stand, with the eye level with the lowest point of the meniscus to eliminate **parallax error**.

**Volumetric Pipette and Pipette Filler**:
The volumetric pipette ensures precise liquid transfer through accurate volume calibration. When using a filler to draw up liquid, one crucial principle must be followed: **the mouth must never be used for pipetting**. This is a safety consideration to prevent acids, alkalis, or toxic liquids from entering the mouth. The procedure of using a pipette embodies the principle of **rinsing** — before drawing the test liquid, the pipette is rinsed 2–3 times with the liquid to be measured. The purpose is to remove residual water inside the pipette, preventing dilution of the test solution. The physical rationale is that residual water would alter the concentration of the original solution, undermining the basis of quantitative analysis.

**Conical Flask (Erlenmeyer Flask)** :
The conical flask has specific functional design considerations: its narrow neck effectively prevents liquid splashing during swirling; its wide base facilitates thorough mixing of the titrant and analyte, either by magnetic stirrer or manual swirling. During titration, a **white tile** should be placed under the conical flask to make the indicator colour change more clearly visible.

**Indicator**: 2–3 drops of a **suitable indicator** are added to the conical flask; it marks the **end-point** by a colour change. A suitable indicator for a titration must give a sharp, single colour change near the end-point; universal indicator is not suitable because it shows a continuous range of colours.

### 12.2.3 Principles of Titration Indicators
*Syllabus 12.2.1(c) / 12.2.2 (Core)*

Acid-base indicators are themselves **weak organic acids or bases**, whose molecular structures exhibit different colours between their **acid form (HIn)** and **base form (In$^-$)** . A **proton transfer equilibrium** exists between these two forms:

$$\text{HIn}(aq) \rightleftharpoons \text{H}^+(aq) + \text{In}^-(aq)$$

$$\text{Colour A} \quad \quad \text{Colour B}$$

According to Le Chatelier's principle:
- In an acidic environment (high $[\text{H}^+]$), the equilibrium shifts left, and **Colour A** dominates
- In an alkaline environment (low $[\text{H}^+]$), the equilibrium shifts right, and **Colour B** dominates

### 12.2.4 Determining the End-Point
*Syllabus 12.2.2 (Core)*

The **end-point** is the moment when the indicator changes colour — the experimentally observed sign that the reaction is just complete. The method of determining the end-point varies depending on the type of indicator:

- **Thymolphthalein**: Colourless in acidic solutions, blue in alkaline solutions. When alkali is added to acid, look for the first persistent pale blue; when acid is added to alkali, the end-point is when the blue just disappears and becomes colourless.
- **Methyl orange**: Red in acidic solutions, yellow in alkaline solutions. When alkali is added to acid, the end-point is from red through orange to yellow; when acid is added to alkali, the colour changes from yellow through orange (orange-red) to red.

**Choosing a suitable indicator**: the indicator must change colour **within the sharp pH change at the end-point** (the near-vertical section of the titration curve), so that the colour change and the complete reaction almost coincide. If the indicator changes outside that range, the colour change comes before or after the reaction is complete and the titre is wrong. Universal indicator is **not** a suitable indicator for a titration: it shows many colours (red → orange → yellow → green → blue → purple) continuously across the pH range, so there are too many colour changes and no single sharp end-point to show exactly when the reaction is complete (see 0620/43 Oct–Nov 2024 Q4(a)(ii)).

A key operational technique: when approaching the end-point, the titrant should be added **"half-drop by half-drop"** — first open the stopcock to let half a drop hang at the tip of the burette, touch this half-drop to the inner wall of the conical flask, then rinse the wall with deionised water and swirl. This operation significantly improves the precision of locating the end-point.

### 12.2.5 Physicochemical Sources of Titration Errors
*Syllabus No separate clause: background understanding*

Understanding the diverse sources of error in titration is a prerequisite for improving experimental quality:

**Operational Errors**:
- **Reading error**: Line of sight not level with the lowest point of the meniscus, causing parallax
- **Burette leakage**: Stopcock not fully closed, causing continuous leakage of titrant
- **Insufficient swirling**: Local overtitration, leading to premature end-point determination
- **Excessive titration speed**: Insufficient mixing and reaction time, causing end-point "drift"

**Systematic Errors**:
- **Inappropriate indicator selection**: the indicator's colour change does not occur at the end-point
- **Inaccurate titrant concentration calibration**: Insufficient purity or drying of the primary standard substance
- **Temperature effects**: Temperature changes affect solution volume (thermal expansion/contraction) and reaction equilibrium
- **$\text{CO}_2$ interference**: Carbon dioxide from the air dissolves in water to form carbonic acid, consuming titrant

**End-Point Judgement Errors**:
- Different operators perceive colours differently
- The indicator itself is a weak acid or base and consumes a very small amount of titrant (called the **indicator blank**)

### 12.2.6 Core Quantitative Relationships in Titration Analysis
*Syllabus No separate clause: background understanding linked to Topic 3 stoichiometry*

The quantitative basis of titration analysis is **stoichiometric relationships**. For the reaction:

$$a\text{A} + b\text{B} \rightarrow \text{products}$$

When the reaction is just complete:

$$n_A : n_B = a : b$$

$$\frac{c_A V_A}{a} = \frac{c_B V_B}{b}$$

Where $c$ is concentration (mol/dm³) and $V$ is volume (dm³). This relationship is the mathematical heart of all volumetric analysis, linking a measurable physical quantity (volume) to a quantity that cannot be directly measured (concentration).

**Worked example — concentration from titration results**: 25.0 cm³ of $\text{NaOH}$ is titrated with 0.100 mol/dm³ $\text{HCl}$; the accurate titres are 24.10, 24.20 and 24.15 cm³. Calculate $c(\text{NaOH})$.

1. mean $V(\text{HCl}) = (24.10 + 24.20 + 24.15) \div 3 = 24.15$ cm³
2. $n(\text{HCl}) = c \times V = 0.100 \times (24.15 \div 1000) = 2.415 \times 10^{-3}$ mol
3. $\text{HCl} + \text{NaOH} \rightarrow \text{NaCl} + \text{H}_2\text{O}$, so $n(\text{NaOH}) = 2.415 \times 10^{-3}$ mol
4. $c(\text{NaOH}) = n \div V = (2.415 \times 10^{-3}) \div 0.0250 = 0.0966$ mol/dm³

---

## 12.3 Chromatography

**Interpret first, then calculate.** Compare spot positions measured above the pencil baseline on the same chromatogram. An unknown with spots at two heights contains at least two separated components. At Supplement, a spot centred 2.4 cm above the baseline with the solvent front 6.0 cm above it gives $R_f=2.4/6.0=0.40$, with no units. A locating agent reveals otherwise invisible spots. On a diagram without a scale, a spot above the midpoint between the baseline and the solvent front has $R_f>0.50$. See 0620/21 May–June 2026 Q40.

### 12.3.1 Physicochemical Principles of Chromatographic Separation (optional background)
*Syllabus 12.3.1 (Core); partition equilibrium etc. is extension / optional*

Chromatography is a class of separation techniques based on **differences in the distribution of components between a stationary phase and a mobile phase**. At the IGCSE level, the focus is on **paper chromatography**, whose core principles involve several layers:

**Partition Equilibrium**:
When a substance dissolves in a solvent, and the solvent acts as the **mobile phase** moving along the **stationary phase** (water molecules adsorbed onto cellulose fibres of the filter paper), the solute molecules establish a **dynamic partition equilibrium** between the mobile and stationary phases:

$$\text{Solute}_{\text{(mobile phase)}} \rightleftharpoons \text{Solute}_{\text{(stationary phase)}}$$

This equilibrium obeys the **partition law** (also known as the distribution law):

$$K = \frac{[\text{Solute}]_{\text{stationary phase}}}{[\text{Solute}]_{\text{mobile phase}}}$$

Where $K$ is the **partition coefficient**. Substances with larger $K$ values tend to remain more in the stationary phase and therefore move more slowly; substances with smaller $K$ values tend to move more with the mobile phase and therefore move more quickly.

**Capillary Action**:
The driving force for the upward movement of the solvent along the filter paper is **capillary action**. When the filter paper is immersed in the solvent, the **adhesive forces** between the solvent molecules and the paper fibres are greater than the **cohesive forces** between the solvent molecules themselves, causing the solvent to be "sucked" into the microscopic gaps between fibres.

### 12.3.2 Operational Principles of Paper Chromatography
*Syllabus 12.3.1 (Core)*

While the operation of paper chromatography may appear simple, each step is based on specific chemical principles:

**Spotting**:
The sample solution is spotted onto a **baseline** approximately 1–2 cm from the bottom of the filter paper. The reason a pencil (not ink) must be used for marking the baseline is that ink pigments themselves would dissolve in the solvent and migrate, interfering with the chromatographic results. After each spotting, the solvent must be allowed to fully evaporate before repeating the spotting, in order to **concentrate** the sample and improve subsequent detection sensitivity.

**Development**:
The filter paper is placed in a sealed chromatography tank, with the solvent level below the baseline. This condition is extremely critical — if the solvent level is above the baseline, the sample would directly dissolve into the solvent reservoir rather than being carried along the filter paper, rendering separation meaningless. The purpose of the sealed environment is to **saturate** the air inside the tank with solvent vapour, preventing excessive evaporation of solvent from the filter paper and ensuring the mobile phase continues to move upward steadily.

**The Essence of Separation**:
**Optional background** — The fundamental reason why different components in a mixture travel different distances along the chromatography direction is that each component has a **different partition coefficient $K$** between the stationary and mobile phases. This difference can originate from:

1. **Polarity differences**: The more polar a substance, the stronger its interaction with the stationary phase (polar water molecules), resulting in shorter travel distance (smaller $R_f$)
2. **Molecular size**: Smaller molecules dissolve more readily in the mobile phase and migrate with it
3. **Hydrogen bonding ability**: Functional groups capable of hydrogen bonding with the stationary phase (e.g., $-\text{OH}$) slow down movement

### 12.3.3 Physical Meaning of the $R_f$ Value
*Syllabus 12.3.2 / 12.3.4 (Core / Supplement)*

The **$R_f$ value (Retention Factor / Retardation Factor)** is a characteristic constant describing the migration behaviour of a substance in a specific chromatographic system:

$$R_f = \frac{\text{distance travelled by substance}}{\text{distance travelled by solvent front}}$$

The $R_f$ value describes how far a spot travels relative to the solvent front; it reflects how the substance partitions between the fixed and moving phases. $R_f$ always lies between 0 and 1:

- $R_f \approx 0$: The substance is strongly adsorbed to the stationary phase and hardly moves with the mobile phase
- $R_f \approx 1$: The substance is almost completely dissolved in the mobile phase and moves with the solvent front
- $R_f \approx 0.5$: The spot travels about half as far as the solvent front

The $R_f$ value is a **system-dependent parameter** — the same substance will have different $R_f$ values under different solvent systems, temperatures, and types of filter paper. Therefore, identification of a substance requires parallel experiments using **known reference standards** under **identical conditions**, comparing $R_f$ values to confirm identity.

**Worked example**: the substance travels 4.2 cm from the baseline and the solvent front travels 6.0 cm, so $R_f = 4.2 \div 6.0 = 0.70$.

### 12.3.4 Chromatographic Identification of Pure Substances and Mixtures
*Syllabus 12.3.2(a)(b) (Core)*

On a chromatogram:
- **Pure substance**: One spot is consistent with a pure substance under those conditions. Different compounds can overlap.
- **Mixture**: Produces **multiple spots**, each spot corresponding to one component
- **Unknown identification**: If an unknown substance and a known standard have the same $R_f$ value under identical conditions, they can be preliminarily identified as the same substance

**Read a chromatogram.** The baseline is at 0 cm and the solvent front is at 6.0 cm. Standards A and B have spots at 2.4 and 4.2 cm respectively. The unknown has a spot at both heights.

~~~text
6.0 cm |---------------------- solvent front
4.2 cm |          ●     ●
2.4 cm |    ●           ●
0.0 cm |---------------------- baseline
            A     B     ?
~~~

The unknown matches A and B under these conditions and contains at least two components. Their $R_f$ values are 0.40 and 0.70.

### 12.3.5 Principles for Detecting Colourless Substances
*Syllabus 12.3.3 (Supplement)*

For colourless substances, apply a suitable locating agent after the chromatogram has developed to make the spots visible. The syllabus leaves the choice of agent open.

### 12.3.6 Broader Principles of Chromatography (optional background)
*Syllabus No separate clause: extension / optional (adsorption, column chromatography and TLC)*

Paper chromatography is merely an introductory form of chromatography. The broader principles can be extended to:

**Adsorption Chromatography**: Separates substances based on their differential adsorption capacity onto a solid adsorbent (such as silica gel or alumina). The adsorption process is essentially a **surface interaction** — polar interactions between active sites on the adsorbent surface and the solute molecules.

**Column Chromatography**: The adsorbent is packed into a glass column, and the sample and eluent (mobile phase) are added from the top. Different components elute from the bottom of the column sequentially based on their adsorption strengths, forming an **elution curve (chromatogram)**. Each pure component collected is called a **fraction**.

**Thin Layer Chromatography (TLC)** : The adsorbent is coated onto a glass or aluminium plate instead of filter paper. It offers advantages of faster separation, higher resolution, and easier visualisation, with the $R_f$ value defined identically to paper chromatography.

---

## 12.4 Separation and Purification

**Account for each desired product.** If ethanol contains solid NaCl and ZnCO₃, both insoluble in ethanol, filter first and keep the ethanol filtrate. Add water to the residue to dissolve NaCl, then filter again. Wash and dry the second residue to obtain ZnCO₃. Evaporate the water from the second filtrate to recover solid NaCl. Name the fraction you keep each time. See 0620/61 May–June 2024 Q4.

### 12.4.1 Physicochemical Basis of Separation Methods
*Syllabus 12.4.1 / 12.4.2 (Core); magnetic separation is extension / optional*

The ultimate goal of separating a mixture is to **purify** the target component from other substances. The essence of all separation methods is to exploit **differences in physical properties** among the components of a mixture by applying some driving force to achieve spatial separation. These physical properties include: **solubility**, **boiling point**, **particle size**, **density**, **polarity**, **volatility**, **magnetism**, and **electrical charge**, among others.

**Choosing the method**: insoluble solid from a liquid → **filtration**; a dissolved solid recovered from its solution → **crystallisation**; two liquids with a large boiling-point difference (about $40\,^\circ\text{C}$ or more — a working rule, not a syllabus figure) → **simple distillation**; two liquids with close boiling points → **fractional distillation**; one component soluble in a chosen solvent → **dissolving in a suitable solvent**.

**Magnetic Separation** (extension / optional; Syllabus 12.4.1 lists only methods (a)–(e)): a method that exploits **differences in magnetism** between components. Iron, nickel, and cobalt (and their alloys) are ferromagnetic and are attracted by a magnet, whereas other common substances (sand, salt, plastic) are not. Typical application: separating iron filings from sand (e.g. the "sand + salt + iron filings" question in AO2 category 1️⃣6️⃣) — first use a **magnet** to remove the iron filings (physical separation), then dissolve the salt in water and **filter** (sand remains as the residue), and finally recover the salt by **evaporation/crystallisation**. Note that magnetic separation is a **physical method** — it does not change chemical properties; if the question asks you to "confirm a substance is iron", you must additionally use a chemical test (e.g. reaction with dilute acid producing hydrogen).

### 12.4.2 Dissolution and Extraction
*Syllabus 12.4.1(a) (Core)*

**Using a suitable solvent**:
This is the most fundamental and commonly used separation method. Its principle is based on the **"like dissolves like"** rule — polar solutes dissolve in polar solvents, and non-polar solutes dissolve in non-polar solvents. In a mixture, if only one component is soluble in a particular solvent, it can be selectively extracted from the mixture.

### 12.4.3 Filtration
*Syllabus 12.4.1(b) (Core)*

Filtration is a technique for solid-liquid separation based on **differences in particle size**. Its core principle relies on the **sieving effect of a porous medium** — filter paper (or filter membrane) contains numerous micron-sized pores through which liquid (and solutes dissolved within it) can pass freely, while solid particles are retained because their size exceeds the pore diameter.

**Gravity Filtration**:
The liquid passes through the filter paper under the influence of gravity alone. The filter paper is folded into a **cone** to increase the filtration area and maintain a consistent three-layer thickness to prevent tearing. During filtration, a glass rod is used to guide the liquid toward the centre of the filter paper, preventing splashing; the filtrate should flow along the inner wall of the container to prevent splashing. The liquid level in the filter paper should be **below** the paper's edge by approximately 0.5 cm; otherwise, solid particles may creep over the edge of the filter paper due to capillary action (the "wicking effect").

### 12.4.4 Crystallisation
*Syllabus 12.4.1(c) (Core)*

Crystallisation is a method for purifying solid substances from solution based on **differences in solubility**. Its core principle is that different substances exhibit different degrees of change in solubility with temperature in the same solvent.

Slow cooling generally gives **larger crystals** because solute molecules have sufficient time to arrange themselves in the most thermodynamically stable manner; rapid cooling gives small crystals, which may even trap impurities. Purity is not guaranteed by slow cooling alone — it comes from thorough filtering, washing and drying.

**Standard procedure for preparing pure crystals**:
1. **Heat to the saturation / crystallisation point**: heat the solution (water bath or gentle flame, stirring with a glass rod) until saturation or the crystallisation point; test with a drop on a watch glass or add a seed crystal
2. **Cool to crystallise**: leave the saturated solution to cool slowly so that crystals form
3. **Filter and wash**: filter (or decant) to collect the crystals and wash them with a little cold distilled water (or ice-cold water) to remove residual mother liquor
4. **Dry**: drain on filter paper and dry in an oven (or in a warm place) to obtain dry, pure crystals

Assessment points (see 0620/43 Oct–Nov 2024 Q4(c), 0620/41 Oct–Nov 2024 Q3(d)(iii)): heat the solution (heat/warm the solution) → to saturation point / crystallisation point + allow to cool → suitable method of drying.

**Calculate crystallisation.** At a fixed temperature, 100 g of water can dissolve 40 g of a salt. A solution contains 24 g of that salt. It reaches saturation when 60 g of water remains (24 ÷ 40 × 100). When just 30 g of water remains, 12 g stays dissolved (40 × 30 ÷ 100) and 12 g crystallises (24 − 12). Check whether the data refer to the amount of solvent or the amount of solution.

### 12.4.5 Simple Distillation
*Syllabus 12.4.1(d) (Core)*

Simple distillation is a technique for separating **liquids from non-volatile solids** or **two liquids with very different boiling points** (about $40^\circ\text{C}$ or more — a working rule, not a syllabus figure) based on **boiling point differences**. Its physical principles are as follows:

- **Heating phase**: The liquid absorbs thermal energy, molecular kinetic energy increases, and when the vapour pressure reaches the external atmospheric pressure, the liquid boils
- **Evaporation phase**: Liquid molecules gain sufficient kinetic energy to overcome intermolecular attractive forces, escaping from the liquid surface into the vapour phase
- **Condensation phase**: The vapour molecules encounter the cold inner wall of the condenser, lose kinetic energy, and intermolecular forces pull them back into the liquid state
- **Collection phase**: The pure condensate (distillate) flows into the receiver

**Principles of Key Distillation Apparatus Components**:

- **Distillation flask**: Filled to no more than 2/3 of its capacity, with **boiling chips** added. The porous structure of boiling chips provides **nucleation sites for vaporisation**, enabling uniform bubble formation and preventing **bumping** — a phenomenon where local superheating causes sudden, violent liquid ejection
- **Thermometer**: The bulb should be positioned **slightly below** the sidearm of the distillation flask, so that it measures the **temperature of the vapour** rather than the temperature of the liquid. During distillation, the thermometer reading indicates the boiling point of the distillate
- **Liebig Condenser**: The **bottom-in, top-out** design of the cooling water ensures the condenser jacket is always filled with cold water, maximising heat exchange efficiency. The cooling water enters from the lower end and exits from the upper end, creating a **counter-current flow** opposite to the direction of vapour flow, maximising heat transfer efficiency

### 12.4.6 Fractional Distillation
*Syllabus 12.4.1(e) (Core)*

Fractional distillation is a technique for separating **mixtures of two or more liquids with similar boiling points**. The key component that elevates it above simple distillation is the **fractionating column**.

**Physical Principle of the Fractionating Column**:
The fractionating column is packed with glass beads, glass rings, or stainless steel packing, providing a large surface area. As the mixed vapour rises, it encounters the cooler packing surface and undergoes **partial condensation** — the higher-boiling component condenses preferentially into liquid; as the condensate flows downward along the packing, it is **partially re-vaporised** by the rising hot vapour — the lower-boiling component vaporises preferentially. This **condensation-vaporisation cycle** repeats at each layer of packing, effectively performing multiple simple distillations in succession.

**Temperature Gradient**:
A **temperature gradient** exists from bottom to top of the fractionating column — the bottom is hottest (close to the boiling point of the liquid in the distillation flask), and the top is coolest (close to the condensation temperature of the distillate). This gradient is particularly crucial when the boiling points of the components in the mixture are close together. During fractional distillation, the thermometer reading gradually rises as the lower-boiling component is progressively distilled off.

### 12.4.7 Determination of Purity
*Syllabus 12.4.3 (Core)*

**Melting Point** and **Boiling Point** are the most fundamental physical constants of a substance and are core indicators for judging purity.

**Principle of Melting Point Determination**:
Pure substances have a very narrow melting range (typically $\leq 1^\circ\text{C}$), meaning the temperature difference between the onset and completion of melting is extremely small. If impurities are present, the melting point **decreases** (melting point depression), and the **melting range broadens** (a larger temperature difference between the start and end of melting).

**Principle of Boiling Point Determination**:
A pure substance has a fixed boiling point at constant pressure. When a **non-volatile** impurity is present, the boiling point typically **increases** (boiling point elevation), because the impurity lowers the vapour pressure of the solvent.

At standard atmospheric pressure, pure water boils at $100^\circ\text{C}$. If the measured value deviates from this, it indicates the presence of impurities. Notably, if the impurity is volatile, the boiling point of the mixture may be lower than that of the pure substance; if the impurity is non-volatile, the boiling point will be higher.

---

## 12.5 Identification of Ions and Gases

**Record two stages separately.** For a solution known to contain Cr³⁺ and Br⁻, add aqueous NaOH dropwise to the first portion and record a green precipitate. On adding excess, it dissolves to give a green solution. Acidify another portion with dilute nitric acid and add aqueous silver nitrate to get a cream (pale yellow) precipitate. Give the colour and physical change when asked for observations, and name the ion when asked for the inference. See 0620/61 May–June 2024 Q3(a–b).

### 12.5.1 The Chemical Logic of Qualitative Analysis
*Syllabus No separate clause: background understanding*

The purpose of qualitative analysis is to determine **which** ions or molecules are present in a sample, not their quantities. Its methodological foundation is **characteristic chemical reactions** — each ion (or gas), when reacted with a specific reagent, produces a product with **unique observable features**. These features can be: **the colour of a precipitate**, **the release of a gas**, **a colour change**, or **a flame colour**.

A well-designed qualitative analysis scheme typically employs **logical elimination** — first using group reagents to classify ions into broad categories, then within each category using specific reagents to confirm each ion individually. This systematic analytical strategy follows the classical qualitative analysis scheme.

**Exam technique: the qualitative analysis notes table**:
Paper 6 (Alternative to Practical) **provides qualitative analysis notes** with the paper, listing the tests, reagents, and expected observations for all cations, anions, and gases. This means:
- Use the supplied table for the tests listed there in Paper 6. Learn the Core tests for Papers 2 and 4, and practise applying the table to observations in Paper 6
- But you must be able to **read and apply the table**: questions give "reagent + observation" and ask you to deduce the ion, or give "unknown + observation" and ask you to design the next test
- The answer format is a fixed three-step structure: **add reagent → observation → conclusion**. Observations must be specific (colour, gas evolved, solubility of precipitate) — never write just "a reaction occurred"

### 12.5.2 Chemical Principles of Anion Identification
*Syllabus 12.5.1(a)–(e) (Core); solubility of silver halides in ammonia etc. is extension / optional*

#### Carbonate ($\text{CO}_3^{2-}$)

**Principle**: Carbonates react with strong acids (such as $\text{HCl}$) to produce carbon dioxide gas. The essence of this reaction is **protonation** — $\text{H}^+$ from the acid combines with oxygen atoms in the carbonate ion, disrupting the stable structure of $\text{CO}_3^{2-}$:

$$\text{CO}_3^{2-}(aq) + 2\text{H}^+(aq) \rightarrow \text{H}_2\text{CO}_3(aq) \rightarrow \text{H}_2\text{O}(l) + \text{CO}_2(g)$$

Carbonic acid ($\text{H}_2\text{CO}_3$) is extremely unstable and rapidly decomposes into water and carbon dioxide at room temperature. The $\text{CO}_2$ gas produced is passed through **limewater** (a saturated aqueous solution of $\text{Ca(OH)}_2$) :

$$\text{CO}_2(g) + \text{Ca(OH)}_2(aq) \rightarrow \text{CaCO}_3(s) + \text{H}_2\text{O}(l)$$

The $\text{CaCO}_3$ formed is a white insoluble precipitate, causing the limewater to **turn cloudy**. If excess $\text{CO}_2$ is passed through, the cloudiness clears again:

$$\text{CaCO}_3(s) + \text{H}_2\text{O}(l) + \text{CO}_2(g) \rightarrow \text{Ca}^{2+}(aq) + 2\text{HCO}_3^-(aq)$$

This is because calcium carbonate is converted into soluble **calcium hydrogencarbonate**. Note that this is a **special case**, not a general rule: an acid salt is not always more soluble than the normal salt (e.g. $\text{NaHCO}_3$ is far less soluble than $\text{Na}_2\text{CO}_3$).

#### Halide Ions ($\text{Cl}^-$, $\text{Br}^-$, $\text{I}^-$)

**Principle**: Silver ions ($\text{Ag}^+$) combine with halide ions to form **insoluble silver halide precipitates**:

$$\text{Ag}^+(aq) + \text{X}^-(aq) \rightarrow \text{AgX}(s)$$

Where $\text{X} = \text{Cl}, \text{Br}, \text{I}$.

The three silver halides differ in **colour and solubility**, enabling differentiation:

- $\text{AgCl}$: **White** precipitate, soluble in dilute ammonia
- $\text{AgBr}$: **Cream** (pale yellow) precipitate, partially soluble in concentrated ammonia
- $\text{AgI}$: **Yellow** precipitate, insoluble in ammonia

The solubility of the silver halides in ammonia is extension / optional content; the syllabus requires only the precipitate colours.

**Why acidify with dilute $\text{HNO}_3$?** (The $\text{PO}_4^{3-}$ interference and $\text{Ag}_2\text{CO}_3$ decomposition below are extension / optional content.)
The purpose of adding dilute nitric acid is to **eliminate interfering ions**. Many non-halide anions (such as $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$) also react with $\text{Ag}^+$ to form precipitates (e.g., $\text{Ag}_2\text{CO}_3$ is a white precipitate), but these precipitates decompose under acidic conditions ($\text{Ag}_2\text{CO}_3 + 2\text{H}^+ \rightarrow 2\text{Ag}^+ + \text{H}_2\text{O} + \text{CO}_2$), thereby eliminating interference. $\text{AgCl}$, $\text{AgBr}$, and $\text{AgI}$ do not dissolve in dilute nitric acid.

#### Nitrate ($\text{NO}_3^-$)

**Principle**: In strongly alkaline conditions (add aqueous sodium hydroxide), **aluminium foil** is added and the mixture is **warmed carefully**; nitrate is **reduced** to ammonia gas by the active metal aluminium:

$$3\text{NO}_3^-(aq) + 8\text{Al}(s) + 5\text{OH}^-(aq) + 18\text{H}_2\text{O}(l) \rightarrow 3\text{NH}_3(g) + 8[\text{Al}(\text{OH})_4]^-(aq)$$

This reaction utilises the **strong reducing power of aluminium** — aluminium dissolves in alkaline solution to form $[\text{Al(OH)}_4]^-$, simultaneously releasing electrons. These electrons reduce $\text{N(V)}$ in $\text{NO}_3^-$ to $\text{N(-III)}$ (i.e., $\text{NH}_3$). The ammonia gas produced (released on warming) is tested with damp red litmus paper, which turns blue (alkaline).

#### Sulfate ($\text{SO}_4^{2-}$)

**Principle**: Barium ions ($\text{Ba}^{2+}$) combine with sulfate ions to form an **insoluble barium sulfate precipitate**:

$$\text{Ba}^{2+}(aq) + \text{SO}_4^{2-}(aq) \rightarrow \text{BaSO}_4(s)$$

$\text{BaSO}_4$ is an extremely insoluble white precipitate, completely insoluble even under acidic conditions. This is its key difference from $\text{BaCO}_3$ or $\text{BaSO}_3$ — while the latter two are also white precipitates, they dissolve in dilute nitric acid.

The two purposes of acidifying with dilute $\text{HNO}_3$:
1. To eliminate interference from $\text{CO}_3^{2-}$, $\text{SO}_3^{2-}$, $\text{PO}_4^{3-}$ and other ions (their precipitates with $\text{Ba}^{2+}$ are acid-soluble)
2. To provide an acidic environment that prevents the formation of $\text{BaCO}_3$ precipitate

#### Sulfite ($\text{SO}_3^{2-}$)

**Principle**: Sulfite ions have **reducing properties**; in acidic conditions (**acidified aqueous potassium manganate(VII)**, usually acidified with dilute sulfuric acid — not hydrochloric acid, since Cl⁻ is also oxidised by manganate(VII) and would interfere), they reduce manganate(VII) ions ($\text{MnO}_4^-$) to $\text{Mn}^{2+}$:

$$\text{5SO}_3^{2-}(aq) + 2\text{MnO}_4^-(aq) + 6\text{H}^+(aq) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 3\text{H}_2\text{O}(l)$$

$\text{MnO}_4^-$ is deep purple in colour, while $\text{Mn}^{2+}$ is nearly colourless. Therefore, the observed phenomenon is **acidified potassium manganate(VII) solution changing from purple to colourless**. The essence of this reaction is that **$\text{S(IV)}$ is oxidised to $\text{S(VI)}$** while **$\text{Mn(VII)}$ is reduced to $\text{Mn(II)}$** — a classic **redox reaction**.

### 12.5.3 Chemical Principles of Cation Identification
*Syllabus 12.5.2(a)–(h) (Core)*

#### Sodium Hydroxide and Ammonia Precipitation Methods

The core principle of using $\text{NaOH}$ or $\text{NH}_3$ solutions to identify cations is: most transition metal cations and certain main group cations react with $\text{OH}^-$ to form **insoluble hydroxide precipitates**, which have **characteristic colours**. Some amphoteric hydroxides can re-dissolve in excess $\text{OH}^-$.

**Characteristic Reactions of Each Cation**:

**$\text{Al}^{3+}$ (Aluminium ions)** :
Reacts with a small amount of $\text{NaOH}$ to form a **white gelatinous** $\text{Al(OH)}_3$ precipitate:

$$\text{Al}^{3+}(aq) + 3\text{OH}^-(aq) \rightarrow \text{Al(OH)}_3(s)$$

$\text{Al(OH)}_3$ is a classic **amphoteric hydroxide**. It dissolves in excess $\text{NaOH}$ to form tetrahydroxoaluminate ions:

$$\text{Al(OH)}_3(s) + \text{OH}^-(aq) \rightarrow [\text{Al(OH)}_4]^-(aq) \quad (\text{colourless solution})$$

This property arises from the high charge-to-radius ratio of $\text{Al}^{3+}$, enabling it to act either as an acid (donating $\text{H}^+$) or as a base (accepting $\text{H}^+$).

Reaction with ammonia: $\text{Al(OH)}_3$ does **not** dissolve in excess ammonia — this property can be used to distinguish it from $\text{Zn}^{2+}$.

**$\text{NH}_4^+$ (Ammonium ions)** :
Reacts with $\text{OH}^-$ to release ammonia gas:

$$\text{NH}_4^+(aq) + \text{OH}^-(aq) \rightarrow \text{NH}_3(g) + \text{H}_2\text{O}(l)$$

To test for NH₄⁺, add aqueous sodium hydroxide and warm gently; NH₃ is given off and turns damp red litmus paper blue. Aqueous ammonia itself would also turn the paper blue, so ammonia solution is not the test reagent; for NH₄⁺ with aqueous ammonia, record "—" (no precipitate, no ammonia released).

**$\text{Ca}^{2+}$ (Calcium ions)** :
Reacts with $\text{OH}^-$ to form a white $\text{Ca(OH)}_2$ precipitate. $\text{Ca(OH)}_2$ is classified as "slightly soluble" ($0.16\,\text{g}/100\,\text{g}\,\text{H}_2\text{O}$ at $20^\circ\text{C}$). Therefore, higher concentrations may be required to observe a clear white precipitate; the white precipitate is **insoluble in excess NaOH**; with aqueous ammonia **no precipitate (or only a very slight white precipitate: no ppt. or very slight white ppt.) is seen**.

**$\text{Cr}^{3+}$ (Chromium(III) ions)** :
Reacts with $\text{OH}^-$ to form a **grey-green** $\text{Cr(OH)}_3$ precipitate. $\text{Cr(OH)}_3$ is also amphoteric, dissolving in excess $\text{NaOH}$ to form a green solution of $[\text{Cr(OH)}_4]^-$ (or $\text{CrO}_2^-$):

$$\text{Cr(OH)}_3(s) + \text{OH}^-(aq) \rightarrow [\text{Cr(OH)}_4]^-(aq)$$

In excess ammonia, $\text{Cr(OH)}_3$ does **not** dissolve; the reliable distinction from $\text{Al}^{3+}$ and $\text{Zn}^{2+}$ is made on the behaviour in excess $\text{NaOH}$, in which $\text{Cr(OH)}_3$ gives a green solution.

**$\text{Cu}^{2+}$ (Copper(II) ions)** :
Reacts with a small amount of $\text{OH}^-$ to form a **light blue** (often simply called blue) $\text{Cu(OH)}_2$ precipitate; it is **insoluble in excess NaOH**:

$$\text{Cu}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Cu(OH)}_2(s)$$

$\text{Cu(OH)}_2$ is a light-blue gelatinous precipitate. Upon heating, it decomposes to black $\text{CuO}$:

$$\text{Cu(OH)}_2(s) \xrightarrow{\Delta} \text{CuO}(s) + \text{H}_2\text{O}(g)$$

Reaction with excess ammonia: $\text{Cu(OH)}_2$ dissolves to form the deep blue $[\text{Cu(NH}_3)_4]^{2+}$ complex:

$$\text{Cu(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Cu(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$

The deep blue colour of this complex is a characteristic identifier, originating from **d-d electronic transitions** caused by **ligand field splitting**.

**$\text{Fe}^{2+}$ (Iron(II) ions)** :
Reacts with a small amount of $\text{OH}^-$ to form a **green** (often described as dull green) $\text{Fe(OH)}_2$ precipitate; it is **insoluble in excess NaOH**:

$$\text{Fe}^{2+}(aq) + 2\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_2(s)$$

With aqueous ammonia the same **green** (dull green) $\text{Fe(OH)}_2$ precipitate forms, and it is **insoluble in excess** ammonia. $\text{Fe(OH)}_2$ is unstable in air and is rapidly oxidised by oxygen to reddish-brown $\text{Fe(OH)}_3$:

$$4\text{Fe(OH)}_2(s) + \text{O}_2(g) + 2\text{H}_2\text{O}(l) \rightarrow 4\text{Fe(OH)}_3(s)$$

This oxidation process demonstrates the **reducing nature of $\text{Fe}^{2+}$** — $\text{Fe(II)}$ spontaneously oxidises to $\text{Fe(III)}$ in the presence of air.

**$\text{Fe}^{3+}$ (Iron(III) ions)** :
Reacts with $\text{OH}^-$ to form a **reddish-brown** $\text{Fe(OH)}_3$ precipitate:

$$\text{Fe}^{3+}(aq) + 3\text{OH}^-(aq) \rightarrow \text{Fe(OH)}_3(s)$$

With aqueous ammonia the same **reddish-brown** $\text{Fe(OH)}_3$ precipitate forms. $\text{Fe(OH)}_3$ does **not** react with excess $\text{NaOH}$ or $\text{NH}_3$ (it is not amphoteric), which distinguishes it from $\text{Al}^{3+}$ and $\text{Cr}^{3+}$. Reddish-brown is a strongly characteristic colour of $\text{Fe(III)}$.

**$\text{Zn}^{2+}$ (Zinc ions)** :
Reacts with $\text{OH}^-$ to form a **white** $\text{Zn(OH)}_2$ precipitate. $\text{Zn(OH)}_2$ is an amphoteric hydroxide, dissolving in excess $\text{NaOH}$:

$$\text{Zn(OH)}_2(s) + 2\text{OH}^-(aq) \rightarrow [\text{Zn(OH)}_4]^{2-}(aq)$$

It also dissolves in excess ammonia, forming $[\text{Zn(NH}_3)_4]^{2+}$:

$$\text{Zn(OH)}_2(s) + 4\text{NH}_3(aq) \rightarrow [\text{Zn(NH}_3)_4]^{2+}(aq) + 2\text{OH}^-(aq)$$

Both $\text{Zn}^{2+}$ and $\text{Al}^{3+}$ dissolve in excess $\text{NaOH}$, but $\text{Zn}^{2+}$ dissolves in excess ammonia while $\text{Al}^{3+}$ does not — this is the key distinction between them.

**Compare the order of addition.** Adding a little aqueous ammonia to Zn²⁺ solution forms a white Zn(OH)₂ precipitate. Adding excess ammonia dissolves it. If a small amount of Zn²⁺ is added to a solution already containing excess ammonia, no precipitate may be visible. For Cr³⁺ with aqueous ammonia, “a grey-green precipitate of chromium(III) hydroxide” gives both the colour and the compound name.

### 12.5.4 Flame Tests — Observations and Interpretation
*Syllabus 12.5.4(a)–(e) (Core)*

**Procedure**: dip a **platinum or nichrome wire** in **concentrated hydrochloric acid**, heat it in the flame until the flame is colourless (this cleans the wire), then dip the wire in the sample (or its solution), hold it in the non-luminous flame and record the flame colour.

The flame colours that must be recognised:

| Metal Ion | Flame Colour |
|-----------|-------------|
| $\text{Li}^+$ | **Red** (crimson) |
| $\text{Na}^+$ | **Yellow** |
| K⁺ | **Lilac** |
| $\text{Ca}^{2+}$ | **Orange-red** |
| $\text{Ba}^{2+}$ | **Light green** |
| $\text{Cu}^{2+}$ | **Blue-green** *(extension / optional)* |

> **Cu²⁺ blue-green is extension / optional.** Syllabus 12.5.4(a)–(e) lists only Li⁺, Na⁺, K⁺, Ca²⁺ and Ba²⁺; the Cu²⁺ flame colour is not required — know it as a same-group comparison.

**Optional aid** — Cobalt glass can reduce interference from the yellow sodium flame when observing potassium.

### 12.5.5 Chemical Principles of Gas Identification
*Syllabus 12.5.3(a)–(f) (Core)*

#### Ammonia ($\text{NH}_3$)

Ammonia is an **alkaline gas**. When exposed to **damp red litmus paper**, the ammonia dissolves in the moisture on the paper to form $\text{OH}^-$ ions:

$$\text{NH}_3(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{NH}_4^+(aq) + \text{OH}^-(aq)$$

The $\text{OH}^-$ ions change the litmus paper from red to blue. The equilibrium constant for this reaction is $K_b = 1.8 \times 10^{-5}$ ($25^\circ\text{C}$), indicating that ammonia solution is a **weak base**, but still sufficient to change the indicator's colour. The paper must be kept **damp** because dry $\text{NH}_3$ molecules cannot produce $\text{OH}^-$ ions nor effectively interact with the litmus molecules.

#### Carbon Dioxide ($\text{CO}_2$)

The reaction when carbon dioxide is passed through limewater ($\text{Ca(OH)}_2$ saturated solution) has been discussed in detail in the anion identification section. The core principle here is the **reversibility of precipitate formation and dissolution** — this is unique to $\text{CO}_2$; the test for oxygen produces no precipitate, and the test for hydrogen does not cause limewater to turn cloudy and then clear again.

#### Chlorine ($\text{Cl}_2$)

Chlorine has **oxidising** and **acidic** properties. When damp litmus paper is exposed to chlorine gas:
1. Chlorine dissolves in water to form hydrochloric acid and hypochlorous acid:

$$\text{Cl}_2(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{HCl}(aq) + \text{HOCl}(aq)$$

2. The acidity of $\text{HCl}$ causes the litmus paper to **turn red** first
3. $\text{HOCl}$ (hypochlorous acid) is a strong oxidising agent that **bleaches** the litmus pigment, turning the paper white

This "red first, then white" sequential phenomenon is the **characteristic reaction of chlorine**. $\text{SO}_2$ can also turn damp litmus red and has bleaching properties, but it acts more slowly and less completely than $\text{Cl}_2$; to distinguish them, $\text{Cl}_2$ turns damp litmus red then white, whereas $\text{SO}_2$ turns acidified potassium manganate(VII) solution from purple to colourless (the SO₂ test in Section 12.5.5).

#### Hydrogen ($\text{H}_2$)

Hydrogen is **combustible**. When a **lighted splint** is inserted into hydrogen (or brought near a source of hydrogen), the hydrogen reacts with oxygen in the air:

$$2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(g)$$

The reaction rate is extremely fast, releasing a large amount of heat. The gas volume expands sharply, producing a **sharp squeaky pop sound**. The essence of this sound is a **chemical reaction wave** — the flame front propagates rapidly through the mixed gases, causing a sudden local pressure increase that generates sound waves.

#### Oxygen ($\text{O}_2$)

Oxygen supports **combustion**. When a **glowing splint** is inserted into oxygen, the oxygen acts as a combustion supporter, accelerating the burning of the splint:

$$\text{C}(s) + \text{O}_2(g) \rightarrow \text{CO}_2(g)$$

The oxygen concentration in pure oxygen (100%) is far higher than that in air (approximately 21%). Therefore, the rate of combustion increases dramatically, manifested as the splint **relighting** (re-igniting with a flame). Using a glowing rather than a flaming splint ensures that the splint does not burn out prematurely, making the phenomenon more distinct.

This reaction illustrates the **effect of concentration on reaction rate** — according to collision theory, when the oxygen concentration is about five times that in air (100% against about 21%), the effective collision frequency between $\text{C}$ and $\text{O}_2$ also increases correspondingly, significantly enhancing the reaction rate.

#### Sulfur Dioxide ($\text{SO}_2$)

Sulfur dioxide possesses **reducing properties** (similar to sulfite ions). When passed through **acidified potassium manganate(VII) solution**:

$$\text{5SO}_2(g) + 2\text{MnO}_4^-(aq) + 2\text{H}_2\text{O}(l) \rightarrow 5\text{SO}_4^{2-}(aq) + 2\text{Mn}^{2+}(aq) + 4\text{H}^+(aq)$$

$\text{MnO}_4^-$ (purple) is reduced by $\text{SO}_2$ to nearly colourless $\text{Mn}^{2+}$, so the solution **changes from purple to colourless**. This reaction is identical to the identification of sulfite ions, reflecting the reducing nature of $\text{SO}_2$.

---

### 12.5.6 The Systematic Logic of Qualitative Analysis
*Syllabus No separate clause: background understanding*

Qualitative analysis is not a collection of isolated tests, but an entire system of **logical judgement**. When designing an identification scheme, the following principles must be followed:

**Use fresh portions.** Previous reagents can introduce ions or change the sample. Split it before testing for carbonate, sulfate and halides. Use dilute nitric acid before adding aqueous barium nitrate for sulfate or aqueous silver nitrate for halides.

**The Principle of Control Experiments**: Any observed phenomenon should be verified through **blank controls** and **known reference standards** to eliminate the possibility of false positives or false negatives caused by reagent contamination or operational errors.

**The Principle of Concentration Sensitivity**: Certain reactions require sufficiently high ion concentrations to produce observable phenomena. For example, the precipitation of $\text{Ca}^{2+}$ with $\text{OH}^-$ may not be observable in dilute solutions due to the slight solubility of $\text{Ca(OH)}_2$. In such cases, confirmation should be sought by **concentrating** the sample.

**The Trade-off between Specificity and Sensitivity**: An ideal identification reaction should possess both **high specificity** (only the target ion produces the phenomenon) and **high sensitivity** (detectable even in trace amounts). In practice, multiple mutually corroborating reactions are often required.

---

> **Concluding Remarks**: Topic 12 (Experimental Techniques and Chemical Analysis) is the most practically oriented section of the entire IGCSE Chemistry syllabus and the one most closely connected to everyday laboratory chemistry. From the most fundamental principles of measurement, through precise titration analysis, to systematic ion identification schemes, every technique is underpinned by profound physicochemical principles — **partition equilibrium** (the essence of $R_f$ values), **precipitation-dissolution equilibrium** (the basis of ion identification), **acid-base proton transfer** (the soul of titration and indicators), and **atomic energy level transitions** (the physical origin of flame tests). Understanding the internal logic of these principles is far more important than rote memorisation of operational procedures — it equips you, when faced with any unknown sample, to design a reliable identification scheme starting from first principles.

**Answer from the evidence.** Use a fresh portion for each test. A lilac flame is evidence of K⁺. If added MgCO₃ releases a gas that turns limewater milky, the original solution is acidic; the carbonate came from the reagent. A white precipitate after acidifying with dilute nitric acid and adding Ba(NO₃)₂(aq) supports the presence of SO₄²⁻. The net ionic equation is Ba²⁺(aq) + SO₄²⁻(aq) → BaSO₄(s).

## Paper 2 / Paper 4 Question Types

> Derived from the 0620 (2026–2028) learning outcomes — a map of question **types**, not real questions.

| Paper 2 (MCQ) | Paper 4 (structured) |
| --- | --- |
| Apparatus identification/selection: the current P2 bank covers burette, pipette and measuring cylinder; no direct naming question yet for stopwatch, thermometer, balance or gas syringe (gas syringe appears only in a gas-volume calculation context) | Name apparatus; suggest advantages and disadvantages of experimental methods and apparatus (from the syllabus; no direct question yet in the current 17-paper P4 bank) |
| Choose a separation method | Suggest/name a technique for a given mixture (the current P4 bank only has "name the process" recall questions on distillation/fractional distillation); describe and explain solvent, filtration, crystallisation, simple and fractional distillation (from the syllabus; no direct "describe and explain" question yet in the current P4 bank) |
| Interpret a chromatogram | Chromatography of coloured and colourless substances (locating agent); calculate $R_f$ |
| Purity | Assess purity using melting point and boiling point information (from the syllabus; no direct question yet in the current P4 bank) |
| Titration step and apparatus; end-point | Describe a titration (burette, pipette, indicator, end-point) |
| Gas tests (the current P2 bank has only one indirect NH₃ question; no direct splint/limewater test question yet) | Tests for NH₃, CO₂, Cl₂, H₂, O₂ and SO₂ |
| Anion tests | Direct questions: sulfate (white precipitate with Ba(NO₃)₂) and SO₂ test (acidified KMnO₄ purple → colourless); carbonate, Cl⁻/Br⁻/I⁻, nitrate (Al foil + NaOH) and sulfite are from the syllabus with no direct question yet in the current P4 bank |
| Cation tests | Direct P4 questions in the current bank involve Cr³⁺, Zn²⁺ and Fe²⁺; tests with NaOH and NH₃(aq) for Al³⁺, NH₄⁺, Ca²⁺, Cr³⁺, Cu²⁺, Fe²⁺, Fe³⁺ and Zn²⁺ are from the syllabus (no direct question yet for the other ions) |
| Flame tests | Direct P4 questions in the current bank involve K⁺ (lilac) and Na⁺ (yellow); flame tests for Li⁺, Na⁺, K⁺, Ca²⁺ and Ba²⁺ are from the syllabus (Syllabus 12.5.4(a)–(e)); no direct question yet for Li⁺, Ca²⁺ or Ba²⁺; Cu²⁺ (blue-green) is extension / optional |
| — | Titration calculation from titre volumes and concentrations |

> Note: "no direct question yet" is based on a search of the 25 past papers held in this repository (six P2 papers, seventeen P4 papers, etc.) and is only a lower bound — zero hits does not mean a topic is never examined. Items marked "from the syllabus" are still syllabus requirements and must be learned.

---


---

## Appendix: Comprehensive Experimental Guide

### A. Common Glassware in School Chemistry and Their Uses

| Apparatus | Description | Main uses | Usage points |
|---------|---------|---------|---------|
| Test tube | Long thin glass tube | Reaction vessel for small amounts of reagents | Liquid not more than 1/3 full; when heating, never point the mouth at anyone |
| Beaker | Cylindrical, with spout | Dissolving, mixing, heating larger amounts of liquid | Use a gauze mat when heating; when stirring, the glass rod must not strike the walls |
| Conical flask | Conical, flat bottom | Titration reaction vessel, mixing by swirling | Can be heated (on a gauze mat); dedicated titration vessel |
| Round-bottom flask | Spherical, round bottom | Reflux, distillation | Heat on a gauze mat or water bath; never over a naked flame directly |
| Measuring cylinder | Cylindrical measuring vessel | Measuring liquid volumes | Must not be heated; read with the eye level with the bottom of the meniscus |
| Burette | Long, with a stopcock | Accurate addition of measured volumes (precision 0.05 cm³) | Rinse before use; expel air bubbles; record readings to 0.05 cm³ |
| Pipette | Long, bulb in the middle | Accurate measurement of a fixed volume of liquid | Fill with a pipette filler; never blow out the last drop |
| Volumetric flask | Pear-shaped, narrow neck | Preparing solutions of exact concentration | When making up to the mark, the eye must be level with the graduation line; mix well after making up |
| Funnel | Conical | Filtration, transferring liquids | When filtering: paper flush to the funnel, liquid below the paper rim, stem against the beaker wall |
| Separating funnel | Pear-shaped, with stopcock | Separating two immiscible liquids | Check the stopcock before use; run off the lower layer through the tap |
| Evaporating dish | Flat, shallow porcelain | Evaporating and concentrating solutions | Stir with a glass rod while heating to prevent splashing; stop heating when nearly dry |
| Crucible | Small cup-shaped porcelain | Heating solids to high temperatures | Use with a pipeclay triangle; handle with crucible tongs |
| Condenser | Double-walled glass tube | Cooling vapour during distillation | Cooling water enters at the bottom and leaves at the top (counter-current) |
| Drying tube | Tubular, containing desiccant | Drying gases | Desiccant granules should be of suitable size; gas flow should not be too fast |
| Watch glass | Round, convex glass | Covering vessels, weighing small amounts of solid | Must not be heated |

### B. Laboratory Safety Rules (High-Frequency Exam Points)

| Safety matter | Specific requirement | Chemical principle/reason |
|---------|---------|-------------|
| Heating a test tube | Point the mouth **away from people**; preheat before concentrating the heat | A liquid may bump and squirt out, injuring people |
| Using a spirit burner | Extinguish with the **cap**, never blow it out | Blowing may drive the flame into the burner and cause an explosion |
| Flammable liquids | Keep away from naked flames; heat in a water bath | Vapours of ethanol, diethyl ether, etc. ignite on contact with flame |
| Concentrated acid/alkali | When diluting concentrated acid, **add acid to water** (slowly, with stirring) | Large amounts of heat are released; "acid into water" prevents local overheating and boiling over |
| Toxic gases | Work in a fume cupboard | $\text{Cl}_2$, $\text{SO}_2$, $\text{H}_2\text{S}$, CO, $\text{Br}_2$ are all toxic |
| Chemical labelling | All reagent bottles must be labelled with name and concentration | Prevents accidents from misuse |
| Flammable gases | Test for purity before use | $\text{H}_2$, $\text{CH}_4$ etc. form explosive mixtures with air |
| Heavy metal salts | Avoid direct contact; wash hands afterwards | $\text{Pb}^{2+}$, $\text{Hg}^{2+}$, $\text{Cd}^{2+}$ etc. are toxic |
| Waste liquid disposal | Never pour down the sink; collect for separate disposal | Corrodes pipes, pollutes the environment, may cause dangerous reactions |

### C. Presenting Experimental Results — Significant Figures and Errors

**Significant figures**:

In chemical experimental data, significant figures reflect the **precision** of a measurement. Rules include:

- All **non-zero digits** are significant (1234 → 4 s.f.)
- **Zeros between digits** are significant (1002 → 4 s.f.)
- **Trailing zeros after a decimal point** are significant (1.200 → 4 s.f.)
- **Leading zeros** are not counted (0.0012 → 2 s.f.)
- **Scientific notation** makes significant figures explicit ($1.20 \times 10^3$ → 3 s.f.)

**Rules for significant figures in calculations**:
- **Addition/subtraction**: limited by the value with the fewest decimal places — $12.5 + 1.23 = 13.7$
- **Multiplication/division**: limited by the value with the fewest significant figures — $12.5 \times 1.2 = 15$ (not 15.0)

**Accuracy and precision**:
- **Accuracy**: how close the measured value is to the true value — determined by **systematic error**
- **Precision**: how consistent repeated measurements are with each other — determined by **random error**

**Classification of errors**:

| Error type | Source | Characteristic | Remedy |
|---------|------|------|---------|
| **Systematic error** | Uncalibrated apparatus, flawed method | One-directional deviation (always too high or too low) | Calibrate apparatus, improve the method |
| **Random error** | Operator judgement fluctuations, slight environmental changes | Magnitude and direction unpredictable | Repeat and take the mean |

### D. Standard Answer Templates for Common Exam Questions

**Q: Why must a measuring cylinder not be rinsed with the liquid to be measured?**
A: *The measuring cylinder is designed as "measure-in" — the scale already allows for liquid remaining on the walls. Rinsing makes the liquid adhering to the walls exceed the design amount, so the volume measured is too large.*

**Q: Why must a burette be rinsed with the solution to be used before a titration?**
A: *Without rinsing, the water remaining on the walls would dilute the titrant, so more titrant is used and the calculated concentration comes out too high.*

**Q: Why must the liquid level be kept below the rim of the filter paper during filtration?**
A: *If the liquid rises above the filter paper rim, it can flow directly down the gap between the paper and the funnel (bypassing the filter paper), making the filtrate cloudy.*

**Q: Why must the water not be evaporated completely during evaporation crystallisation?**
A: *Once most of the water has evaporated, the residual water can be driven off by the remaining heat. If heating continues until completely dry, crystals may splatter from overheating, and impurities may also crystallise out.*

**Q: Why must a volumetric flask not be heated directly when making up a solution?**
A: *The volumetric flask is a precision measuring vessel; heating causes the glass to expand and deform, making its volume inaccurate. If the solute needs heating to dissolve, dissolve it first in a beaker, cool to room temperature, then transfer to the volumetric flask.*

### E. Preparation and Collection of Gases (extension / optional)

**E.1 Choosing a gas-generation apparatus**

In school chemistry, gases are usually prepared with a **Kipp's apparatus** or a **simple gas-generation set** (conical flask + separating funnel + delivery tube + rubber stopper).

| Reaction state | Example | Generation apparatus |
|---------|------|---------|
| Solid + liquid (no heating) | $\text{CaCO}_3 + \text{HCl} \rightarrow \text{CO}_2$ | Conical flask + separating funnel |
| Solid + liquid (may be heated) | $\text{MnO}_2 + \text{HCl} \rightarrow \text{Cl}_2$ | Round-bottom flask + separating funnel + burner |
| Solid + solid (heating) | $\text{KClO}_3 + \text{MnO}_2 \xrightarrow{\Delta} \text{O}_2$ | Test tube + burner (solid-heating apparatus) |
| Liquid + liquid (heating) | $\text{C}_2\text{H}_5\text{OH} + \text{H}_2\text{SO}_4 \xrightarrow{\Delta} \text{C}_2\text{H}_4$ | Round-bottom flask + burner + thermometer |

**E.2 Methods of collecting gases**

**Method 1: Collection over water**

Suitable for gases **sparingly soluble or insoluble in water**: $\text{O}_2$, $\text{H}_2$, CO, $\text{CH}_4$, NO (but NO is rapidly oxidised to $\text{NO}_2$ by $\text{O}_2$, so care is still needed).

**Apparatus**: a trough + a gas jar filled with water (covered with a glass plate and inverted into the water) → the delivery tube is placed under the mouth of the jar → gas entering the jar displaces the water.

**Judging when full**: when bubbles escape from the mouth of the jar, the gas has filled it. Slide a glass plate over the mouth under the water, then remove the jar and stand it upright (gas denser than air) or keep it inverted (gas less dense than air).

**Advantages**: the collected gas is **high purity** (free of air); the rate of bubbling shows the rate of gas production.

**Disadvantages**: the gas must be insoluble in water and not react with it; the gas is damp (contains water vapour).

**Method 2: Upward delivery**

Suitable for gases **denser than air**: $\text{CO}_2$, $\text{Cl}_2$, $\text{SO}_2$, HCl, $\text{O}_2$.

**Apparatus**: gas jar upright → delivery tube reaching the bottom (gas enters at the bottom and pushes the air out at the top).

**Tests for fullness**:
- $\text{CO}_2$: hold a burning splint at the mouth — **the splint is extinguished**
- $\text{O}_2$: hold a glowing splint at the mouth — **the splint relights**
- $\text{Cl}_2$: hold a damp starch-iodide paper at the mouth — **the paper turns blue**

**Advantages**: simple operation; the gas is dry.

**Disadvantages**: purity is lower than with over-water collection (air is not completely displaced); toxic gases such as $\text{Cl}_2$, $\text{SO}_2$, HCl must be handled in a fume cupboard with waste-gas treatment.

**Method 3: Downward delivery**

Suitable for gases **less dense than air**: $\text{H}_2$, $\text{NH}_3$, $\text{CH}_4$.

**Apparatus**: gas jar inverted → delivery tube reaching the bottom (gas enters at the bottom and pushes the air out downwards).

**Tests for fullness**:
- $\text{H}_2$: hold a lighted splint at the mouth — **a squeaky pop**
- $\text{NH}_3$: hold a damp red litmus paper at the mouth — **it turns blue**

**E.3 Quick reference: choice of collection method**

| Gas | Collection method | Test for fullness / identification |
|------|---------|---------|
| $\text{O}_2$ | Over water or upward delivery | Glowing splint relights |
| $\text{H}_2$ | Over water or downward delivery | Lighted splint: squeaky pop |
| $\text{CO}_2$ | Upward delivery | Limewater turns milky |
| $\text{NH}_3$ | Downward delivery | Damp red litmus turns blue |
| $\text{Cl}_2$ | Upward delivery | Starch-iodide paper turns blue |
| $\text{SO}_2$ | Upward delivery | Purple $\text{KMnO}_4$ decolourised |

The preparation and collection apparatus above is extension / optional: the Topic 12 syllabus clauses cover the identification tests for gases (Section 12.5.5) but do not list preparation reagents, equations or generation apparatus; use the tests and observations in Section 12.5.5 for identification.

### F. Detailed Procedure for Chromatography

**F.1 Principles of paper chromatography** (optional background)

**Chromatography** is a separation technique based on **partition equilibrium**. Its core principle: different substances have different partition coefficients between the **stationary phase** and the **mobile phase**, so they migrate at different rates during the flow, achieving separation.

In paper chromatography:
- **Stationary phase**: water molecules adsorbed on the cellulose of the filter paper
- **Mobile phase**: an organic solvent or water (the **developing solvent**)
- **Partition equilibrium**: the solute dissolves in the mobile phase and moves with it, continuously establishing partition equilibrium with the water fixed on the paper

**F.2 Detailed procedure for paper chromatography**

**Aim**: separate a mixture of coloured substances (e.g. inks, food colourings, plant pigments) and calculate the $R_f$ value of each component.

**Apparatus**: chromatography tank (or a large test tube + rubber stopper), chromatography paper (or ordinary filter paper), capillary tube, developing solvent, scissors, ruler, pencil

**Detailed procedure**:

| Step | Operation | Explanation |
|------|------|---------|
| 1 | Cut a strip of filter paper about 10 cm long and 6 cm wide | The width should allow it to fit in the tank/tube without touching the walls |
| 2 | Draw a light **baseline (start line)** in **pencil** about 1.5 cm from the bottom edge | Must be pencil — ink would dissolve in the developing solvent and interfere with the results |
| 3 | Spot the samples on the baseline with a **capillary tube**, spacing them about 1 cm apart | Each spot no more than 2–3 mm across; can be dried with a hairdryer and spotted repeatedly to increase concentration |
| 4 | Add developing solvent to the bottom of the tank (level below the baseline) | The solvent level must be **below the baseline**, otherwise the samples dissolve directly into the solvent |
| 5 | Suspend the paper in the tank (lower end dipping into the solvent) | The paper must not touch the tank walls; the solvent rises by capillary action |
| 6 | Cover the tank (seal it) and leave to stand | The solvent vapour saturates the air inside the tank |
| 7 | Remove the paper when the solvent has risen to about 1 cm from the top | Immediately mark the **solvent front** with a pencil |
| 8 | Dry the paper in a ventilated place | Allows the solvent to evaporate and fixes the spots |
| 9 | Circle the centre of each coloured spot in pencil and calculate the $R_f$ value | $R_f = \frac{\text{distance from spot centre to baseline}}{\text{distance from solvent front to baseline}}$ |

**F.3 Key operational principles**

**Why must the baseline be drawn in pencil?**
Ink and ballpoint pigments dissolve in the developing solvent, producing extra spots on the chromatogram that interfere with the analysis. Pencil carbon dissolves in no solvent and has no effect on the results.

**Why must the solvent level be below the baseline?**
If the sample spots are immersed directly in the solvent, the components dissolve and diffuse in the solvent rather than being separated by the chromatographic process, so the spots spread and blur and separation fails.

**Why must the tank be sealed?**
Sealing saturates the air inside the tank with solvent vapour, preventing the solvent from evaporating too quickly from the paper surface, which would make the solvent front uneven (the edges rise faster than the centre, giving a curved front).

**F.4 The meaning of the $R_f$ value and factors affecting it**

The $R_f$ value (retention factor) is a **characteristic value** of a substance under fixed conditions, used to **identify unknown substances**.

$$R_f = \frac{\text{distance travelled by substance}}{\text{distance travelled by solvent front}}$$

**Factors affecting the $R_f$ value** (note: the $R_f$ value is not absolute! Different conditions give different data):
- **Composition of the developing solvent** (different polarity/ratios give different $R_f$ values)
- **Temperature** (temperature affects the partition coefficient)
- **Type of filter paper** (different brands differ in water content and thickness)
- **pH** (for ionisable substances such as acid-base indicators, pH affects their charge state and hence their partitioning behaviour)

**F.5 Applications of chromatography**

- **Qualitative analysis**: compare the chromatogram of an unknown with that of a known standard; if the $R_f$ values match, they may be the same substance
- **Purity testing**: a pure substance gives only one spot; multiple spots indicate impurities
- **Separation and purification**: preparative chromatography can separate mixture components for further analysis
- **Food/pharmaceutical analysis**: detecting additives in food, impurities in medicines

**Example**: if the chromatogram of a mixture separates into three spots of different colours with $R_f$ values 0.25, 0.50 and 0.75, the mixture contains at least three different components.

---
