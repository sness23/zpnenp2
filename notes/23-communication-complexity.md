# Communication Complexity & Subset Sum

## Two-Party Communication

### Setup

Two parties, Alice and Bob:
- Alice holds $x \in \mathcal{X}$
- Bob holds $y \in \mathcal{Y}$
- They want to compute $f(x, y)$ with minimum communication

**Communication complexity** $D(f)$ = minimum number of bits exchanged by the best deterministic protocol.

### Subset Sum Communication Problem

**Natural partition:**
- Alice holds $(a_1, \ldots, a_{n/2})$
- Bob holds $(a_{n/2+1}, \ldots, a_n, t)$

**Deterministic complexity:** $D = \Theta(n \log M)$ (Alice must communicate her $2^{n/2}$ possible partial sums, but can compress).

**Randomized complexity:** $R = O(n)$ (hash partial sums to $O(\log n)$ bits, accept if collision with $t -$ Bob's partial sum).

### Two-Party Subset Sum (Disjointness Variant)

A closely related problem: **Set Disjointness.**

$$\text{DISJ}(x, y) = \begin{cases} 1 & \text{if } \sum_i x_i y_i = 0 \\ 0 & \text{otherwise} \end{cases}$$

This is an "inner product" = 0 problem, a special Subset Sum.

**Theorem (Kalyanasundaram-Schnitger, Razborov):** $R(\text{DISJ}) = \Omega(n)$.

## Communication Matrix

### Definition

The **communication matrix** $M_f$ has rows indexed by Alice's inputs, columns by Bob's:

$$M_f[x, y] = f(x, y)$$

**Deterministic complexity:** $D(f) = \lceil \log_2 \text{rank}_{\text{partition}}(M_f) \rceil$ where partition rank = minimum number of monochromatic rectangles covering $M_f$.

**Log-rank conjecture:** $D(f) = (\log \text{rank}(M_f))^{O(1)}$.

### Subset Sum Communication Matrix

For the Subset Sum communication problem:

$$M[S_1, (S_2, t)] = [\text{sum}(S_1) + \text{sum}(S_2) = t]$$

where $S_1 \subseteq \{a_1, \ldots, a_{n/2}\}$ and $S_2 \subseteq \{a_{n/2+1}, \ldots, a_n\}$.

**Rank of $M$:** Each row with partial sum $s$ has 1's exactly in columns where Bob's partial sum $= t - s$. So rows with different partial sums are linearly independent.

$$\text{rank}(M) = |\{\text{distinct partial sums of Alice}\}| \leq 2^{n/2}$$

## Multi-Party Communication (Number-on-Forehead)

### NOF Model

$k$ players, each sees all inputs **except their own** (written on their forehead).

**Subset Sum in NOF:**
- $k$ parties, party $i$ holds $(a_1, \ldots, a_n) \setminus a_i$ plus $t$
- Each party sees $n-1$ of the $n$ elements

**Communication:** $O(\log n)$ bits suffice (each party computes the sum of what they see, announce mod a prime, check consistency).

**Lower bounds:** For general functions, NOF lower bounds are very hard to prove (connected to circuit lower bounds).

## Information Complexity

### Definition

**Information complexity** $IC(f)$: minimum mutual information revealed about inputs during a protocol computing $f$.

$$IC(f) = \min_{\text{protocol } \pi} I(X; \Pi \mid Y) + I(Y; \Pi \mid X)$$

**Theorem:** $IC(f) \leq R(f)$ (information ≤ communication).

**For Subset Sum:** $IC = \Omega(n)$ (each element contributes independent information about whether the sum equals $t$).

## Extension Complexity

### Polytope Formulation

The **Subset Sum polytope:**

$$P = \text{conv}\{x \in \{0,1\}^n : \sum a_i x_i = t\}$$

**Extension complexity** $\text{xc}(P)$: minimum number of facets of any polytope $Q$ that projects onto $P$.

**Theorem (Rothvoss, 2017):** The matching polytope has $2^{\Omega(n)}$ extension complexity.

**For Subset Sum polytope:** The extension complexity is $2^{\Omega(\sqrt{n})}$ (follows from communication complexity lower bounds via Yannakakis' theorem).

### Yannakakis' Theorem

**Theorem (Yannakakis, 1991):** The extension complexity of a polytope equals the nonnegative rank of its slack matrix:

$$\text{xc}(P) = \text{rank}_+(S_P)$$

The **slack matrix** $S_P[v, f] = f(v) - f_0$ for vertex $v$ and facet inequality $f \geq f_0$.

**Connection:** $\text{rank}_+ \geq \text{rank}$, but $\text{rank}_+$ can be exponentially larger — this is why LP formulations can't solve NP-hard problems in polynomial size.

## Query Complexity

### Decision Tree Complexity

**Deterministic query complexity** $D(f)$: minimum number of input bits that must be read (in worst case) to determine $f$.

**For Subset Sum:** $D = n$ (must read all elements — changing any single $a_i$ can flip the answer).

**Proof:** Adversary argument. Fix all elements except $a_i$. Choose $a_i$ so that $\sum_{j \neq i} a_j x_j + a_i x_i = t$ for exactly one setting of $x_i$.

### Randomized and Quantum Query Complexity

$$Q(f) \leq R(f) \leq D(f)$$

**For Subset Sum:**
- $D = n$ (deterministic: must read all)
- $R = n$ (randomized: still must read all, by Yao's lemma)
- $Q = \Theta(\sqrt{2^n})$?? (quantum: Grover-like search over subsets)

Actually, query complexity here means reading the $a_i$ values:
- $D_{\text{query}} = n$ (all elements needed)
- $R_{\text{query}} = n$ (randomized query also $n$)
- $Q_{\text{query}} = \Theta(n)$ (quantum query also linear in reading inputs)

The quantum speedup for Subset Sum is in *computation*, not queries.

## Lean Formalization

### Targets
1. **Communication complexity definitions** — protocols, cost
2. **Query complexity lower bound for Subset Sum** — adversary method
3. **Yannakakis' theorem statement** — connects LP to communication
4. **Disjointness lower bound** — foundational result

### Mathlib Resources
- `Mathlib.InformationTheory.Entropy` — entropy (partial)
- `Mathlib.LinearAlgebra.Matrix.Rank` — matrix rank
- `Mathlib.Analysis.Convex.Combination` — convex hulls
