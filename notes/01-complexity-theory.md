# Computational Complexity Theory & Subset Sum

## The Decision Problem

The **Subset Sum** decision problem:

> **Input:** A finite set $S = \{a_1, a_2, \ldots, a_n\} \subset \mathbb{Z}$ and a target $t \in \mathbb{Z}$.
> **Question:** Does there exist $I \subseteq \{1, \ldots, n\}$ such that $\sum_{i \in I} a_i = t$?

Equivalently, with Boolean variables $x_i \in \{0, 1\}$:

$$\exists\, x \in \{0,1\}^n : \sum_{i=1}^n a_i x_i = t$$

## NP-Completeness

### Membership in NP

A certificate for a YES instance is the subset $I$ itself. Verification:

$$\text{verify}(S, t, I) = \begin{cases} \text{accept} & \text{if } \sum_{i \in I} a_i = t \\ \text{reject} & \text{otherwise} \end{cases}$$

This runs in $O(n)$ additions, each on numbers of $O(\log(\max |a_i|))$ bits, so verification is polynomial.

### NP-Hardness (Karp's Reduction)

Karp (1972) showed Subset Sum is NP-complete via reduction from **3-SAT** (or equivalently from Exact Cover). The standard reduction chain:

$$\text{SAT} \leq_p \text{3-SAT} \leq_p \text{3D-Matching} \leq_p \text{Exact Cover} \leq_p \text{Subset Sum}$$

**Direct 3-SAT → Subset Sum reduction:**

Given a 3-SAT formula $\phi$ with $n$ variables and $m$ clauses, construct numbers in base $b = m + 1$:

For variable $x_i$, create two numbers $v_i, \bar{v}_i$ with:
- Digit position $i$ (variable digit): $v_i$ has 1, $\bar{v}_i$ has 1
- Digit position $n + j$ (clause digit): $v_i$ has 1 if $x_i \in C_j$; $\bar{v}_i$ has 1 if $\neg x_i \in C_j$

For each clause $C_j$, create slack variables $s_j, s_j'$ with digit 1 (resp. 2) at position $n + j$.

Target: digit $i$ should be 1 (exactly one literal per variable); digit $n + j$ should be 3 (clause satisfied + slack).

**Key property:** No carries occur because base $> m$.

### Cook-Levin Theorem Context

The Cook-Levin theorem (1971) proves SAT is NP-complete by simulating an arbitrary NP Turing machine. The core construction:

For a nondeterministic TM $M$ running in time $p(n)$, create a Boolean formula $\phi$ with variables encoding:
- $\text{cell}_{i,j,s}$: cell $j$ at time $i$ contains symbol $s$
- $\text{head}_{i,j}$: head is at position $j$ at time $i$
- $\text{state}_{i,q}$: machine is in state $q$ at time $i$

Clauses enforce:
1. **Initial configuration** (input encoding)
2. **Transition consistency** (local windows match $\delta$)
3. **Acceptance** (final state is accepting)

Size: $O(p(n)^2)$ variables, $O(p(n)^3)$ clauses → polynomial.

## Complexity Landscape

### Best Known Algorithms

| Algorithm | Time | Space | Reference |
|-----------|------|-------|-----------|
| Brute force | $O(2^n)$ | $O(n)$ | Trivial |
| Meet-in-the-middle | $O(2^{n/2})$ | $O(2^{n/2})$ | Horowitz-Sahni 1974 |
| Schroeppel-Shamir | $O(2^{n/2})$ | $O(2^{n/4})$ | 1981 |
| Random. dense case | $\tilde{O}(2^{n/2})$ | $O(2^{n/4})$ | Howgrave-Graham & Joux 2010 |
| Dense case | $\tilde{O}(2^{0.3399n})$ | — | Bringmann 2017 |

### The $2^{n/2}$ Barrier

Meet-in-the-middle (Horowitz & Sahni):

1. Split $S$ into $S_1, S_2$ with $|S_1| = |S_2| = n/2$
2. Compute all $2^{n/2}$ subset sums of $S_1$, store in hash table
3. For each subset sum $\sigma$ of $S_2$, check if $t - \sigma$ is in the table

$$T(n) = O(2^{n/2} \cdot \text{poly}(n))$$

This has stood as the practical barrier for nearly 50 years. Breaking it for general instances would be major.

### Relationship to Other Problems

$$\text{Subset Sum} \leq_p \text{Knapsack} \leq_p \text{Integer Programming}$$

$$\text{Partition} \equiv_p \text{Subset Sum (with } t = \tfrac{1}{2}\sum a_i\text{)}$$

### Density and Hardness

The **density** of a Subset Sum instance:

$$d = \frac{n}{\log_2(\max_i |a_i|)}$$

**Empirical and theoretical observations:**
- $d \ll 1$ (low density): solvable by lattice methods (LLL)
- $d \gg 1$ (high density): solvable by birthday/pigeonhole arguments
- $d \approx 1$ (critical density): hardest instances

The **Impagliazzo-Naor theorem** (1996): Random Subset Sum at density $o(1/n)$ can be solved in polynomial time. At density $\Omega(1)$, random instances are as hard as worst-case (under standard assumptions).

## Structural Complexity

### Oracle Results (Barriers)

- **Baker-Gill-Solovay (1975):** There exist oracles $A, B$ such that $P^A = NP^A$ and $P^B \neq NP^B$. Any proof of $P \neq NP$ must be **non-relativizing**.

- **Razborov-Rudich (1997):** If one-way functions exist, then no "natural proof" can prove superpolynomial circuit lower bounds. Any proof must be **non-natural** (problem-specific, not generic).

- **Aaronson-Wigderson (2009):** There exist oracles relative to which $P \neq NP$ but the algebraic proof methods fail. Any proof must be **non-algebrizing**.

### Implications for Subset Sum

These barriers constrain how a P ≠ NP proof via Subset Sum must work:

1. **Non-relativizing:** Must use internal structure of computation, not just input/output behavior
2. **Non-natural:** Must exploit specific properties of Subset Sum, not generic combinatorial largeness
3. **Non-algebrizing:** Must go beyond algebraic characterizations

The zero-sum theory approach (as in zpnenp) targets the **non-natural** requirement by being deeply specific to additive structure.

## Complexity Classes Related to Subset Sum

- $\text{NP}$: Subset Sum is NP-complete
- $\text{co-NP}$: NO instances of Subset Sum have no known short certificates
- $\text{PP}$: $\#\text{SubsetSum}$ (counting solutions) is $\#P$-complete
- $\text{BPP}$: Randomized algorithms (Schwartz-Zippel-type approaches)
- $\text{PSPACE}$: Quantified Subset Sum variants
- $\text{W[1]}$: Parameterized by solution size $k$, Subset Sum is W[1]-hard (via $k$-Sum)
- $\text{SETH}$: Strong Exponential Time Hypothesis relates to $2^n$ lower bounds

### Fine-Grained Complexity

The **$k$-Sum Hypothesis:** $k$-SUM requires $\Omega(n^{\lceil k/2 \rceil})$ time. This implies:

$$\text{3-SUM requires } \Omega(n^2) \text{ time}$$

Subset Sum lower bounds under SETH:

$$\text{If SETH holds, Subset Sum requires } 2^{(1-o(1))n} \text{ time}$$

But note: SETH is about $k$-SAT for growing $k$. Current best for Subset Sum doesn't match this.

## Lean Formalization Notes

### What's Already Formalized (in zpnenp)

- `SubsetSum` as a decidable predicate on `Finset`
- Membership in NP (certificate verification)
- Connection to zero-sum theory over $\mathbb{Z}/n\mathbb{Z}$

### What Would Be Valuable to Formalize Next

1. **The 3-SAT → Subset Sum reduction** — concrete polynomial-time reduction
2. **NP-hardness** — requires formalizing polynomial-time reductions
3. **Complexity class definitions** — NP, co-NP, polynomial-time in Lean
4. **Cook-Levin theorem** — a major formalization challenge (no one has done this in Lean)

### Lean/Mathlib Resources

- `Mathlib.Computability.TuringMachine` — Turing machine definitions
- `Mathlib.Computability.NFA` — Nondeterministic finite automata
- `Mathlib.Computability.Decidable` — Decidability
- `Mathlib.Data.Finset` — Finite sets (used for subset sum)
- `Mathlib.Algebra.BigOperators` — Sums over finite sets
