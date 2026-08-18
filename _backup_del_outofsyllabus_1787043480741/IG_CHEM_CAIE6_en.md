# TOPIC 6 — Chemical Reactions (Deep Expansion)

---

## 6.1 The Ontological Distinction Between Physical and Chemical Changes

### Essential Differences

**Physical changes** alter the **form or state** of a substance but **do not change the chemical composition** at the molecular/atomic level. Core characteristics:
- Molecular structure remains unchanged
- No formation or breaking of new chemical bonds
- Changes are usually reversible
- Mass, composition, and chemical properties remain unchanged

**Chemical changes** produce **entirely new substances**. Core characteristics:
- Old chemical bonds **break** and new chemical bonds **form**
- Atoms are rearranged
- Accompanied by energy changes (exothermic or endothermic)
- Usually irreversible (or require different conditions to reverse)
- Observable phenomena: color change, gas evolution, precipitate formation, temperature change, light emission, etc.

### Levels of Distinguishing Physical vs Chemical Changes

**Level One — Molecular Level**: In physical changes, molecules remain the same (e.g., ice melting to water — the $\text{H}_2\text{O}$ molecule is always $\text{H}_2\text{O}$); in chemical changes, molecules change (e.g., $\text{H}_2$ reacts with $\text{O}_2$ to form $\text{H}_2\text{O}$ molecules).

**Level Two — Bond Energy Level**: Physical changes involve intermolecular forces (van der Waals forces, hydrogen bonds) that are far weaker than chemical bonds, with small energy changes; chemical changes involve the breaking and forming of covalent/ionic bonds, with large energy changes (typically tens to hundreds of kJ/mol).

**Level Three — Reversibility Level**: Many physical changes can be simply reversed (freezing/melting, evaporation/condensation); chemical changes require entirely different reaction conditions to reverse.

---

## 6.2 Rate of Reaction

### 6.2.1 The Deep Principles of Collision Theory

Collision theory is the **microscopic kinetic foundation** for explaining reaction rates. Its core premises:

**Premise One: Reactions require collisions.** Molecules/ions/atoms must encounter each other in space to interact. However, not all collisions are effective.

**Premise Two: Effective collisions must satisfy two conditions —**

$$P_{\text{success}} = P_{\text{orientation}} \times P_{\text{energy}}$$

Where:
- $P_{\text{orientation}}$ = the probability that colliding particles have the **correct spatial orientation**
- $P_{\text{energy}}$ = the probability that the total kinetic energy of colliding particles $\geq$ the **activation energy $E_a$**

**Premise Three: The essence of activation energy $E_a$.** Activation energy is the **minimum energy barrier** that reactants must overcome to transition from a stable state to the transition state. Understood from an energy diagram:

$$\text{Reactants} \xrightarrow{E_a} [\text{Transition State}]^\ddagger \rightarrow \text{Products}$$

The transition state (Activated Complex) is a **high-energy, extremely unstable** configuration where old bonds are partially broken and new bonds are partially formed. The transition state **cannot be isolated** — it collapses toward products the moment it forms.

**Energy Distribution and the Boltzmann Distribution**:

At a given temperature, the kinetic energy of particles in a system is not uniformly distributed but follows the **Maxwell-Boltzmann distribution curve**. This curve:
- Horizontal axis: kinetic energy
- Vertical axis: proportion of particles with that kinetic energy
- **Total area under the curve** = total number of particles (constant)
- **Rightward shift** of the curve indicates increased average kinetic energy
- Only particles in the region where $E \geq E_a$ (the right tail of the curve) can undergo effective collisions

When temperature increases, the Boltzmann distribution curve's **peak shifts right and lowers**, and more importantly, the **area of the right tail (proportion of particles with energy $\geq E_a$) grows exponentially**. This is the fundamental reason why temperature has a far greater impact on reaction rate than concentration.

### 6.2.2 In-Depth Mechanistic Analysis of Factors Affecting Rate

#### (1) Concentration — The Frequency Dimension

Increasing concentration = increasing the **number density** of particles per unit volume.

Let the number density of reactant particles be $N/V$. The collision frequency $Z$ approximately satisfies:

$$Z \propto \left(\frac{N}{V}\right)^2$$

(For bimolecular reactions, collision frequency is proportional to the product of both reactant concentrations)

Concentration doubled $\rightarrow$ collision frequency approximately **quadruples** (for bimolecular reactions) $\rightarrow$ reaction rate increases.

**Key point**: Concentration only affects **collision frequency**, not the **proportion of effective collisions** (since $E_a$ remains unchanged). Therefore, concentration affects rate through a **linear or quadratic** relationship, not an exponential one.

#### (2) Pressure (Gases) — The Spatial Compression Dimension

The essence of pressure is the impact of gas particles on container walls. Increasing pressure (decreasing volume) $\rightarrow$ particle spacing decreases $\rightarrow$ number of particles per unit volume increases $\rightarrow$ equivalent to increasing concentration.

$$P \propto \frac{n}{V}$$

For gases, pressure is directly proportional to particle number density.

#### (3) Surface Area (Solids) — The Exposure Dimension

When solids react, only **surface particles** can come into contact with other reactants. Increasing surface area means:
- More atoms/ions are exposed at the reaction interface
- Increased collision probability
- However, particles inside the solid are bound by the lattice and cannot participate in the reaction until the surface layer has reacted

Crushing a solid $\rightarrow$ total surface area increases **quadratically** $\rightarrow$ more active sites exposed $\rightarrow$ rate increases.

#### (4) Temperature — The Energy Dimension (Most Critical)

Temperature's effect on rate is a **deep energy effect**, encompassing two levels of change:

**Level One**: Average particle kinetic energy increases $\rightarrow$ particles move faster $\rightarrow$ collision frequency increases (linear effect)

**Level Two** (**dominant factor**): More particles acquire energy $\geq E_a$ $\rightarrow$ proportion of effective collisions increases **exponentially**

The Arrhenius quantitative relationship:

$$k = A e^{-\frac{E_a}{RT}}$$

Where:
- $k$ = rate constant
- $A$ = pre-exponential factor (frequency factor)
- $E_a$ = activation energy
- $R$ = gas constant
- $T$ = absolute temperature

This equation reveals the **exponential relationship** between the rate constant and temperature: the larger $E_a$ is, the more sensitive the rate is to temperature. As a rough rule of thumb, for every $10^\circ\text{C}$ rise in temperature, the reaction rate approximately **doubles** (van't Hoff's empirical rule) — the essence of which lies in the exponential expansion of the Boltzmann distribution tail area with increasing temperature.

#### (5) Catalysts — The Pathway-Changing Dimension

Catalysts accelerate reactions by **changing the reaction mechanism** and **providing a new pathway with a lower activation energy**. Catalysts **do not change the total enthalpy change $\Delta H$** of the reaction; they **do not change the intrinsic energy difference** between reactants and products. They only lower the energy barrier that must be crossed from reactants to products.

$$\text{Without catalyst: } E_a \text{ (high)} \quad \text{vs.} \quad \text{With catalyst: } E_a' \text{ (lower)}$$

From the Arrhenius equation:

$$\frac{k_{\text{catalysed}}}{k_{\text{uncatalysed}}} = \frac{A e^{-E_a'/RT}}{A e^{-E_a/RT}} = e^{(E_a - E_a')/RT}$$

Even if $E_a - E_a'$ is only a few tens of kJ/mol, the exponential effect causes the rate constant to increase by several orders of magnitude.

**Key characteristics of catalysts**:
- **Chemical composition unchanged** before and after the reaction
- **Do not change the equilibrium position** (they accelerate forward and reverse reactions equally)
- **Exhibit selectivity** — different catalysts catalyze different reactions
- **Can be poisoned** — certain impurities adsorb onto the catalyst surface, rendering it inactive

Regarding **enzymes** as biological catalysts: enzymes exhibit high specificity (lock-and-key model or induced-fit model for substrate binding to the active site). The optimum temperature and optimum pH of an enzyme are determined by the thermal stability of the enzyme protein's three-dimensional structure. Exceeding the optimal conditions leads to enzyme **denaturation** — irreversible destruction of the enzyme's three-dimensional structure and loss of activity.

### 6.2.3 Deep Principles of Measuring Reaction Rates

The fundamental idea of rate measurement is to track **the change in concentration of a substance over time**. The key is to select a physical quantity that can be monitored **in real-time or intermittently**.

**Method One: Mass Change Method**
- Principle: If a gaseous product escapes from the reaction, the total mass of the system continuously decreases
- Data form: mass $m$ vs. time $t$ curve
- Physical meaning of the curve's slope: $\frac{dm}{dt} \propto \text{reaction rate}$
- The initial slope is greatest (highest reactant concentration); the slope gradually decreases to zero as the reaction ends

**Method Two: Gas Volume Method**
- Principle: Use a **gas syringe** or **downward displacement of water** to collect the gas produced
- Data form: gas volume $V$ vs. time $t$ curve
- More accurate than the mass method (not affected by air buoyancy)

**Method Three: Turbidity/Color Method**
- Suitable for reactions accompanied by color changes or precipitate formation
- Uses a spectrophotometer or visual color comparison

**Principles for Interpreting Rate Curves**:
- **Curve slope** = instantaneous rate
- Average rate = $\frac{\Delta \text{(concentration)}}{\Delta t}$
- Curve becoming **horizontal** indicates the reaction has finished
- Comparing curves under different conditions: steeper slope = faster rate; shorter time to reach horizontal = faster completion of the reaction

### 6.2.3.1 Comparison Table of Rate-Measuring Methods (high-frequency exam content)

| Method | Quantity measured | Suitable reactions | Apparatus | Advantages | Limitations |
|---|---|---|---|---|---|
| **Mass loss method** | Decrease in system mass | Reactions with gas escaping (Mg + acid, CaCO₃ + acid) | Electronic balance + cotton wool | Simple and intuitive; continuous readings | Difficult to read when gas escapes quickly; affected by air buoyancy |
| **Gas volume method** | Increase in gas volume | Reactions producing gas that is sparingly soluble in water (Mg + acid) | Gas syringe / displacement of water | Highly accurate; V–t curve can be plotted | Gas must be sparingly soluble in water |
| **Turbidity/colour method** | Precipitate formation or colour change | Sodium thiosulfate + acid (sulfur precipitate); iodine + starch (decolourisation) | Stopwatch + colour comparison | Suitable for precipitation reactions | End-point judged subjectively |
| **Disappearing cross method** | Time for precipitate to obscure a cross | Na₂S₂O₃ + HCl (S precipitate) | Paper with cross + stopwatch | Simple; low cost | Measures single time points only; needs repeats |

**Selection principle**: the quantity measured must be **monotonically related** to the concentration change of a reactant/product and observable in real time; use the disappearing cross for turbidity reactions and the gas syringe for gas-producing reactions.

---

## 6.3 Reversible Reactions and Chemical Equilibrium

### 6.3.1 Deep Understanding of Reversibility

Not all reactions proceed to completion. **Reversible reactions** are fundamentally characterized by the fact that the forward and reverse directions **can occur simultaneously under the same conditions**; the reaction does not go to "completion" but instead tends toward a **dynamic equilibrium** state.

The symbol $\rightleftharpoons$ represents reversibility, which is fundamentally different from the usual reaction arrow $\rightarrow$:
- $\rightarrow$: The reaction proceeds **almost completely** to the right; reactants are nearly exhausted
- $\rightleftharpoons$: The reaction proceeds **in both directions**; reactants and products coexist

The microscopic essence of reversibility: when the energy state of the product molecules is sufficiently close to that of the reactants, collisions between product molecules can also trigger the reverse reaction — i.e., the activation energy for the reverse reaction is not infinitely large.

### 6.3.2 The Rigorous Definition of Dynamic Equilibrium

In a **closed system**, matter cannot enter or escape, but energy can be exchanged.

When the system reaches **equilibrium**, both of the following are simultaneously satisfied:

$$\text{Rate}_{\text{forward}} = \text{Rate}_{\text{reverse}}$$

and

$$[\text{Reactants}] = \text{constant}, \quad [\text{Products}] = \text{constant}$$

**Dynamic equilibrium** ≠ **static equilibrium**. At the microscopic level:
- The forward and reverse reactions **are still ongoing**
- Only the **net effect is zero**
- In any unit of time, the number of reactant molecules consumed by the forward reaction equals the number of reactant molecules regenerated by the reverse reaction

### 6.3.3 The Deep Logic of Le Chatelier's Principle

Le Chatelier's Principle can be stated as:

$$ \text{System perturbed} \rightarrow \text{Shifts to counteract perturbation} \rightarrow \text{New equilibrium achieved} $$

This principle is essentially a manifestation of the **Second Law of Thermodynamics** in chemical equilibrium — the system always tends to **minimize the impact of external intervention**.

#### (1) Temperature Change — Perturbation at the Energy Level

The essence of temperature is the average kinetic energy of particles. Raising the temperature is equivalent to **injecting energy** into the system.

For a reversible reaction:
- **Exothermic direction** ($\Delta H < 0$): releases energy
- **Endothermic direction** ($\Delta H > 0$): absorbs energy

When the system is heated (energy is injected), the system **consumes excess energy by shifting toward the direction that absorbs energy**, i.e., toward the **endothermic direction**. Conversely, when cooled, the system shifts toward the **exothermic direction**, releasing more energy to compensate for the loss.

$$\text{Heating} \rightarrow \text{Equilibrium shifts toward endothermic direction} (\Delta H > 0)$$
$$\text{Cooling} \rightarrow \text{Equilibrium shifts toward exothermic direction} (\Delta H < 0)$$

#### (2) Pressure Change — The Volume/Molecule Number Dimension

For gas reactions, changing pressure is fundamentally about changing the **volume constraint** on the system.

Consider the reaction: $$aA(g) + bB(g) \rightleftharpoons cC(g) + dD(g)$$

Define the change in the number of gas molecules: $$\Delta n_g = (c+d) - (a+b)$$

- If $\Delta n_g < 0$: the forward reaction **decreases the number of gas molecules**
- If $\Delta n_g > 0$: the forward reaction **increases the number of gas molecules**
- If $\Delta n_g = 0$: the number of gas molecules does not change

**When pressure is increased**: the system shifts toward the direction with **fewer gas molecules** to reduce the pressure — under compression, decreasing the number of molecules lowers the pressure.

**When pressure is decreased**: the system shifts toward the direction with **more gas molecules** — increasing volume gives more molecules space to move.

**Important note**: if the number of gas molecules is equal before and after the reaction ($\Delta n_g = 0$), a change in pressure **does not affect** the equilibrium position.

#### (3) Concentration Change — Perturbation of Material Proportions

Increasing the concentration of a substance = disrupting the equilibrium concentration of that substance, causing the rate of the reaction that **consumes that substance** to increase, until the concentration ratio at the new equilibrium once again satisfies the equilibrium constant.

$$K_c = \frac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b}$$

The value of $K_c$ is a **constant at a given temperature**. When the concentration of a single substance is changed, the system must adjust the concentrations of all substances to restore the fraction to $K_c$.

#### (4) The Boundary of a Catalyst's Role

Catalysts **simultaneously and equally** lower the activation energies of both forward and reverse reactions, thus proportionally accelerating both forward and reverse rates. They help the system **reach equilibrium faster**, but **do not change the equilibrium position** (i.e., they do not change the equilibrium constant $K_c$ or the equilibrium concentration ratios of substances).

### 6.3.4 The Deep Principles of the Haber Process and Contact Process

These two industrial processes are classic examples of the **trade-off between rate and equilibrium**.

#### The Haber Process

$$\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g) \quad \Delta H = -92 \text{ kJ/mol}$$

**Equilibrium Analysis (Thermodynamics)**:
- Exothermic reaction ($\Delta H < 0$): low temperature favors $\text{NH}_3$ yield (shifts toward exothermic direction)
- $\Delta n_g = 2 - (1+3) = -2$: high pressure favors $\text{NH}_3$ yield (shifts toward direction with fewer gas molecules)

**Rate Analysis (Kinetics)**:
- Low temperature $\rightarrow$ reaction rate is extremely slow; reaching equilibrium takes too long (uneconomical)
- High temperature $\rightarrow$ rate increases, but equilibrium shifts toward the reverse reaction (yield decreases)
- High pressure $\rightarrow$ increases rate and favors yield, but equipment costs and safety risks increase

**The Logic of Condition Selection**:
- **450°C**: a compromise temperature — ensures a sufficiently fast reaction rate while maintaining an acceptable yield (~15% conversion)
- **200 atm**: high pressure pushes equilibrium toward ammonia and also increases rate (but not excessively high to avoid extreme safety risks)
- **Iron catalyst**: lowers $E_a$, accelerates reaching equilibrium, making the reaction feasible at lower temperatures
- **Recycling process**: unreacted $\text{N}_2$ and $\text{H}_2$ are recovered and reused; $\text{NH}_3$ is continuously removed to keep the equilibrium shifting to the right (the Le Chatelier strategy of "removing products")

#### The Contact Process

$$2\text{SO}_2(g) + \text{O}_2(g) \rightleftharpoons 2\text{SO}_3(g) \quad \Delta H = -196 \text{ kJ/mol}$$

**Equilibrium Analysis**:
- Strongly exothermic ($\Delta H = -196 \text{ kJ/mol}$): low temperature favors $\text{SO}_3$ yield
- $\Delta n_g = 2 - (2+1) = -1$: high pressure favors $\text{SO}_3$ yield

**Condition Selection**:
- **450°C**: similar compromise strategy to the Haber process
- **2 atm (low pressure)**: unlike the Haber process, low pressure is used here. Reasons:
  1. Even at atmospheric pressure, the conversion of $\text{SO}_2$ to $\text{SO}_3$ already exceeds 95% (the equilibrium constant at 450°C is already large)
  2. High pressure increases equipment costs with negligible benefit
  3. In the subsequent step, $\text{SO}_3$ is dissolved in $\text{H}_2\text{SO}_4$ to form oleum; continuously removing the product further shifts equilibrium to the right
- **$\text{V}_2\text{O}_5$ catalyst**: lowers activation energy, allowing the reaction to proceed at an acceptable temperature

**Safety considerations**: $\text{SO}_2$ is a toxic gas; $\text{SO}_3$ is highly corrosive. Equipment sealing and safety protection are critical. $\text{SO}_3$ cannot be dissolved directly in water (it forms an acid mist that corrodes equipment); instead, it is dissolved in concentrated sulfuric acid to form oleum.

### 6.3.5 Industrial Catalysts at a Glance (high-frequency exam summary)

| Reaction / process | Catalyst | Key points |
|---|---|---|
| Haber process (ammonia synthesis) | **Iron** (Fe, with small amounts of promoters) | Lowers activation energy so an acceptable rate is maintained at 400–450°C |
| Contact process (SO₂ → SO₃) | **Vanadium(V) oxide** (V₂O₅) | Speeds up oxidation of SO₂ at 450°C |
| Catalytic cracking (long-chain alkanes → short chains) | **Zeolite / aluminosilicate** | Acidic catalytic centres selectively break chains; higher yield than thermal cracking |
| Decomposition of hydrogen peroxide (laboratory demo) | **Manganese(IV) oxide** (MnO₂) | Classic demonstration; MnO₂ is not consumed |
| Catalytic converter in car exhausts | **Platinum / palladium** (Pt / Pd) | CO + NOₓ → CO₂ + N₂, reducing air pollution |
| Hydration of ethene to ethanol (industrial) | **Phosphoric acid** (H₃PO₄ on a diatomite support) | Pairs with the hydration route, complementing fermentation |
| Biological catalysts | **Enzymes** | Highly efficient, specific, work at room temperature and pressure |

**Two iron rules about catalysts** (frequent traps in Papers 1/2):
- A catalyst **does not change the position of equilibrium** (it speeds up forward and reverse reactions equally) → it **does not increase the equilibrium yield**
- A catalyst is **not consumed and can be recovered**; only a small amount is needed (it participates but is regenerated)

---

## 6.4 Redox Reactions — The Universal Language of Electron Transfer

### 6.4.1 The Triple Definition System of Redox

Redox can be understood along the **historical development of concepts** in three levels, each progressively penetrating deeper into the essence:

| Level | Oxidation | Reduction | Scope |
|-------|-----------|-----------|-------|
| **Level 1** (oxygen gain/loss) | Gain of oxygen | Loss of oxygen | Limited to reactions involving oxygen |
| **Level 2** (electron transfer) | Loss of electrons | Gain of electrons | All reactions involving electron transfer |
| **Level 3** (oxidation number change) | Increase in oxidation number | Decrease in oxidation number | **Universal** (covers all cases) |

These three levels are not contradictory; they are **progressively more encompassing** relationships. Level 3 (oxidation numbers) is the most powerful tool because:
1. It does not depend on whether "electron transfer is explicit" — in covalent bond reactions, electrons are not completely transferred, but oxidation numbers can still be assigned
2. It can identify the redox nature of various types of reactions

### 6.4.2 The Complete Rules for Determining Oxidation Numbers

Oxidation Number (Oxidation State) is a **formal charge** assignment tool, not a real charge.

**Rule System**:

**Rule 1**: The oxidation number of an element in its elemental form = $0$. Regardless of the number of atoms in the elemental molecule ($\text{H}_2, \text{O}_2, \text{Fe}, \text{S}_8$), the oxidation number of each atom is $0$.

**Rule 2**: The oxidation number of a monatomic ion = the charge on the ion. e.g., $\text{Na}^+ = +1$, $\text{Cl}^- = -1$, $\text{Mg}^{2+} = +2$.

**Rule 3**: The **sum** of the oxidation numbers of all atoms in a compound = $0$ (electroneutrality principle).

**Rule 4**: The **sum** of the oxidation numbers of all atoms in a polyatomic ion = the charge on the ion.

**Rule 5** (Priority Rules): Certain elements have relatively fixed oxidation numbers in compounds:
- **Fluorine** is always $-1$ (the most electronegative element)
- **Oxygen** is usually $-2$ ($+2$ when combined with fluorine, $-1$ in peroxides)
- **Hydrogen** is usually $+1$ ($-1$ in metal hydrides, e.g., $\text{NaH}$)

**Rule 6**: The highest positive oxidation number of a main group element usually equals its **group number**.

### 6.4.3 Core Mnemonic Framework for Electron Transfer in Redox

$$\text{Loss of Electrons} = \text{Oxidation} \quad (\text{LEO})$$
$$\text{Gain of Electrons} = \text{Reduction} \quad (\text{GER})$$

i.e., **LEO the Lion says GER**.

Expressing electron transfer in **half-reactions**:

**Oxidation half-reaction** (anode):

$$\text{Reduced form} \rightarrow \text{Oxidised form} + ne^-$$

**Reduction half-reaction** (cathode):

$$\text{Oxidised form} + ne^- \rightarrow \text{Reduced form}$$

### 6.4.4 The Essence of Oxidising and Reducing Agents

$$ \text{Oxidising Agent (Oxidant)} + ne^- \rightarrow \text{Reduced Form} $$
$$ \text{Reducing Agent (Reductant)} \rightarrow \text{Oxidised Form} + ne^- $$

An **oxidising agent** is an **electron acceptor** — it itself **gets reduced**. The oxidizing ability of a substance depends on its **tendency to gain electrons**.

A **reducing agent** is an **electron donor** — it itself **gets oxidised**. The reducing ability of a substance depends on its **tendency to lose electrons**.

Key conceptual chain:
- Oxidising agent + electrons $\rightarrow$ reduced product
- Reducing agent $\rightarrow$ oxidised product + electrons
- In a reaction: **the oxidising agent oxidises another substance** and **is itself reduced**; **the reducing agent reduces another substance** and **is itself oxidised**.

$$ \text{Oxidising agent (OA): } \text{OA} \xrightarrow{\text{receives } e^-} \text{reduced} $$
$$ \text{Reducing agent (RA): } \text{RA} \xrightarrow{\text{loses } e^-} \text{oxidised} $$

### 6.4.5 Color Changes of Common Oxidising and Reducing Agents

**Acidified potassium manganate(VII) ($\text{KMnO}_4$ / $\text{H}^+$)**:
- Purple $\text{MnO}_4^- \rightarrow$ colourless $\text{Mn}^{2+}$
- Mn oxidation number decreases from $+7 \rightarrow +2$ (decrease of 5), it is reduced
- Potassium manganate(VII) is a **strong oxidising agent**
- Color change: **purple $\rightarrow$ colourless** is a clear indication that a redox reaction has occurred

**Potassium iodide ($\text{KI}$)**:
- Colourless $\text{I}^- \rightarrow$ yellow-brown $\text{I}_2$
- I oxidation number increases from $-1 \rightarrow 0$ (increase), it is oxidised
- Potassium iodide is a **reducing agent**
- Color change: **colourless $\rightarrow$ yellow-brown** indicates the reaction has occurred

---

## ★ Topic 6 Summary of Core Ideas

The topic of chemical reactions builds a complete system for understanding "how reactions proceed":

| Dimension | Core question | Core answer |
|------|---------|---------|
| **Nature of change** | Physical vs chemical change | Whether chemical bonds are broken/formed |
| **Rate of reaction** | How fast is the reaction? Why? | Collision frequency × fraction of effective collisions, controlled by concentration/temperature/surface area/catalyst |
| **Chemical equilibrium** | How far does the reaction go? What happens when conditions change? | Le Chatelier's principle — the system shifts to counteract the disturbance |
| **Industrial applications** | How are the principles applied in production? | The Haber process (450°C, 200 atm, Fe) and the Contact process (450°C, 2 atm, V₂O₅) demonstrate the engineering wisdom of balancing rate–yield–cost |
| **Redox** | Where do the electrons go? | Oxidation loses electrons, reduction gains electrons; the oxidation number change is the universal criterion |

---

