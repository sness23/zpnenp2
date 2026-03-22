# Logic, Proof Complexity & Subset Sum

## Propositional Encodings

### Subset Sum as SAT

Encode $\sum a_i x_i = t$ as a Boolean formula:

**Approach 1: Binary addition circuits.** Build a circuit that computes $\sum a_i x_i$ using binary adders, then compare with $t$.

- Number of variables: $O(n \log(\sum a_i))$
- Number of clauses: $O(n \log(\sum a_i))$

**Approach 2: Totalizer encoding.** For small $a_i$, use unary encoding with sequential counters.

**Approach 3: BDD-based encoding.** Build an ordered binary decision diagram for $\sum a_i x_i = t$, then convert to CNF.

### Cardinality Constraints

The special case $a_i = 1$: $\sum x_i = k$ (**cardinality constraint**).

**Encodings:**
- **Sequential counter** (Sinz, 2005): $O(nk)$ clauses
- **Parallel counter** (binary tree): $O(n \log n)$ clauses
- **Sorting network** (Eén-Sörensson): $O(n \log^2 n)$ clauses

## Proof Complexity

### Proof Systems

A **proof system** for a language $L$ is a polynomial-time verifiable relation $P(x, \pi)$:
- **Completeness:** $x \in L \implies \exists \pi\, P(x, \pi) = 1$
- **Soundness:** $x \notin L \implies \forall \pi\, P(x, \pi) = 0$

**Proof complexity** studies the minimum proof length $|\pi|$ in various proof systems.

### Cook's Program

**Goal:** Prove NP $\neq$ co-NP by showing superpolynomial lower bounds on proof length in increasingly powerful proof systems.

**Hierarchy of proof systems:**

$$\text{Resolution} \subset \text{Cutting Planes} \subset \text{Frege} \subset \text{Extended Frege}$$

**Known lower bounds:**

| System | Best Lower Bound | Subset Sum Relevant? |
|--------|-----------------|---------------------|
| Resolution | $2^{\Omega(n)}$ for PHP | Not directly |
| Cutting Planes | $2^{\Omega(n^{1/3})}$ for random | **Yes** |
| Bounded-depth Frege | $2^{n^{\Omega(1)}}$ for PHP | Indirectly |
| Frege | No superpolynomial known | Open |
| Extended Frege | No superpolynomial known | Open |

### Cutting Planes and Subset Sum

**Cutting Planes (CP):** Proof system for integer linear programs. Lines are linear inequalities over integers; rules include:
- **Addition:** $A \geq a, B \geq b \vdash A + B \geq a + b$
- **Multiplication:** $A \geq a \vdash cA \geq ca$ for $c > 0$
- **Division:** $cA \geq a \vdash A \geq \lceil a/c \rceil$ for $c > 0$

**Subset Sum as CP:** The unsatisfiability of $\sum a_i x_i = t$ (for NO instances) must be *proved* in CP. The proof complexity of refuting random Subset Sum instances in CP is:

**Theorem (Pudlák, 1997):** Random instances of Subset Sum require $2^{\Omega(n^{1/3})}$ size cutting planes proofs.

### Nullstellensatz Proof System

Prove that a polynomial system $\{f_1 = 0, \ldots, f_m = 0\}$ over $\mathbb{F}$ has no solution by exhibiting:

$$\sum g_i f_i = 1$$

For Subset Sum: $f_1 = \sum a_i x_i - t$, $f_{i+1} = x_i^2 - x_i$ (Boolean constraints).

**Degree:** The minimum degree of the $g_i$.

**Lower bounds:** Random Subset Sum instances require degree $\Omega(n)$ Nullstellensatz proofs.

### Polynomial Calculus

Extension of Nullstellensatz allowing derivation rules:
- From $f, g$ derive $\alpha f + \beta g$ (linear combination)
- From $f$ derive $x_i \cdot f$ (multiplication by variable)

**Lower bounds:** Width $\Omega(n)$ and degree $\Omega(n)$ for Subset Sum instances (Grigoriev, 1998).

## Bounded Arithmetic

### Theories of Bounded Arithmetic

**$S_2^i$ (Buss, 1986):** Theories of arithmetic corresponding to levels of the polynomial hierarchy.

- $S_2^1$ corresponds to polynomial-time reasoning
- $S_2^2$ corresponds to $\Sigma_2^p$ reasoning

**Provability of NP-completeness:** The statement "Subset Sum is NP-complete" can be formalized and proved in $S_2^1$.

### Feasible Mathematics

**Question:** Can $S_2^1$ prove $P \neq NP$?

**Theorem (Krajíček-Pudlák-Razborov):** If $S_2^1 \vdash P \neq NP$, then there exist strong circuit lower bounds (beyond current knowledge).

**Implication:** The P ≠ NP question is deeply connected to what can be proved in feasible (polynomial-time verifiable) mathematics.

## Descriptive Complexity

### Fagin's Theorem

**Theorem (Fagin, 1974):** NP = existential second-order logic ($\exists\text{SO}$).

A property is in NP iff it can be expressed as:

$$\exists R_1 \cdots \exists R_k\, \phi(R_1, \ldots, R_k)$$

where $\phi$ is first-order.

**Subset Sum in $\exists\text{SO}$:** $\exists S \subseteq [n]\, (\sum_{i \in S} a_i = t)$ — the existential quantifier over subsets is the second-order part.

### Immerman-Vardi Theorem

**P = FO + LFP** (first-order logic + least fixed point) on ordered structures.

**Implication:** P ≠ NP iff there exist $\exists\text{SO}$ properties not expressible in FO + LFP.

## Connection to Type Theory and Lean

### Curry-Howard Correspondence

$$\text{Proofs} \leftrightarrow \text{Programs}$$
$$\text{Propositions} \leftrightarrow \text{Types}$$

In Lean 4 (based on CIC — Calculus of Inductive Constructions):
- A proof of $\exists x, P(x)$ is a dependent pair $(x, h)$ where $h : P(x)$
- NP membership: $\text{SubsetSum}(A, t) \in \text{NP}$ means there exists a **polynomial-time checkable** proof term

### Proof Irrelevance and NP

In Lean, `Prop` is proof-irrelevant: we don't distinguish between different proofs of the same proposition. But in complexity theory, the **structure** of the proof (certificate) matters.

**Key distinction for formalization:**
- `Prop`: existence (NP-like, but no complexity bound)
- `Type`: construction (gives the actual certificate)

To formalize NP properly, we need certificates in `Type` (not `Prop`) with a polynomial-time decidable verification.

## Lean Formalization

### Targets
1. **SAT encoding of Subset Sum** — construct the formula
2. **Propositional proof complexity definitions** — resolution, CP
3. **Curry-Howard for NP** — certificates as terms
4. **Fagin's theorem statement** — descriptive complexity

### Mathlib Resources
- `Mathlib.Computability.TuringMachine` — basic computability
- `Mathlib.Logic.Basic` — logical foundations
- `Mathlib.Order.FixedPoints` — fixed point theorems (for LFP)
