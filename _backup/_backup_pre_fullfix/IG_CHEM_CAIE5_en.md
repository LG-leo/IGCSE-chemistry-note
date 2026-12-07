# Topic 5: Chemical Energetics — Deep Extended Edition

---

## 5.1 The Nature of Energy and the Driving Force of Chemical Reactions

### 5.1.1 Chemical Energy: Potential Energy Hidden in Chemical Bonds

Every change in the universe involves the **transformation of energy**. The underlying driving force of chemical reactions is the natural tendency of a system to move toward its **lowest energy state** — just as water always flows from a higher place to a lower one. The energy involved in chemical reactions is primarily stored within **chemical bonds**, in the form of **chemical potential energy**.

To build the correct physical picture, we must understand:

> **Breaking bonds requires energy input** (overcoming electrostatic attraction between atoms);
> **Forming bonds releases energy** (electrostatic attraction does work, lowering potential energy).

This seemingly counterintuitive fact is the foundation for understanding all chemical energy changes.

### 5.1.2 The First Law of Thermodynamics in Chemistry

The First Law of Thermodynamics (Law of Conservation of Energy) states: **Energy can neither be created nor destroyed; it can only be converted from one form to another.**

For a chemical reaction system, defining:

- $U_{\text{reactants}}$ = internal energy of reactants
- $U_{\text{products}}$ = internal energy of products
- $q$ = heat absorbed or released by the system
- $w$ = work done on or by the system

We have:

$$\Delta U = U_{\text{products}} - U_{\text{reactants}} = q + w$$

In most constant-pressure chemical reactions, the system usually only does **pressure-volume work** ($P\Delta V$), and the core focus of chemical energetics is on **heat changes**. To address this, chemists introduced the concept of **enthalpy ($H$)** .

---

## 5.2 Enthalpy and Enthalpy Change

### 5.2.1 Definition and Physical Meaning of Enthalpy

**Enthalpy ($H$)** is a thermodynamic state function, defined as the internal energy of the system plus the product of the system's volume and the external pressure:

$$H = U + PV$$

Where:
- $H$ = enthalpy
- $U$ = internal energy
- $P$ = pressure
- $V$ = volume

The **absolute value** of enthalpy cannot be directly measured; what we care about is always the **change in enthalpy** — the **enthalpy change ($\Delta H$)** .

Under **constant pressure conditions** (the condition for the vast majority of chemical experiments), the heat absorbed or released by the system, $q_p$, equals its enthalpy change:

$$\Delta H = q_p$$

The importance of this relationship lies in: **by measuring temperature changes (i.e., heat changes), we can directly obtain the enthalpy change of a chemical reaction.**

### 5.2.2 Mathematical Expression and Sign Convention for Enthalpy Change

For a general chemical reaction:

$$\text{Reactants} \rightarrow \text{Products}$$

The enthalpy change is defined as:

$$\Delta H = H_{\text{products}} - H_{\text{reactants}}$$

The physical meaning of the sign:

$$\Delta H < 0 \quad (\text{enthalpy decreases}) \implies \text{System releases heat to surroundings} \implies \text{Exothermic reaction}$$

$$\Delta H > 0 \quad (\text{enthalpy increases}) \implies \text{System absorbs heat from surroundings} \implies \text{Endothermic reaction}$$

The sign convention requires emphasis on **physical intuition**:

| | Exothermic | Endothermic |
|--|-----------|-------------|
| $\Delta H$ sign | Negative ($-$) | Positive ($+$) |
| Energy flow | System → Surroundings | Surroundings → System |
| Surroundings temperature change | Increases | Decreases |
| Enthalpy relationship | $H_{\text{products}} < H_{\text{reactants}}$ | $H_{\text{products}} > H_{\text{reactants}}$ |

### 5.2.3 Standard Enthalpy Change and Standard State

To make meaningful comparisons between different experiments, chemists define the **standard state**:

- **Temperature**: Usually 298 K (25°C)
- **Pressure**: 100 kPa (1 bar)
- **Concentration**: 1 mol/dm³ for solutes in solution
- **Physical state**: The most stable physical state

Enthalpy change under standard conditions is denoted $\Delta H^{\ominus}$. Common standard enthalpy changes include:

- **Standard enthalpy of formation $\Delta_f H^{\ominus}$**: The enthalpy change when 1 mole of a compound is formed from its elements in their standard states
- **Standard enthalpy of combustion $\Delta_c H^{\ominus}$**: The enthalpy change when 1 mole of a substance is completely burned in excess oxygen
- **Standard enthalpy of neutralisation $\Delta_n H^{\ominus}$**: The enthalpy change when an acid and a base react to form 1 mole of water

---

## 5.3 Reaction Pathway Diagrams

### 5.3.1 Physical Meaning of the Reaction Coordinate

**Reaction pathway diagrams** (also called **energy profile diagrams**) are the core visualisation tools for understanding reaction energetics. The horizontal axis represents the **reaction coordinate**, showing the progress of the reaction from reactants to products; the vertical axis represents **enthalpy (or potential energy)**.

### 5.3.2 Energy Diagram for Exothermic Reactions

In the energy diagram for an exothermic reaction:

```
Enthalpy (H)
  ↑
  |    ┌──── Reactants
  |    │
  |    │      ↘        ──── Activated Complex (Transition State)
  |    │        ↘      │
  |    │          ↘    │  Eₐ (Activation Energy)
  |    │            ↘  │
  |    │              ↘│
  |    │                ───────── Products
  |    │                          │
  |    └──────────────────────────┘──→ Reaction Coordinate
  |                        ↓
  |                    ΔH < 0
  |                  (Energy Released)
```

Key features:
- **Reactants**: The energy level at the start of the reaction
- **Products**: The energy level at the end of the reaction (lower than reactants)
- **Activation Energy ($E_a$)** : The energy difference from reactants to the transition state
- **Enthalpy Change ($\Delta H$)** : The energy difference between products and reactants (negative)
- **Transition State**: The highest energy point, where old bonds are partially broken and new bonds are partially formed

### 5.3.3 Energy Diagram for Endothermic Reactions

In the energy diagram for an endothermic reaction:

```
Enthalpy (H)
  ↑
  |                      ──── Products
  |                     ↗│
  |                    ↗ │
  |                   ↗  │
  |            ┌────↗    │  Eₐ (Activation Energy)
  |            │  ↗      │
  |            │↗         │
  |    ────────┘           │
  |    Reactants           │
  |      │                 │
  |      └─────────────────┴──→ Reaction Coordinate
  |      ↑
  |    ΔH > 0
  |  (Energy Absorbed)
```

Key differences:
- The energy level of products is **higher** than that of reactants
- $\Delta H$ is **positive**
- The transition state is still at the highest energy point

### 5.3.4 Reaction Reversibility and Energy Relationships

If the forward reaction is exothermic ($\Delta H < 0$), then the reverse reaction is necessarily endothermic ($\Delta H > 0$), and their absolute values are equal:

$$\Delta H_{\text{forward}} = -\Delta H_{\text{reverse}}$$

This relationship follows directly from the conservation of energy: if the forward direction releases energy, the reverse direction must absorb the same amount of energy to return to the initial state.

---

## 5.4 Activation Energy — The Energy Threshold for Reactions

### 5.4.1 The Essential Definition of Activation Energy

**Activation Energy ($E_a$)** is the **minimum energy barrier** that must be overcome for a chemical reaction to occur. More precisely, it is the **minimum kinetic energy** that reactant molecules must possess for their collisions to result in effective bond rearrangement.

$$E_a = E_{\text{transition state}} - E_{\text{reactants}}$$

### 5.4.2 Why is Activation Energy Necessary?

This is one of the profound questions in chemistry: if an exothermic reaction is energetically favourable (products have lower energy), why doesn't the reaction happen spontaneously? The answer lies in the **kinetic barrier**.

Consider an exothermic reaction:

$$\text{A} + \text{B} \rightarrow \text{C} + \text{D} \quad (\Delta H < 0)$$

Before the reaction can occur, the chemical bonds in reactants A and B are stable. For the reaction to happen:

1. The **old bonds** within A and B must first be **broken** (requiring energy input — this is the core part of the activation energy)
2. Then the **new bonds** in C and D can be **formed** (releasing energy)

This is analogous to pushing a ball over a hill: even if the valley on the other side is lower (lower energy), the ball must first be pushed to the top of the hill before it can roll down. **Activation energy is the height of this "hill."**

### 5.4.3 The Boltzmann Distribution and the Energy Threshold

At any given temperature, the energy distribution of particles in a reaction system follows the **Maxwell-Boltzmann Distribution**:

$$f(E) = 2\sqrt{\frac{E}{\pi (kT)^3}} e^{-E/(kT)}$$

Where:
- $f(E)$ = probability density of a particle having energy $E$
- $k$ = Boltzmann constant ($1.38 \times 10^{-23}$ J/K)
- $T$ = absolute temperature (K)
- $E$ = kinetic energy of the particle

**Key features of the distribution curve**:

1. The total area under the curve represents the total number of particles in the system
2. The curve is not symmetrical — there is a "tail" extending to the right into the high-energy region
3. **Only particles with energy $\geq E_a$ can undergo effective collisions**

**Changes in the distribution at different temperatures**:
- When temperature increases, the curve shifts to the right as a whole
- More particles possess energy $\geq E_a$
- The area of this region (i.e., the proportion of particles capable of reacting) increases **exponentially**

This explains why a 10°C temperature rise often **doubles** the reaction rate — not because particle movement is twice as fast (average kinetic energy only increases by about 3%), but because the proportion of high-energy particles increases exponentially.

### 5.4.4 Transition State Theory

When reactant molecules acquire sufficient energy and undergo effective collisions, they form a high-energy, unstable intermediate species — the **Activated Complex** or **Transition State**.

Characteristics of the transition state:
- Old bonds are **partially broken**, new bonds are **partially formed**
- Energy is at the **highest point** (saddle point) along the reaction path
- Extremely unstable, with an extremely short lifetime (~$10^{-13}$ seconds)
- Can either move "forward" to form products or "backward" to decompose back into reactants

Using the reaction $\text{H}_2 + \text{I}_2 \rightarrow 2\text{HI}$ as an example, the transition state can be represented as:

$$[\text{H} \cdots \text{H} \cdots \text{I} \cdots \text{I}]^{\ddagger}$$

Where the dotted lines represent partially broken/formed bonds.

### 5.4.5 The Relationship Between Catalysts and Activation Energy

The core function of a **catalyst** is not to "provide energy," but to **provide a different reaction pathway with a lower activation energy**.

$$\text{Without catalyst:} \quad \text{Reactants} \xrightarrow{\text{high } E_a} \text{Products}$$

$$\text{With catalyst:} \quad \text{Reactants} \xrightarrow{\text{low } E_a'} \text{Products}$$

Mechanisms by which catalysts lower activation energy include:
- Providing a surface for reactant molecules to adsorb, allowing them to **align in a specific orientation**, increasing the probability of effective collisions
- Forming **intermediates** with reactants that subsequently decompose with lower energy requirements
- Altering the electronic structure of reactants, making bonds easier to break

**Important properties of catalysts**:
- They remain **chemically unchanged in mass and composition** after the reaction
- They do **not change $\Delta H$** (they only affect the rate of reaching equilibrium, not the thermodynamics)
- They catalyse **both forward and reverse reactions equally** (simultaneously lowering $E_a$ for both directions)
- They exhibit **selectivity** — different reactions require different catalysts

---

## 5.5 Bond Energies and the Microscopic Explanation of Enthalpy Change

### 5.5.1 The Concept of Bond Energy

**Bond Energy**, also called **Bond Enthalpy**, is defined as the **energy required to break 1 mole of a specific type of chemical bond in the gaseous state**. The unit is kJ/mol.

For example:
- H—H bond energy = 436 kJ/mol
- Cl—Cl bond energy = 243 kJ/mol
- H—Cl bond energy = 431 kJ/mol

This means: to completely break all H—H bonds in 1 mole of hydrogen gas, **436 kJ of energy must be input**.

### 5.5.2 Mean Bond Enthalpy

It is worth noting that the same type of chemical bond has slightly different strengths in different molecules. For example:

| Molecule | C—H Bond Energy (kJ/mol) |
|----------|------------------------|
| $\text{CH}_4$ | 416 |
| $\text{C}_2\text{H}_6$ | 412 |
| $\text{C}_6\text{H}_6$ | 410 |

Therefore, chemistry commonly uses **Mean Bond Enthalpy**, which is the **average** of bond energies of the same bond type across different molecules. Mean bond enthalpies provide convenience for approximate calculations, but this also means there may be minor discrepancies between calculated results and precise experimental values.

### 5.5.3 The Energy Balance of Bond Breaking and Bond Formation

This is the **most central principle** of chemical energy, and it requires deep understanding:

**Bond Breaking — Endothermic Process**

$$ \text{H}—\text{H}(g) \rightarrow 2\text{H} \cdot (g) \quad \Delta H = +436 \text{ kJ/mol} $$

When breaking a bond, the electrostatic attraction between two atoms must be overcome and the electron pair "pulled apart." This process **requires energy input**, so the enthalpy change is **positive**.

**Bond Formation — Exothermic Process**

$$ 2\text{H} \cdot (g) \rightarrow \text{H}—\text{H}(g) \quad \Delta H = -436 \text{ kJ/mol} $$

When two atoms approach to form a covalent bond, the electrostatic attraction between the nuclei and the shared electron pair does work, lowering the system's potential energy and **releasing energy**. Therefore, the enthalpy change is **negative**.

### 5.5.4 The Net Enthalpy Change Formula for Chemical Reactions

For a chemical reaction, bonds in the reactants are **broken**, and bonds in the products are **formed**. The net enthalpy change of the reaction depends on the energy difference between these two opposing processes:

$$\Delta H = \sum E(\text{bonds broken}) - \sum E(\text{bonds formed})$$

Where:
- $\sum E(\text{bonds broken})$ = total energy required to break all bonds in the reactants (positive, endothermic)
- $\sum E(\text{bonds formed})$ = total energy released in forming all bonds in the products (negative, but absolute values are used in the formula)

Another common way of writing it:

$$\Delta H = \sum (\text{reactant bond energies}) - \sum (\text{product bond energies})$$

**Logical Derivation**:

We can view this process as a two-step thermodynamic cycle:

$$\text{Reactants} \xrightarrow{\text{Step 1: Break all bonds}} \text{Individual Atoms} \xrightarrow{\text{Step 2: Form new bonds}} \text{Products}$$

- Step 1 enthalpy change $\Delta H_1 = +\sum E(\text{bonds broken})$ (endothermic)
- Step 2 enthalpy change $\Delta H_2 = -\sum E(\text{bonds formed})$ (exothermic)

Since enthalpy is a state function (path-independent),

$$\Delta H = \Delta H_1 + \Delta H_2 = \sum E(\text{bonds broken}) - \sum E(\text{bonds formed})$$

### 5.5.5 Understanding the Formula Through Physical Intuition

Consider the reaction between hydrogen and chlorine to form hydrogen chloride:

$$\text{H}—\text{H}(g) + \text{Cl}—\text{Cl}(g) \rightarrow 2\text{H}—\text{Cl}(g)$$

**Bonds broken in the reaction**:
- 1 mol H—H bond: $+436$ kJ
- 1 mol Cl—Cl bond: $+243$ kJ
- Total energy for bonds broken: $436 + 243 = 679$ kJ

**Bonds formed in the reaction**:
- 2 mol H—Cl bonds: $2 \times 431 = 862$ kJ (energy released)
- Note: bond formation releases energy, so this term contributes negatively in the formula

$$\Delta H = 679 - 862 = -183 \text{ kJ/mol}$$

$\Delta H < 0$, so this reaction is **exothermic**.

**Physical intuition**:
- Input 679 kJ to break the old bonds in the reactants
- Forming new bonds releases 862 kJ
- Net release of $862 - 679 = 183$ kJ of energy to the surroundings

### 5.5.6 Deep Relationship Between Bond Energies and Reaction Spontaneity

Whether a reaction can occur spontaneously depends on the **competition** between two factors:
1. **Enthalpy factor**: Systems tend to form products with stronger (more stable, lower energy) bonds
2. **Kinetic factor**: Reactions must overcome the activation energy barrier

Bond energy directly determines the energy change of a reaction and is the core basis for judging whether a reaction is exothermic or endothermic.

An exothermic reaction ($\Delta H < 0$) means that the total bond energy of the products is **greater** than that of the reactants — i.e., the bonds in the products are **stronger and more stable**. This explains why many exothermic reactions — such as combustion — can proceed spontaneously.

---

## 5.6 Combustion and Neutralisation: Two Important Types of Energy Change

### 5.6.1 Enthalpy of Combustion

The **enthalpy of combustion ($\Delta_c H$)** is the heat released when 1 mole of a substance is **completely burned** in excess oxygen.

Combustion is essentially an **oxidation process**:
- Carbon is oxidised to $\text{CO}_2$ (complete combustion) or $\text{CO}$ (incomplete combustion)
- Hydrogen is oxidised to $\text{H}_2\text{O}$
- Sulfur is oxidised to $\text{SO}_2$

Enthalpies of combustion are always **negative** (exothermic) because the chemical bonds in the products ($\text{CO}_2$, $\text{H}_2\text{O}$, etc.) are stronger than the C—H bonds in the reactants — they form more stable molecular structures.

For example, the complete combustion of methane:

$$\text{CH}_4 + 2\text{O}_2 \rightarrow \text{CO}_2 + 2\text{H}_2\text{O} \quad \Delta_c H^{\ominus} = -890 \text{ kJ/mol}$$

### 5.6.2 Enthalpy of Neutralisation

A **neutralisation reaction** is the reaction between an acid and a base to form a salt and water. The enthalpy of neutralisation ($\Delta_n H$) is the **heat released when 1 mole of water is formed** from the reaction between an acid and an alkali in dilute solution.

Note: The enthalpy of neutralisation is defined **per mole of water formed**, not per mole of acid or base.

The essence of neutralisation is:

$$\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l) \quad \Delta_n H^{\ominus} \approx -57 \text{ kJ/mol}$$

The combination of $\text{H}^+$ and $\text{OH}^-$ to form water involves strong electrostatic attraction, releasing a significant amount of energy. For neutralisation between a strong acid and a strong base, the enthalpy of neutralisation is almost a **constant** (approximately $-57$ kJ/mol), because **regardless of which acid and base are involved, the net ionic reaction is identical**.

The absolute value of the enthalpy of neutralisation for weak acids with strong bases (or strong acids with weak bases) is usually less than 57 kJ/mol, because the partial ionisation process of the weak acid/base is itself **endothermic** and consumes some energy.

---

## 5.8 Calorimetry — The Experimental Measurement of Enthalpy Change

### 5.8.1 Basic Principles of Calorimetry

The core principle of calorimetry is **conservation of energy**: under adiabatic (insulated) conditions, the heat released or absorbed by a chemical reaction equals the heat absorbed or released by the surrounding medium (usually water).

### 5.8.2 The Basic Formula for Heat Calculation

The heat absorbed or released by a system is given by:

$$q = mc\Delta T$$

Where:
- $q$ = heat (J or kJ)
- $m$ = mass of the medium (g)
- $c$ = specific heat capacity of the medium (J/g·°C or J/g·K)
- $\Delta T$ = temperature change (°C or K)

For water, $c = 4.18 \text{ J/g·°C}$, one of the most important constants in calorimetry.

### 5.8.3 Key Points in Solution Calorimetry Experiments

The following key points must be noted in calorimetry experiments to ensure data accuracy:

1. **Precise calibration of heat capacity**: The calorimeter itself absorbs some heat, so it must be calibrated before use
2. **Sufficient stirring**: Ensure uniform temperature throughout the solution
3. **Rapid operation**: Minimise the time for heat exchange
4. **Temperature-time curves**: Extrapolate back to the start of the reaction to correct for heat loss

### 5.8.4 Physical Sources of Experimental Error

The most significant source of error in calorimetry experiments is **heat loss**:
- Heat escapes from the calorimeter to the surroundings (measured $\Delta T$ is too small for exothermic reactions)
- The calorimeter itself absorbs some heat (the heat capacity of the container)
- Reactions may be incomplete
- Thermal response delay of the thermometer

---

## 5.9 The Relationship Between Energy Change and Chemical Bond Strength

### 5.9.1 The Inverse Relationship Between Bond Length and Bond Energy

There is a profound physical inverse relationship between chemical bond strength and bond length: **the shorter the bond length, the greater the bond energy**.

| Bond Type | Bond Length (pm) | Bond Energy (kJ/mol) |
|-----------|-----------------|:-------------------:|
| C—C (single) | 154 | 348 |
| C=C (double) | 134 | 612 |
| C≡C (triple) | 120 | 837 |

The physical reason for this relationship: the closer the atomic nuclei are to each other, the stronger the electrostatic attraction between the shared electron pair and both nuclei, resulting in a stronger, more stable bond.

### 5.9.2 The Relationship Between Bond Order and Bond Energy

**Bond Order** is defined as the number of covalent bonds between two atoms:

$$\text{Bond Order} = \text{number of electron pairs shared between two atoms}$$

- Single bond: bond order = 1 (e.g., C—C)
- Double bond: bond order = 2 (e.g., C=C)
- Triple bond: bond order = 3 (e.g., C≡C)

Generally, the higher the bond order, the greater the bond energy and the shorter the bond length. However, it is worth noting that the bond energy of a double bond is **not equal** to twice the bond energy of a single bond — because the π bond in a double bond is weaker than the σ bond, and there is repulsion between the two π bonds.

### 5.9.3 The Relationship Between Atomic Radius and Bond Energy

**Atomic radius** has a significant effect on bond energy. Generally:
- **The smaller the atomic radius**, the stronger the covalent bond formed (e.g., H—H bond energy 436 kJ/mol)
- **The larger the atomic radius**, the weaker the covalent bond formed (e.g., Cl—Cl bond energy 243 kJ/mol)

This is because, in smaller atoms, the nucleus exerts a stronger attraction on the outer electrons, and the shared electron pair is more tightly confined to the region between the nuclei.

### 5.9.4 The Relationship Between Electronegativity Difference and Bond Energy

When two atoms with **different electronegativities** form a covalent bond, the shared electron pair is more strongly attracted by the more electronegative atom, leading to increased bond **polarity** and an additional **ionic contribution**, thereby increasing the bond energy.

For example:
- H—H (electronegativity difference = 0): bond energy 436 kJ/mol
- H—F (electronegativity difference = 1.78): bond energy 565 kJ/mol (significantly larger)

This is because the H—F bond has not only a covalent component but also a significant electrostatic (ionic) attractive component.

---

## 5.11 The Macroscopic Impact and Applications of Energy Change

### 5.11.1 Practical Significance of Exothermic Reactions

Exothermic reactions have extremely wide-ranging applications in industry and daily life:

- **Combustion reactions**: Providing thermal energy, electrical energy, and mechanical energy
  - Combustion of coal, oil, and natural gas supplies most of the world's energy
  - Hydrogen-oxygen combustion in rockets produces enormous thrust
  
- **Neutralisation reactions**: Heat released during neutralisation in industrial wastewater treatment
  
- **Redox reactions**: Conversion of chemical energy into electrical energy in batteries

### 5.11.2 Practical Significance of Endothermic Reactions

Although endothermic reactions themselves require continuous energy input, they are equally crucial:

- **Photosynthesis**: The most important endothermic reaction in nature
  $$\text{6CO}_2 + \text{6H}_2\text{O} \xrightarrow{\text{light energy}} \text{C}_6\text{H}_{12}\text{O}_6 + \text{6O}_2 \quad \Delta H > 0$$
  
- **Thermal decomposition reactions**: E.g., decomposition of calcium carbonate
  $$\text{CaCO}_3 \xrightarrow{\Delta} \text{CaO} + \text{CO}_2 \quad \Delta H > 0$$
  
- **Industrial refrigeration**: Certain endothermic reactions can be used in chemical refrigerants

### 5.11.3 The Energy Crisis and Chemical Energy Storage

In the context of the current global energy transition, chemical energetics has unprecedented importance:

**Energy density** is a key metric for assessing energy sources:

| Fuel | Energy Density (kJ/g) |
|------|:--------------------:|
| Hydrogen | 142 |
| Natural gas (methane) | 56 |
| Petrol/gasoline | 46 |
| Coal | 32 |
| Wood | 16 |
| Lithium battery | 0.9 |

Hydrogen's exceptionally high energy density makes it an important candidate for future clean energy, and its combustion product is only water (zero carbon emissions). However, hydrogen production (usually through water electrolysis — an endothermic process) and storage remain enormous technical challenges.

---

## 5.12 Summary: The Core Conceptual Framework of Chemical Energetics

Understanding chemical energetics requires grasping the following three levels:

### Level 1: Phenomenological (Observation and Description)
- Exothermic reactions: Surroundings temperature increases, $\Delta H < 0$
- Endothermic reactions: Surroundings temperature decreases, $\Delta H > 0$

### Level 2: Microscopic (Explanation and Mechanism)
- Bond breaking is endothermic (overcoming electrostatic attraction, raising potential energy)
- Bond formation is exothermic (electrostatic attraction does work, lowering potential energy)
- Net enthalpy change of reaction = sum of bond energies broken − sum of bond energies formed

### Level 3: Kinetic (Rate and Barrier)
- Activation energy $E_a$ is the energy threshold for a reaction to occur
- Only molecular collisions with energy $\geq E_a$ can initiate a reaction
- Catalysts accelerate reactions by providing a pathway with lower $E_a$
- Temperature increases exponentially increase the proportion of effective collisions by altering the energy distribution

These three levels are interconnected and build upon each other, together forming the complete theoretical system of chemical energetics. Mastering the logical relationships between them is the key to genuinely understanding chemical dynamics.
---
---
## Appendix: Key Experimental Procedures for Chemical Energetics

### A. Measuring the Enthalpy Change of Neutralisation

**Aim**: measure the heat of neutralisation of a strong acid (HCl) with a strong base (NaOH).

**Principle**: measure the temperature change of the solution before and after the reaction and use $q = mc\Delta T$ to calculate the heat released, then find the enthalpy change per mole of water formed.

**Apparatus**: polystyrene cup (insulated/foam cup) + cardboard lid (as a simple calorimeter), thermometer (readable to 0.1°C or 0.2°C), measuring cylinders (50 cm³) ×2, stirring rod

**Detailed procedure**:

1. **Prepare the calorimeter**: place the polystyrene cup inside a 250 mL beaker (for stability), cover with the cardboard lid, insert the thermometer through the centre and the stirring rod through a side hole
2. **Measure the initial temperature**: measure 25.0 cm³ of 1.0 mol/dm³ $\text{NaOH}$ solution into the calorimeter; measure 25.0 cm³ of 1.0 mol/dm³ $\text{HCl}$ separately; record both temperatures (they should be equal or nearly so), take the average as the initial temperature $T_1$
3. **React and measure**: pour the HCl quickly into the calorimeter, close the lid immediately, stir gently, and record the **maximum** temperature $T_2$
4. **Data and calculation**:

   | Measurement | Data |
   |---------|------|
   | Volume of $\text{NaOH}$ | $V_{\text{base}} = 25.0 \text{ cm}^3$ |
   | Volume of $\text{HCl}$ | $V_{\text{acid}} = 25.0 \text{ cm}^3$ |
   | Total volume of solution | $V_{\text{total}} = 50.0 \text{ cm}^3$ |
   | Total mass of solution (assuming density $\approx 1.0 \text{ g/cm}^3$) | $m = 50.0 \text{ g}$ |
   | Initial temperature $T_1$ | e.g. 20.0°C |
   | Maximum temperature $T_2$ | e.g. 33.5°C |
   | Temperature change $\Delta T = T_2 - T_1$ | $13.5^\circ\text{C}$ |
   | Specific heat capacity (assuming solution ≈ water) | $c = 4.18 \text{ J/g·°C}$ |

   Heat: $q = mc\Delta T = 50.0 \times 4.18 \times 13.5 = 2821.5 \text{ J} \approx 2.82 \text{ kJ}$

   Amount of water: $n = cV = 1.0 \times \frac{25.0}{1000} = 0.025 \text{ mol}$

   Enthalpy of neutralisation: $\Delta H_n = -\frac{q}{n} = -\frac{2.82}{0.025} = -113 \text{ kJ/mol}$

**Error analysis** (the experimental value is usually smaller in magnitude than the theoretical $-57.3 \text{ kJ/mol}$ — i.e. the absolute value comes out too large):

| Source of error | Effect | Improvement |
|---------|------|---------|
| Heat lost to the surroundings | Measured $\Delta T$ too small | Better insulation, faster working, shorter open time |
| Limited thermometer precision | Reading error in $\Delta T$ | Use a thermometer with $0.1^\circ\text{C}$ divisions |
| Density approximated as 1 | Small error in mass | Accept the approximation (standard IGCSE practice) |
| The calorimeter itself absorbs heat | Neglected heat capacity causes error | Calibrate the heat capacity of the calorimeter |

### B. Measuring the Enthalpy of Combustion (Spirit Burner Method)

**Aim**: determine the enthalpy of combustion of ethanol.

**Apparatus**: metal can (or copper calorimeter), thermometer, spirit burner (containing the ethanol to be tested), balance, measuring cylinder, tripod, gauze

**Procedure**:
1. Weigh the initial mass of spirit burner + ethanol: $m_1$
2. Measure a certain volume of water (e.g. 100 cm³) into the metal can and record its initial temperature $T_1$
3. Light the burner and heat the water, stirring continuously, until the temperature rises by about 20–30°C
4. Extinguish the burner and record the maximum temperature of the water $T_2$
5. Immediately weigh the burner + remaining ethanol: $m_2$

**Calculation**:
- Heat absorbed by the water: $q = mc\Delta T$
- Mass of ethanol burned: $\Delta m = m_1 - m_2$
- Amount of ethanol: $n = \Delta m / M(\text{C}_2\text{H}_5\text{OH})$
- Enthalpy of combustion: $\Delta_c H = -\frac{q}{n}$

**Sources of error**: a large amount of heat is lost to the air (the experimental value is typically only 30–50% of the theoretical value); the alcohol may burn incompletely; some heat heats the metal can itself rather than the water.

### C. Measuring the Heat of a Displacement Reaction

**Aim**: measure the heat released when zinc displaces copper from copper(II) sulfate solution, and understand the energetic basis of the reactivity differences between metals.

$$\text{Zn}(s) + \text{CuSO}_4(aq) \rightarrow \text{ZnSO}_4(aq) + \text{Cu}(s)$$

**Procedure**:
1. Measure 25.0 cm³ of $\text{CuSO}_4$ solution (about 0.5 mol/dm³) into the polystyrene-cup calorimeter and record the temperature
2. Add excess zinc powder (to ensure the $\text{CuSO}_4$ reacts completely), close the lid immediately, and stir
3. Record the maximum temperature

**Observations**: the blue $\text{CuSO}_4$ solution gradually fades ($\text{Cu}^{2+}$ displaced by $\text{Zn}^{2+}$); red copper deposits on the zinc powder; the temperature rises noticeably (exothermic reaction).

---

