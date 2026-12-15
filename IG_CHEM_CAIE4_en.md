# Topic 4: Electrochemistry — Deep Principles Expansion

---

## 4.1 Electrolysis

---

### 4.1.1 The Essential Definition and Underlying Principles of Electrolysis
*Syllabus 4.1.1 / 4.1.2 (Core)*

#### What is Electrolysis?

**Electrolysis** is defined as: the process in which an **ionic compound**, when molten or in aqueous solution, undergoes **chemical decomposition** by the passage of an **electric current**.

This definition embodies three key elements:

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

**Core.** The positive terminal of the DC supply connects to the anode and the negative terminal to the cathode. Both electrodes touch the electrolyte. Mobile ions carry charge in a molten salt or an aqueous salt solution.

#### How an External Power Supply Drives Electrolysis

For a non-spontaneous electrochemical reaction, this means that without external energy input the reaction **will not occur**. Electrolysis works precisely by injecting **electrical energy** to overcome this thermodynamic barrier, forcing the reaction to proceed in the "unnatural" direction.

Understood from an energy perspective:

$$\text{Electric Energy Input} \xrightarrow{\text{converts to}} \text{Chemical Energy (stored in products)}$$

This is why electrolysis is a process that **converts electrical energy into chemical energy**.

#### In-Depth Analysis of the Core Components of an Electrolytic Cell

A complete electrolytic cell consists of the following **three indispensable components**:

**(a) Power Supply (DC Source)**

The power supply provides **Direct Current (DC)** (**extension**: 4.1.1 says only "by the passage of an electric current"). Alternating current would reverse the polarity periodically so products would alternate between the electrodes, which is why laboratory and industrial electrolysis use DC.

The power supply establishes a **potential difference** between the two electrodes, measured in volts (V). This potential difference must be **large enough to drive** the electrolysis reaction; otherwise, electrolysis cannot proceed.

**(b) Electrodes**

Electrodes are **conductors** immersed in the electrolyte, typically made of **graphite (carbon)** or **platinum** — both are **inert electrodes** — in this course they supply no ions of their own (unlike a Cu anode) and merely provide the interface for electron transfer; they are **not absolutely unreactive**, since a graphite anode is slowly oxidised to some CO₂ when oxygen is produced (see the appendix).

**Definitions and polarities of the two electrodes**:

| Electrode | Polarity | Reaction Occurring | Electron Flow |
|-----------|----------|-------------------|---------------|
| **Anode** | **Positive (+)** | **Oxidation** | Electrons **leave** the anode, flowing into the external circuit |
| **Cathode** | **Negative (-)** | **Reduction** | Electrons **enter** the cathode, coming from the external circuit |

**An important mnemonic**: In an electrolytic cell, **positive connects to positive, negative connects to negative** — the positive terminal of the power supply connects to the anode (positive) of the electrolytic cell, and the negative terminal of the power supply connects to the cathode (negative).

**(c) Electrolyte**

The electrolyte is the molten or aqueous substance that conducts through mobile ions and undergoes electrolysis. In dilute sulfuric acid the acid supplies mobile ions and water participates in the electrode reactions.


Differences between molten state and aqueous state electrolytes:

| State | Source of Ions | Characteristics |
|-------|---------------|-----------------|
| **Molten** | Pure ionic compound heated until melted | Only the ions of that compound are present; no $\text{H}^+$ and $\text{OH}^-$ |
| **Aqueous** | Ionic compound dissolved in water | Water or the H⁺ or OH⁻ in solution may also participate at the electrodes |

---

**Core.** Start with molten PbBr₂. Pb²⁺ moves towards the cathode, where lead forms. Br⁻ moves towards the anode, where Br₂ forms. The three cases below use inert electrodes such as graphite or platinum.

| Electrolyte | Cathode product and observation | Anode product and observation |
|---|---|---|
| Molten PbBr₂ | Lead, **shiny grey solid** (MS: `grey solid`) | Bromine, red-brown vapour |
| Concentrated aqueous NaCl | Hydrogen, colourless bubbles | Chlorine, yellow-green gas |
| Dilute H₂SO₄ | Hydrogen, colourless bubbles | Oxygen, colourless bubbles |

> Every "observation" cell above must use the scheme's own words: `bubbles` (`0620_s25_ms_42` 3(b)(iii) — that single word carries 1 mark), `(pale) yellow-green` (`0620_m26_ms_42` 3(a)(ii)), `(shiny) grey solid`, `pink solid`. Full table: `IG_CAIE_CHEMISTRY_EXAM_LANGUAGE_bilingual.md` C.11.

**Core electroplating.** The object being plated is the cathode and the electrolyte supplies ions of the coating metal. In a cell with a soluble anode, that anode is made of the coating metal. Electroplating improves appearance or corrosion resistance. See §4.1.8 for a worked setup.

### 4.1.2 The Complete Path of Charge Transfer During Electrolysis
*Syllabus 4.1.8 (Supplement)*

This is the **core mechanism** for understanding electrolysis. The charge transfer in electrolysis is a **closed, complete circuit** with three processes operating at the same time:

#### Electron Flow in the External Circuit (Metal Conductor)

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

Electrons move along one wire from the anode to the positive supply terminal. Along the other wire, electrons move from the negative supply terminal to the cathode. Mobile ions transfer charge inside the electrolyte.

#### Electron Gain and Loss at the Electrode Interfaces (Oxidation and Reduction)

This is where the **chemical changes** of electrolysis actually occur.

**At the Anode — Oxidation Reaction**:

Oxidation takes place at the anode. An electrolyte species or the anode material itself, such as copper in aqueous copper(II) sulfate, can lose electrons.

For example, at an inert anode: 2Cl⁻ → Cl₂ + 2e⁻.

The released electrons move along the wire to the positive supply terminal.

**At the Cathode — Reduction Reaction**:

Reduction takes place at the cathode. A cation or water can gain electrons.

For example, at a cathode: Cu²⁺ + 2e⁻ → Cu.

#### Ion Migration Within the Electrolyte

Inside the molten or aqueous electrolyte, ions undergo **directed movement**:

- **Cations (+)** move toward the **cathode** (because the cathode is negatively charged, opposite charges attract)
- **Anions (-)** move toward the **anode** (because the anode is positively charged)

This ion migration forms the **ionic current** inside the electrolyte, completing the entire circuit.

#### Unified Description of the Complete Loop

Charge transfer in the wires, at the electrodes and in the electrolyte occurs simultaneously.

---

**Supplement check.** Name electrodes X and Y. Add arrows for electrons in both wires and for Na⁺ and Cl⁻ in the melt.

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
<summary>Answer</summary>
<p>X is the cathode and Y is the anode. Electrons move from the negative supply terminal to X along one wire and from Y to the positive supply terminal along the other. Na⁺ moves towards X and Cl⁻ towards Y. Charge transfer occurs simultaneously in the wires, at the electrodes and in the melt.</p>
</details>

### 4.1.3 Product Rules and Their Conditions
*Syllabus 4.1.3 / 4.1.4 (Core)*

Identify the electrolyte as a melt or aqueous solution, then check the electrode material. The rules here start with inert electrodes. With a copper anode in aqueous copper(II) sulfate, consider oxidation of copper itself (see 4.1.7).


#### Cathode Product Rules

Which ions gain electrons depends on their **position in the Reactivity Series** (less reactive metal cations gain electrons more easily),

**General rule**:

Aqueous cathode: $$\text{M}^{n+}(aq) + ne^- \rightarrow \text{M}(s) \qquad \text{or} \qquad 2\text{H}^+(aq) + 2e^- \rightarrow \text{H}_2(g)$$
Molten cathode (**only** the first line): $$\text{M}^{n+}(l) + ne^- \rightarrow \text{M}(l)$$

> The second equation applies to **aqueous solutions only**: molten NaCl gives sodium at the cathode, not hydrogen (`0620_m26_ms_42` 3(d)(ii) M1 = sodium).

That is: at the cathode, either a **metal** is deposited or **hydrogen gas** is evolved.

#### Anode Product Rules

Oxidation occurs at the anode. Which anions lose electrons depends on their **tendency to lose electrons**.

**General rule**:

$2\text{X}^- \rightarrow \text{X}_2 + 2e^- \quad (\text{X} = \text{Cl, Br, I}) \qquad 4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2(g) + 4e^-$
An example at an inert anode is 2Br⁻ → Br₂ + 2e⁻. In some aqueous electrolytes, oxygen forms at the anode. **Concentration decides halogen vs oxygen**: concentrated halide solution -> halogen; dilute solution -> water/OH⁻ is oxidised to O₂ (`0620_s26_ms_41` 5(a)(iv) M2 accepts `(the solution is) dilute`).

That is: at the anode, either a **non-metal element** (such as a halogen) is evolved or **oxygen gas** is evolved.

---

### 4.1.4 Molten State Electrolysis — Analysis of the Simplest Case
*Syllabus 4.1.3(a) / 4.1.5 (Core) + 4.1.11 (Supplement)*

#### Why is the Molten State the Simplest?

When an ionic compound exists in the molten state, the electrolyte contains **only one type of cation and one type of anion** — there are no competing ions. Therefore, product prediction is **most straightforward**:

For example, predict the products of molten magnesium chloride with inert electrodes:

$$\text{Cathode reduction: } \text{Mg}^{2+}(l) + 2e^- \rightarrow \text{Mg}$$

$$\text{Anode oxidation: } 2\text{Cl}^{-}(l) \rightarrow \text{Cl}_2(g) + 2e^-$$

#### Deep Principles of Molten Electrolysis

In the molten state, the ionic compound's crystal lattice has been broken down, the electrostatic attraction between ions has been overcome by thermal energy, and the ions can **move freely**, so they can carry charge through the melt once a voltage is applied.

#### The Nature of Electrode Reactions — Ionic Half-Equations

**Writing order.** Write the actual reactant and product, balance atoms, then add electrons to balance charge.

> **Where the 2–3 marks come from**: M1 = the species given in the question plus the electron on the correct side (`0620_w23_ms_42` 4(b)(ii): `M1 any negative Cl species losing electron(s)`; `0620_s24_ms_41` 3(c)(ii): `M1 H⁺ + e⁻ on left hand side`); M2 = the whole equation correct; M3 = charge and atoms balanced. **State symbols cost nothing if omitted**: `IGNORE state symbols` (`0620_s26_ms_41` 5(a)(iii)) unless the question says Include state symbols. That scheme also allows `ALLOW multiples` and `SALVAGE MARK ALLOW 1 mark for 2H⁺ → H₂ − 2e⁻`. Make Br₂ from 2Br⁻ and place 2e⁻ on the right to give net charge −2 on both sides. To make Pb from Pb²⁺, put 2e⁻ on the left so both sides have net charge zero.


Reactions occurring at each electrode can be represented by **ionic half-equations**. These equations must satisfy:

1. **Conservation of mass**: equal numbers and types of atoms on both sides
2. **Conservation of charge**: equal total charge on both sides
3. **Electrons written explicitly on the correct side**, matching the charge balance

**General forms of half-equations**:

Cathode (reduction half-equation):

$$\text{Ox} + ne^- \rightarrow \text{Red}$$

Anode (oxidation half-equation):

$$\text{Red} \rightarrow \text{Ox} + ne^-$$

Here, Ox represents the oxidised form and Red represents the reduced form.

---

**Core check.** Predict the two electrode products when molten ZnO is electrolysed with inert electrodes.

<details class="note">
<summary>Answer</summary>
<p>Zinc forms at the cathode and oxygen at the anode. Start by identifying Zn²⁺ and O²⁻. If asked to write the half-equations, first write the product formulae Zn and O₂, then balance atoms and charge.</p>
</details>

### 4.1.5 Aqueous Electrolysis — Deep Principles of Competitive Reactions
*Syllabus 4.1.3(b)(c) (Core) + 4.1.10 (Supplement)*

**Prediction sequence.** Identify melt or solution, check electrode materials, list candidate reactions for each electrode, then consider concentration and metal reactivity relative to hydrogen. See Topic 9 for the reactivity series.


#### Why is Aqueous Electrolysis More Complex?

When an ionic compound dissolves in water, besides the cations and anions provided by the compound itself, the electrolyte also contains **ions from water**:

$$\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq)$$

Water can react directly at electrodes. H⁺ in acidic solution and OH⁻ in alkaline solution can also take part in the electrode reactions.

#### The Principle of Cathode Discharge Order

Reduction at the cathode may deposit a metal or produce hydrogen. **When hydrogen is formed, write H⁺ gaining electrons by default**: $2\text{H}^+ + 2e^- \rightarrow \text{H}_2$.
> Mark-scheme wording: `0620_s24_ms_41` 3(c)(ii) M1 is literally `H⁺ + e⁻ on left hand side` (`0620_s25_ms_22` Q11 is also keyed to the H⁺ version). The water version `2H₂O + 2e⁻ → H₂ + 2OH⁻` is only for when the question has already given H₂O/OH⁻ **or** that paper explicitly allows it (`0620_s26_ms_41` 5(a)(iii) accepts it as a `Special case`). Do not treat it as the standard neutral-solution answer.

A qualitative analysis can be derived from the **Reactivity Series**:

$$\text{The more reactive the metal, the harder it is for its cation to gain electrons}$$

This is because highly reactive metals (such as K, Na) lose electrons very easily to form cations; the reverse process — the cation regaining electrons — is correspondingly **extremely difficult**.



**Key conclusions**:

- In the course model, ions of metals less reactive than hydrogen, such as copper or silver, can be reduced to the metal at the cathode.
- When the aqueous solution contains ions of a metal more reactive than hydrogen, such as sodium, potassium, calcium or magnesium, hydrogen is typically formed and the metal ions remain in solution.

#### The Principle of Anode Discharge Order

At the anode, various anions compete to lose electrons. **Whichever can lose electrons more easily discharges first**.

For oxyanions (such as $\text{SO}_4^{2-}, \text{NO}_3^-$), their structures are very **stable** and extremely difficult to oxidise. In the course examples with inert electrodes, oxygen forms through the oxidation of water or $\text{OH}^-$:

$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$

**Anode products with inert electrodes**

**Key conclusions**:

- Concentrated aqueous NaCl gives chlorine at an inert anode. Dilute aqueous NaCl gives oxygen in the syllabus model.
- Oxyanions ($\text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}$ etc.) are very difficult to discharge, and oxygen forms at the inert anode in these examples.


#### Three forms of the same salt

Use inert electrodes in all three cases. Identify the form first and predict the two products separately.

| Form of NaCl | Cathode | Anode |
|---|---|---|
| Molten | Na | Cl₂ |
| Dilute aqueous | H₂ | O₂ |
| Concentrated aqueous | H₂ | Cl₂ |

In the course examples Na, K and Mg are more reactive than hydrogen, while Cu and Ag are less reactive. In aqueous NaCl, water can be reduced at the cathode and hydrogen forms. Changing from dilute to concentrated NaCl changes the anode product in the course model. Hydrogen still forms at the cathode.

**Half-equations and solution conditions.** For hydrogen in acid, write 2H⁺ + 2e⁻ → H₂. To show the direct reduction of water and formation of hydroxide in neutral or alkaline solution, write 2H₂O + 2e⁻ → H₂ + 2OH⁻. Oxygen formation at the anode is often written 4OH⁻ → 2H₂O + O₂ + 4e⁻. In acid it can also be written 2H₂O → O₂ + 4H⁺ + 4e⁻, which is useful when adding half-equations. To convert the hydroxide form to the acidic form, add H⁺ to both sides, combine H⁺ and OH⁻ to make water, and cancel water. Follow the species and conditions specified in the question.

**Supplement check.** Predict both electrode products for dilute aqueous KCl and for concentrated aqueous KBr with graphite electrodes in the course model. For dilute KCl, give the anode half-equation using OH⁻.

<details class="note">
<summary>Answer</summary>
<p>Dilute KCl gives H₂ at the cathode and O₂ at the anode: 4OH⁻ → 2H₂O + O₂ + 4e⁻. Concentrated KBr gives H₂ at the cathode and Br₂ at the anode. K⁺ remains in solution in both cases.</p>
</details>

### 4.1.6 In-Depth Theoretical Analysis of Typical Electrolysis Systems
*Syllabus 4.1.3 (Core) + 4.1.9 (Supplement)*

#### Molten PbBr₂ Electrolysis

**Electrolyte**: pure molten $\text{PbBr}_2$

**Ions present**: $\text{Pb}^{2+}$ (cation) and $\text{Br}^-$ (anion)

**Cathode reaction** — $\text{Pb}^{2+}$ gains electrons and is reduced to lead metal:

$$\text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l)$$

**Observation**: a **shiny grey solid** deposits at the cathode (answer `(shiny) grey solid`).
> `0620_w23_ms_42` 4biv accepts exactly `(shiny) grey AND solid`. Even though the melt is above lead's melting point, do **not** put molten/liquid in the answer line. Writing $\text{Pb}(l)$ in the half-equation is a separate matter — that describes the phase at the electrolysis temperature.

**Anode reaction** — $\text{Br}^-$ loses electrons and is oxidised to bromine molecules:

$$2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^-$$

**Observation**: a red-brown toxic gas (bromine vapour) is produced at the anode.

**Overall equation**:

$$\text{PbBr}_2(l) \xrightarrow{\text{electrolysis}} \text{Pb}(l) + \text{Br}_2(g)$$

This is a typical **competition-free** electrolysis case; the products are completely predictable.

#### Concentrated NaCl Solution Electrolysis

**Electrolyte**: concentrated $\text{NaCl}(aq)$

**Ions present**:
- From NaCl: $\text{Na}^+$, $\text{Cl}^-$
- From water: $\text{H}^+$, $\text{OH}^-$

**Cathode candidates**: deposition of sodium metal or reduction of water to form hydrogen.

According to the reactivity series, Na is far above H, so water is reduced to hydrogen at the cathode.

**Actual cathode reaction**:

$$2\text{H}_2\text{O}(l) + 2e^- \rightarrow \text{H}_2(g) + 2\text{OH}^-(aq)$$

**Observation**: colourless bubbles (hydrogen) at the cathode.

**Anode competition**: $\text{Cl}^-$ vs $\text{OH}^-$

In the course model for concentrated brine with inert electrodes, chloride is oxidised at the anode.

**Actual anode reaction**:

$$2\text{Cl}^-(aq) \rightarrow \text{Cl}_2(g) + 2e^-$$

**Observation**: yellow-green gas (chlorine) at the anode.

**Remaining solution**: Water reduction produces OH⁻ at the cathode, and Na⁺ remains in solution. In a cell with the anode and cathode products separated, sodium hydroxide solution can be collected. Add the half-equations and cancel the electrons to obtain the overall equation.

**Overall equation**:

$$2\text{NaCl}(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} \text{H}_2(g) + \text{Cl}_2(g) + 2\text{NaOH}(aq)$$

#### Dilute H₂SO₄ Solution Electrolysis

**Electrolyte**: dilute $\text{H}_2\text{SO}_4(aq)$

**Ions present**:
- From H₂SO₄: $\text{H}^+$, $\text{SO}_4^{2-}$
- From water: $\text{H}^+$, $\text{OH}^-$

**Cathode reaction**: $\text{H}^+$ gains electrons and is reduced to hydrogen:

$$2\text{H}^+(aq) + 2e^- \rightarrow \text{H}_2(g)$$

**Anode reaction**: Water is oxidised to oxygen and H⁺. This form is convenient for adding the half-equations in acidic solution.

$$2\text{H}_2\text{O}(l) \rightarrow \text{O}_2(g) + 4\text{H}^+(aq) + 4e^-$$

**Observation**: hydrogen bubbles at the cathode, oxygen bubbles at the anode. The gas volume ratio is $2:1$ ($\text{H}_2:\text{O}_2$), consistent with the composition of water.

Double the cathode equation and add it to the anode equation. The 4e⁻ and 4H⁺ cancel. At the same temperature and pressure the gas volume ratio equals the coefficient ratio.

**Overall equation**:

$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$

Note that in this overall equation **$\text{H}_2\text{SO}_4$ is not actually consumed** — it only serves to **increase the conductivity** of the solution (pure water conducts almost no electricity because of its extremely low ion concentration).

#### CuSO₄ Solution Electrolysis (Inert Electrodes)

**Electrolyte**: $\text{CuSO}_4(aq)$

**Ions present**:
- From CuSO₄: $\text{Cu}^{2+}$, $\text{SO}_4^{2-}$
- From water: $\text{H}^+$, $\text{OH}^-$

**Cathode competition**: $\text{Cu}^{2+}$ vs $\text{H}^+$

Cu lies below H in the reactivity series, so $\text{Cu}^{2+}$ gains electrons more easily than $\text{H}^+$ and discharges first.

**Actual cathode reaction**:

$$\text{Cu}^{2+}(aq) + 2e^- \rightarrow \text{Cu}(s)$$

**Observation**: a **pink solid** of copper deposits on the cathode; the blue colour of the solution gradually fades.
> The scheme wording is **pink** (`0620_w24_ms_41` 3(e)(iv) = `pink AND solid`; the question paper `0620_w24_qp_43` itself writes `pink-brown solid`). Avoid purple-red.

**Anode competition**: $\text{SO}_4^{2-}$ vs $\text{OH}^-$

Sulfate is a spectator ion in these conditions; **OH⁻ from water is oxidised at the inert anode**.

**Actual anode reaction (write this one)**:

$$4\text{OH}^-(aq) \rightarrow 2\text{H}_2\text{O}(l) + \text{O}_2(g) + 4e^-$$

> **Mark-scheme wording**: `0620_s25_ms_42` 3(b)(iv) awards its three marks on this equation — M1 = `any negatively charged OH species losing electrons`, or `H₂O + O₂ as only products on RHS`; `0620_w24_ms_43` 2(b)(ii) M1 is `OH⁻ AND e⁻`. With the H⁺ version the OH⁻ condition for M1 is not met. **Default to the OH⁻ form for this system.**

Use the equivalent form below only if the question has already given H⁺ **or** you need an acidic overall equation:

$$2\text{H}_2\text{O}(l) \rightarrow \text{O}_2(g) + 4\text{H}^+(aq) + 4e^-$$

**Observation**: colourless bubbles (oxygen) at the anode. Mark point: **bubbles** (`0620_s25_ms_42` 3(b)(iii), 1 mark for that word alone).

Double the cathode equation and add the anode equation to cancel 4e⁻. The anode consumes OH⁻ (equivalent to producing H⁺), which explains the increase in acidity.

**Overall equation**:

$$2\text{CuSO}_4(aq) + 2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{Cu}(s) + \text{O}_2(g) + 2\text{H}_2\text{SO}_4(aq)$$

Note: $\text{H}_2\text{SO}_4$ gradually forms in the solution, so the solution becomes more acidic.

---

### 4.1.7 The Core Difference Between Active and Inert Electrodes
*Syllabus 4.1.9 (Supplement)*

| Aqueous CuSO₄ | Cathode | Anode | Solution |
|---|---|---|---|
| Graphite electrodes | **Pink copper** deposits (MS: `pink AND solid`), mass increases | Bubbles of oxygen | Blue colour fades |
| Copper electrodes | Copper deposits and mass increases | Copper dissolves and mass decreases | Blue colour remains approximately constant in the ideal case |

With copper electrodes, 2 mol of electrons transferred corresponds to 1 mol of copper dissolving at the anode and 1 mol depositing at the cathode.


#### Inert Electrodes

Inert electrodes **do not participate in chemical reactions**; they only provide a surface for electron exchange. Typical materials:

- **Graphite / carbon**: layered structure, conducts electricity, commonly treated as inert in the course examples
- **Platinum**: noble metal, extremely stable, reusable, but expensive

With inert electrodes, the anode product comes from the **electrolyte's anions** or **water's $\text{OH}^-$**.

#### Active Electrodes — The Copper Electrode Example

Active electrodes **themselves participate in chemical reactions**. The most typical example is electrolysing $\text{CuSO}_4$ solution with **copper electrodes**.

**What happens at each electrode**:

**Cathode**: as with inert electrodes, $\text{Cu}^{2+}$ gains electrons and deposits copper:

$$\text{Cu}^{2+}(aq) + 2e^- \rightarrow \text{Cu}(s)$$

The cathode mass **increases**.

**Anode**: the copper electrode itself is **oxidised**, rather than the anions in solution discharging:

$$\text{Cu}(s) \rightarrow \text{Cu}^{2+}(aq) + 2e^-$$

The anode mass **decreases** (copper gradually dissolves into the solution).

**Core principle**:

When an active metal (such as Cu) is used as the anode, the metal's own tendency to lose electrons is **far greater** than that of the anions to discharge. Therefore, the anode metal **actively dissolves** into the solution, supplying ions.

**Important conclusion**: with active electrodes, the **metal electrode itself is consumed** at the anode, while the concentration of metal ions in solution **stays approximately constant in this model** (the $\text{Cu}^{2+}$ dissolving from the anode exactly replenishes the $\text{Cu}^{2+}$ deposited at the cathode). This is the principle behind copper plating with a soluble copper anode.

**Try it｜Change just one electrode (Supplement).** Aqueous CuSO₄ is electrolysed with a graphite anode and a copper cathode. In a second run, only the anode is replaced with copper. State what is common to the cathodes, predict what differs at the anode and in the solution, and give the two anode half-equations.

<details class="note">
<summary>Answer</summary>
<p>Copper deposits on both cathodes and their mass increases. As the cathodes are already copper, weighing them before and after can help confirm deposition. In the first run, oxygen forms at the graphite anode: 2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻. The solution becomes paler as Cu²⁺ is removed. In the second run, the copper anode loses mass: Cu(s) → Cu²⁺(aq) + 2e⁻. In the ideal case, copper ions formed at the anode replace those used at the cathode, so the blue colour stays approximately constant.</p>
</details>

---

### 4.1.8 The Complete Theory of Electroplating
*Syllabus 4.1.6 / 4.1.7 (Core)*

#### The Purpose and Principle of Electroplating

**Electroplating** is a process that uses electrolysis to coat the surface of one metal object with a **thin layer of another metal**.

**Purposes**:
1. **Improve appearance** (e.g. gold- or silver-plating for decoration)
2. **Improve corrosion resistance** (e.g. chromium- or zinc-plating to protect the base metal from oxidation)
3. **Increase wear resistance** (e.g. chromium-plating for a harder surface) — **extension**: 4.1.6 lists only "improve appearance + resistance to corrosion"; answer with those two

#### The Construction of an Electroplating Cell

**Copper-plating example.** Connect the steel object to the negative terminal and a copper strip to the positive terminal. Use an electrolyte containing Cu²⁺, such as aqueous copper(II) sulfate. The table describes the course model with a soluble metal anode.


An electroplating cell is a **special electrolytic cell** whose design exploits the principle of active electrodes:

| Component | Material | Role |
|------|------|------|
| Cathode | **The object to be plated** (e.g. iron spoon, steel article) | The coating metal deposits on its surface |
| Anode | **The coating metal** (pure metal, e.g. Cu or Ag) | Continuously dissolves, replenishing the metal ions in solution |
| Electrolyte | **A soluble salt solution of the coating metal** | Supplies the cations of the coating metal |

#### The Microscopic Process of Electroplating

**Anode process** (coating metal dissolves):

$$\text{M}(s) \rightarrow \text{M}^{n+}(aq) + ne^-$$

The anode's coating metal atoms lose electrons and enter the solution as cations.

**Cathode process** (coating metal deposits):

$$\text{M}^{n+}(aq) + ne^- \rightarrow \text{M}(s)$$

The $\text{M}^{n+}$ ions in solution gain electrons on the surface of the object being plated, being reduced to metal atoms that deposit uniformly as the coating.

---

**Core check.** Electroplate a copper spoon with silver in a cell with a soluble anode. Choose the anode material, the object at the cathode and a suitable electrolyte.

<details class="note">
<summary>Answer</summary>
<p>Use silver at the positive anode and the copper spoon at the negative cathode. Use a solution containing Ag⁺, such as aqueous silver nitrate.</p>
</details>

### 4.1.9 The Deep Connection Between Electrode Reactions and Redox
*Syllabus 4.1.11 (Supplement); "conjugate redox pairs" is an extension*

#### Oxidation and Reduction in Electrolysis

The reactions at each electrode of an electrolytic cell correspond precisely to the redox concepts:

| | Anode (+) | Cathode (−) |
|---|---|---|
| **Reaction type** | **Oxidation** | **Reduction** |
| **Electron behaviour** | Loses electrons | Gains electrons |
| **Oxidation number change** | Oxidation number **increases** | Oxidation number **decreases** |

#### Conjugate Redox Pairs

> **Extension (A-level content, not required by 0620).**

**Optional background.** See Topic 6 for oxidation numbers. When Cu²⁺ gains electrons to form Cu, its oxidation number falls from +2 to 0.


Each half-reaction involves a **conjugate redox pair**:

$$\text{Ox} + ne^- \rightleftharpoons \text{Red}$$

For example:

$$\text{Cu}^{2+} + 2e^- \rightleftharpoons \text{Cu}$$
$$\text{--- Redox pair: Cu}^{2+} \text{ (oxidised form)}, \text{Cu} \text{ (reduced form)}$$

$$2\text{Cl}^- \rightleftharpoons \text{Cl}_2 + 2e^-$$
$$\text{--- Redox pair: Cl}_2 \text{ (oxidised form)}, \text{Cl}^- \text{ (reduced form)}$$

---

## 4.2 Hydrogen–Oxygen Fuel Cells

### 4.2.1 The Fundamental Principle of a Fuel Cell — Direct Conversion of Chemical Energy into Electrical Energy
*Syllabus 4.2.1 (Core)*

A hydrogen–oxygen fuel cell uses hydrogen and oxygen to generate electricity. Water is the only chemical product. Its overall reaction is the reverse of water electrolysis.

~~~text
             e− ----------[ load ]---------->
        (−) anode                       cathode (+)
    H2 ----> |    ion-conducting medium     | <---- O2
             |                               | ----> H2O
~~~
The figure shows a proton-exchange membrane fuel cell. Oxidation occurs at the anode and reduction at the cathode. These names apply to electrolytic cells too.


#### The Overall Reaction of a Hydrogen-Oxygen Fuel Cell

The **overall reaction** of a hydrogen-oxygen fuel cell is remarkably simple — it is essentially the **reverse of the electrolysis of water**, carried out in a controlled manner:

$$\boxed{2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(l)}$$

But behind this seemingly simple overall reaction, inside the fuel cell it is separated into two spatially distinct half-reactions, forcing electrons to travel through the external circuit, thereby **generating a usable electric current**.

#### Fuel Cells vs. Electrolytic Cells: A Reversible Relationship

An electrolytic cell and a fuel cell are **reverse processes** of each other in the direction of energy conversion:

$$\text{Electrolytic cell: } \text{Electrical Energy} \rightarrow \text{Chemical Energy}$$

$$\text{Fuel cell: } \text{Chemical Energy} \rightarrow \text{Electrical Energy}$$

$$2\text{H}_2\text{O}(l) \xrightarrow{\text{electrolysis}} 2\text{H}_2(g) + \text{O}_2(g)$$

---

### 4.2.2 Fuel Cells vs. Gasoline/Petrol Engines — A Multi-Dimensional Deep Comparison
*Syllabus 4.2.2 (Supplement)*

**Supplement check.** Give one advantage and one drawback of a hydrogen–oxygen fuel cell compared with a petrol engine. Which claim still holds if the hydrogen is made from fossil fuel?

<details class="note">
<summary>Answer</summary>
<p>At the point of use the only chemical product is water, so the cell releases no direct CO₂. Hydrogen can be difficult to store or transport, or refuelling may be limited. Producing the hydrogen may emit CO₂, while the cell itself still produces only water.</p>
</details>

#### Energy Efficiency Comparison

**Gasoline/Petrol Engine**:

Gasoline engines operate on a **heat engine** cycle, so a large part of the fuel's energy is lost as waste heat:

**Fuel Cell**:

Fuel cells convert chemical energy directly into electrical energy, **bypassing the intermediate thermal energy step**, so they waste far less energy as heat.


#### Environmental Impact Comparison

| Aspect | Petrol Engine | Hydrogen-Oxygen Fuel Cell |
|--------|---------------|---------------------------|
| **Direct products** | $\text{CO}_2, \text{H}_2\text{O}, \text{NO}_x, \text{CO}$, unburned hydrocarbons | **$\text{H}_2\text{O}$ only** |
| **Greenhouse gases** | Large amounts of $\text{CO}_2$ emitted | No direct CO₂ emissions at point of use |
| **Air pollutants at point of use** | $\text{NO}_x$ (photochemical smog), $\text{CO}$ (toxic), particulates | **Zero** |
| **Acid-rain emissions at point of use** | $\text{NO}_x$ and $\text{SO}_2$ (if sulfur-containing fuel) | **Zero** |

#### Practical Application Challenges

**Disadvantages of Fuel Cells**:

1. **Difficulty in hydrogen storage and transport**

    Hydrogen has low density at r.t.p. (2 ÷ 24 ≈ 0.083 g dm⁻³). Storage options include
    - **High-pressure compression**
    - **Cryogenic liquefaction** (-253°C)
    - **Metal hydride storage**
    
    Storage imposes design and cost trade-offs, including added mass or energy use.

2. **Energy cost of hydrogen production**

    Currently, most industrial hydrogen comes from **steam methane reforming** (natural gas reforming):

    $$\text{CH}_4 + \text{H}_2\text{O} \rightarrow \text{CO} + 3\text{H}_2$$ (**background, not required**: no paper in the archive asks you to write a reforming equation; the mark points for the disadvantage question are the storage and refuelling-station items below)

    Steam reforming uses fossil fuel. Subsequent water-gas shift converts CO and steam into more hydrogen and $\text{CO}_2$. Electrolysis powered by low-carbon electricity can produce low-emissions hydrogen — life-cycle emissions depend in part on how that electricity is generated.

3. **Catalyst cost**

    Platinum (Pt) catalysts are extremely expensive and are easily poisoned by $\text{CO}$ (if the hydrogen contains $\text{CO}$ impurities).

4. **Lack of infrastructure** — few hydrogen refuelling stations; the availability of stations affects where the vehicles can be used (MS wording: `fewer (hydrogen) filling stations`, `0620_w24_ms_41` 5(a)(ii)). The same scheme also accepts `hydrogen needs to be stored at high pressure`, `hydrogen hard to store`, `heavy tanks needed to store hydrogen` and `less efficient`.


**Disadvantages of Petrol Engines**: Non-renewable, pollutant emissions, low efficiency, depletion of fossil fuels.

---

### 4.2.3 A Deep Unified Perspective on Electrolysis and Fuel Cells
*Syllabus No separate clause: background understanding*

#### Symmetry Between Electrolytic Cells and Fuel Cells

| Property | Electrolytic Cell | Fuel Cell |
|----------|------------------|-----------|
| **Energy conversion** | Electrical → Chemical | Chemical → Electrical |
| **Reaction spontaneity** | Non-spontaneous | Spontaneous |
| **Electrode polarities** | Anode (+), Cathode (-) | Anode (-), Cathode (+) |
| **Anode reaction** | Oxidation, e.g. Cu → Cu²⁺ + 2e⁻ at a copper anode in CuSO₄(aq) | Oxidation of fuel |
| **Cathode reaction** | Reduction of a cation or water | Reduction (oxygen reduction) |
| **External power source** | Required | Not required (it is itself a power source) |

### 4.2.4 Core Summary of Electrolysis and Electrochemistry
*Syllabus Chapter summary, no clause*

Electrolysis and fuel cells are two sides of the same coin in electrochemistry, unified by the fundamental process of **electron transfer at the electrode interface**:

$$\boxed{\text{Electrochemistry Core} \rightarrow \text{Electron transfer between electrodes and ions}}$$

#### List of Five Core Concepts

1. **The essence of electrolysis**: Electrical energy drives non-spontaneous chemical reactions to achieve material decomposition
2. **Charge passes through three parts at once**: electrons in the wires, electron transfer at the electrodes, and ion migration through the electrolyte
3. **Predicting products**: identify melt or solution and electrode material first. Then consider metal reactivity or halide concentration at the appropriate electrode.
4. **The role of electrode materials**: Inert electrodes only provide the interface; active electrodes participate in reactions (anode dissolution)
5. **Fuel cells**: The overall reaction reverses water electrolysis. chemical energy is directly converted to electrical energy, with water as the only product

#### Unified Framework of Energy Conversion in Electrochemistry

$$
\begin{aligned}
\text{Electrolytic Cell} &: \quad \text{Electrical Energy} \rightarrow \text{Chemical Energy} \\
\text{Fuel Cell} &: \quad \text{Chemical Energy} \rightarrow \text{Electrical Energy} \\
\text{Electroplating Cell} &: \quad \text{Electrical Energy} + \text{Anode Metal} \xrightarrow{\text{deposition}} \text{Cathode Coating}
\end{aligned}
$$

These three types of electrochemical devices form a complete electrochemical system. They share the same fundamental physicochemical principles — **electron transfer at an electrode interface** — differing only in their direction of application and form of energy conversion.

## Paper 2 / Paper 4 Question Types

> Derived from the 0620 (2026–2028) learning outcomes — a map of question **types**, not real questions.

| Paper 2 (MCQ) | Paper 4 (structured) |
| --- | --- |
| Define electrolysis; anode, cathode, electrolyte | Describe the transfer of charge: electrons in the wire, gain and loss at the electrodes, ion movement in the electrolyte |
| Predict the products from a molten binary compound | Electrolysis of molten PbBr₂: products and observations |
| Predict the products from aqueous solutions (dilute and concentrated halides) | Brine (conc. NaCl) and dilute H₂SO₄ with inert electrodes: products and observations |
| Metal or hydrogen at the cathode, non-metal at the anode | Electrolysis of CuSO₄ with carbon electrodes and with copper electrodes |
| Electroplating: why it is done | Describe how metals are electroplated, and why |
| Hydrogen–oxygen fuel cell: the only product is water | Advantages and disadvantages of H₂–O₂ fuel cells compared with petrol engines |
| — | Write ionic half-equations for the reactions at the anode and at the cathode |

---


---
---
## Appendix: Key Experimental Procedures for Electrochemistry

### A. Electrolysis of Copper(II) Sulfate Solution

**Aim**: observe the changes at the anode and cathode during the electrolysis of $\text{CuSO}_4$ solution and verify the discharge-order rules.

**Apparatus**: DC power supply, wires, graphite electrodes (inert) ×2, 250 mL beaker, $\text{CuSO}_4(aq)$ (about 0.5 mol/dm³), crocodile clips

**Procedure and observations**:

| Step | Operation | Observation | Principle |
|------|------|------|------|
| 1 | Insert the two graphite electrodes into the $\text{CuSO}_4$ solution and switch on the DC supply (about 6 V), collecting a sample of the anode gas during electrolysis | A **pink solid** gradually appears on the cathode; **bubbles** appear at the anode (mark point is often just `bubbles`) | $\text{Cu}^{2+} + 2e^- \rightarrow \text{Cu}(s)$ (cathode reduction); $4\text{OH}^- \rightarrow 2\text{H}_2\text{O} + \text{O}_2 + 4e^-$ (anode oxidation) |
| 2 | After electrolysing for a while, switch off and remove the cathode | The cathode is coated with a **pink layer of copper** (MS: pink) | The deposition of copper proves $\text{Cu}^{2+}$ is reduced at the cathode |
| 3 | Test a collected sample of the anode gas with a **glowing splint** | The splint **relights** | Confirms that the gas produced at the anode is oxygen |
| 4 | Observe the colour of the solution | The blue colour **fades gradually** | $\text{Cu}^{2+}$ concentration falls as it is deposited |

### B. Electrolysis of Water (Dilute Sulfuric Acid)

**Aim**: verify the 2 : 1 volume ratio of hydrogen to oxygen produced from water, from which the mass ratio H : O = 1 : 8 can be deduced.

**Apparatus**: Hoffman voltameter (or substitute: DC supply, graphite electrodes, trough of dilute $\text{H}_2\text{SO}_4$, two inverted test tubes filled with solution)

**Key steps**:
1. Add a little dilute $\text{H}_2\text{SO}_4$ (or $\text{NaOH}$) to the water — pure water conducts almost no electricity; the electrolyte enhances conductivity
2. Switch on the DC supply (about 6–12 V) and observe bubbling at both electrodes
3. Cathode (negative): about **twice** the collected gas volume as at the anode, when compared at the same temperature and pressure — the gas is $\text{H}_2$
4. Anode (positive): about half the volume of the cathode — the gas is $\text{O}_2$

**Gas tests**:
- Hold a lighted splint at the gas collected at the cathode → **squeaky pop** (hydrogen)
- Hold a glowing splint at the gas collected at the anode → **relights** (oxygen)

**Explanation of the 2:1 volume ratio**: the water molecule is $\text{H}_2\text{O}$; every 2 water molecules electrolysed produce 2 $\text{H}_2$ molecules and 1 $\text{O}_2$ molecule:

$$2\text{H}_2\text{O}(l) \rightarrow 2\text{H}_2(g) + \text{O}_2(g)$$

**Common sources of error**:
- Oxygen is slightly more soluble in water than hydrogen, so the collected $\text{O}_2$ volume is slightly below the theoretical value
- The anode may produce a little $\text{CO}_2$ (if carbon electrodes are used, carbon can be oxidised by $\text{O}_2$)
- If $\text{NaCl}$ is used instead of $\text{H}_2\text{SO}_4$ to enhance conductivity, the anode produces $\text{Cl}_2$ rather than $\text{O}_2$, provided enough NaCl is added to make the chloride concentration high

**Try it｜Separate observation, identification and error.** The electrolysis of dilute sulfuric acid yields 23.6 cm³ of colourless gas at the cathode and 11.0 cm³ at the anode. Give the observations in the gas tests. Calculate the measured volume ratio and suggest why it might differ from 2:1.

<details class="note">
<summary>Answer</summary>
<p>The cathode gas gives a squeaky pop with a lighted splint: it is hydrogen. The anode gas relights a glowing splint: it is oxygen. The measured H₂:O₂ ratio is about 2.15:1. If a greater fraction of oxygen than hydrogen dissolves in the liquid, the measured ratio is higher than 2:1.</p>
</details>

### C. Electrolysis of Molten Lead(II) Bromide (Demonstration)

**Teacher demonstration and observation only.** The demonstration involves lead compounds, hot molten material and toxic bromine vapour. It requires a suitably equipped and ventilated school laboratory and appropriate chemical handling.


**Aim**: demonstrate the electrolysis of a molten ionic compound and verify that ions can move freely and conduct electricity in the molten state.

**Apparatus**: crucible, heater (or Bunsen burner), graphite electrodes ×2, DC supply, wires, solid $\text{PbBr}_2$

**Key points**:
1. Heat solid $\text{PbBr}_2$ in a crucible until it melts (melting point about 373°C)
2. Insert the graphite electrodes into the molten $\text{PbBr}_2$ and switch on the DC supply
3. Cathode (negative): a **shiny grey solid** appears (lead is dense and sinks to the bottom; answer `grey solid`, see `0620_w23_ms_42` 4biv)
4. Anode (positive): a **red-brown gas** is produced (bromine vapour, toxic! — must be done in a fume cupboard)

**Safety note**: this experiment involves toxic bromine vapour and high temperatures and is usually a teacher demonstration. Bromine is strongly pungent and corrosive — a fume cupboard is essential.

$$ \text{Pb}^{2+}(l) + 2e^- \rightarrow \text{Pb}(l) \quad \text{(cathode)} $$

$$ 2\text{Br}^-(l) \rightarrow \text{Br}_2(g) + 2e^- \quad \text{(anode)} $$

---