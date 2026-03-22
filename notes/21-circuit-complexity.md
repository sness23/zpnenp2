# Circuit Complexity & Subset Sum

## Boolean Circuits

### Definitions

A **Boolean circuit** $C$ on $n$ inputs is a DAG where:
- Source nodes: inputs $x_1, \ldots, x_n$ and constants $0, 1$
- Internal nodes: gates $\wedge, \vee, \neg$
- One designated output node

**Size:** $|C|$ = number of gates.
**Depth:** longest path from input to output.

### Circuit Complexity of Subset Sum

**Question:** What is the minimum circuit size $S(n)$ to decide Subset Sum on $n$-bit instances?

**Known bounds:**
- $S(n) = O(2^n)$ (brute force)
- $S(n) = \Omega(n)$ (must read all inputs)
- $S(n) = O(2^{n/2} \cdot \text{poly}(n))$ (meet-in-the-middle)

**Conjectured:** $S(n) = 2^{\Omega(n)}$ (exponential).

**Proving $S(n) = \omega(\text{poly}(n))$ would prove P ≠ NP!**

## Circuit Classes

### Key Classes

$$\text{NC}^0 \subset \text{AC}^0 \subset \text{TC}^0 \subset \text{NC}^1 \subseteq \text{L} \subseteq \text{NL} \subseteq \text{P}$$

| Class | Gates | Depth | Fan-in | Size |
|-------|-------|-------|--------|------|
| $\text{NC}^0$ | $\wedge, \vee, \neg$ | $O(1)$ | 2 | poly |
| $\text{AC}^0$ | $\wedge, \vee, \neg$ | $O(1)$ | unbounded | poly |
| $\text{TC}^0$ | $\wedge, \vee, \neg$, threshold | $O(1)$ | unbounded | poly |
| $\text{NC}^1$ | $\wedge, \vee, \neg$ | $O(\log n)$ | 2 | poly |

### Subset Sum and Circuit Classes

**Theorem (Ajtai, 1983; Furst-Saxe-Sipser, 1984):** PARITY $\notin \text{AC}^0$.

Since Subset Sum computes a generalized parity (sum mod $t$), it's also not in $\text{AC}^0$.

**Theorem:** Subset Sum (with bounded weights) is in $\text{TC}^0$.

*Proof:* Iterated addition of $n$ numbers of $O(\log n)$ bits can be done by threshold gates in constant depth.

**Open:** Is (general) Subset Sum in $\text{TC}^0$? Almost certainly not, but proving it's not in $\text{TC}^0$ is wide open.

## Lower Bound Techniques

### Razborov-Smolensky Method

**Theorem (Smolensky, 1987):** $\text{MOD}_q \notin \text{AC}^0[\text{MOD}_p]$ for distinct primes $p, q$.

**Proof technique:** Approximate $\text{AC}^0[\text{MOD}_p]$ circuits by low-degree polynomials over $\mathbb{F}_p$:

$$f(x) \approx \sum_{|S| \leq d} c_S \prod_{i \in S} x_i \pmod{p}$$

Since $\text{MOD}_q$ can't be approximated by low-degree polynomials mod $p$, we get the lower bound.

**For Subset Sum:** The "sum equals target" predicate can't be computed by $\text{AC}^0[\text{MOD}_p]$ circuits for any fixed prime $p$ (when the target involves arithmetic mod a different prime).

### Switching Lemma

**Håstad's Switching Lemma (1987):** Random restrictions simplify $\text{AC}^0$ circuits.

If $C$ is a depth-$d$ circuit of size $S$, then after setting each variable to 0/1 independently with probability $1 - p$:

$$\Pr[C \text{ doesn't simplify to depth } \leq s] \leq (5pS)^s$$

**Consequence:** Any depth-$d$, size-$S$ circuit computing PARITY satisfies:

$$S \geq 2^{\Omega(n^{1/(d-1)})}$$

### Natural Proofs Barrier

**Definition (Razborov-Rudich, 1997):** A proof of $f \notin \mathcal{C}$ is **natural** if it exhibits a property $\Pi$ of Boolean functions such that:
1. **Constructivity:** $\Pi$ can be tested in time $2^{O(n)}$
2. **Largeness:** $\Pi$ holds for a random function
3. **Usefulness:** $\Pi(f) \implies f \notin \mathcal{C}$

**Theorem:** If one-way functions exist, then no natural proof can show $f \notin \text{P/poly}$ (i.e., super-polynomial circuit lower bounds).

**Implication for Subset Sum:** A proof that Subset Sum requires super-polynomial circuits must be **unnatural** — it must exploit specific properties of Subset Sum, not generic complexity measures.

## Monotone Circuit Complexity

### Razborov's Method

**Theorem (Razborov, 1985):** The CLIQUE function requires monotone circuits of size $2^{\Omega(n^{1/3})}$.

**Method of Approximations:** Replace each gate by a low-complexity "approximation":
- $\wedge$-gates: approximate by "sunflower" operations
- $\vee$-gates: approximate by set union

**For Subset Sum:** Monotone Subset Sum (all $a_i > 0$, ask if any subset sums to exactly $t$) has monotone circuit complexity $2^{\Omega(\sqrt{n})}$ (follows from results on monotone span programs).

## Algebraic Circuits

### Arithmetic Circuit Complexity

An **arithmetic circuit** computes polynomials using $+, \times$ gates.

**Subset Sum polynomial:** $f(x_1, \ldots, x_n) = \sum a_i x_i - t$ has arithmetic circuit size $O(n)$.

**But:** The *decision* problem (is $f = 0$ on some $\{0,1\}$-input?) may require exponential Boolean circuits.

### Depth Reductions

**Theorem (Agrawal-Vinay, 2008; Tavenas, 2015):** Any polynomial of degree $d$ computed by a circuit of size $s$ can be computed by a depth-4 circuit of size $2^{O(\sqrt{d \log s})}$.

**Implication:** To prove VP ≠ VNP, it suffices to prove depth-4 lower bounds of $2^{\omega(\sqrt{n})}$.

## Communication Complexity of Subset Sum

### Two-Party Model

Alice has $a_1, \ldots, a_{n/2}$; Bob has $a_{n/2+1}, \ldots, a_n$ and target $t$.

**Communication complexity:** $\Omega(n)$ bits must be exchanged (information-theoretic: Alice's partial sums are exponentially many).

**Deterministic:** $\Theta(n \log M)$ bits.
**Randomized:** $\Theta(n)$ bits (hash the partial sums).

## Lean Formalization

### Targets
1. **Define Boolean circuits in Lean** — DAGs with gate types
2. **PARITY lower bound for $\text{AC}^0$** — switching lemma approach
3. **Natural proofs barrier statement** — can state cleanly
4. **Monotone circuit lower bounds** — Razborov's method
5. **Circuit size of Subset Sum** — trivial upper bounds

### Mathlib Resources
- `Mathlib.Computability.Decidable` — decidability
- `Mathlib.Combinatorics.SimpleGraph` — DAG structure
- `Mathlib.Data.Polynomial` — for algebraic circuits
