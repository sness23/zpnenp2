# Topology & Topological Combinatorics & Subset Sum

## Topological Methods in Combinatorics

### Borsuk-Ulam Theorem

**Theorem:** For any continuous map $f : S^n \to \mathbb{R}^n$, there exists $x \in S^n$ with $f(x) = f(-x)$.

**Equivalent:** No continuous antipodal map $S^n \to S^{n-1}$ exists.

### Application: Ham Sandwich Theorem

**Theorem:** Any $n$ measurable sets in $\mathbb{R}^n$ can be simultaneously bisected by a single hyperplane.

**Connection to Subset Sum:** Consider the set of all possible "partial sums" $\{S_I = \sum_{i \in I} a_i : I \subseteq [n]\}$ as a measure on $\mathbb{R}$. Ham Sandwich-type arguments can show that for balanced targets $t \approx \frac{1}{2}\sum a_i$, solutions must exist under certain structural conditions.

### Tucker's Lemma

**Lemma (Tucker):** For any antipodal labeling of the vertices of a triangulated $S^n$ with labels in $\{-n, \ldots, -1, 1, \ldots, n\}$, there exist adjacent vertices with complementary labels ($+k$ and $-k$).

**Relevance:** Tucker's lemma is the combinatorial core of Borsuk-Ulam. It can be used to prove the existence of "balanced" subset sums (partition problem).

## Simplicial Complexes

### Independence Complex

Given a set $A = \{a_1, \ldots, a_n\}$, define the **independence complex:**

$$\Delta = \{I \subseteq [n] : \sum_{i \in I} a_i \neq t\}$$

This is a simplicial complex (downward closed). **Subset Sum has a solution iff $\Delta \neq 2^{[n]}$** (the full simplex).

### Topological Connectivity

**Definition:** $\Delta$ is $k$-connected if $\pi_i(\Delta) = 0$ for $i \leq k$.

**Meshulam's theorem:** If the independence complex of a hypergraph has high connectivity, then the hypergraph has certain covering properties.

**For Subset Sum:** If $\Delta$ (the complex of *non-solutions*) has low connectivity, then solutions exist. Specifically, if all proper faces sum to different values, $\Delta$ has a "hole" that forces a solution.

### Kneser's Conjecture (Lovász's Proof)

**Theorem (Lovász, 1978):** The chromatic number of the Kneser graph $KG(n,k)$ is $n - 2k + 2$.

**Proof uses Borsuk-Ulam.** This was the first major application of topology to combinatorics.

**Connection to Subset Sum:** The Kneser graph encodes "disjoint subsets" — the same combinatorial structure underlying partition problems.

## Topological Data Analysis

### Persistent Homology of Subset Sums

Construct a filtration from the Subset Sum instance:

$$\emptyset \subseteq \{0\} \subseteq \{0, a_1\} \subseteq \{0, a_1, a_2, a_1+a_2\} \subseteq \cdots \subseteq \Sigma(A)$$

The **persistent homology** of this filtration captures how the achievable sum set grows.

**Betti numbers:** $\beta_0(\Sigma(A))$ = number of connected components when $\Sigma(A)$ is viewed as a subset of $\mathbb{Z}$ = number of "gaps" in achievable sums + 1.

## Fixed Point Theorems

### Brouwer Fixed Point Theorem

**Theorem:** Any continuous map $f : B^n \to B^n$ has a fixed point.

**Application to game theory:** Nash equilibrium existence → connects to the adversary game perspective on Subset Sum (zpnenp0).

### Kakutani's Fixed Point Theorem

**For set-valued maps:** guarantees existence of fixed points for upper semicontinuous correspondences.

**Application:** The "best response" correspondence in the Subset Sum game (adversary choosing instances, algorithm choosing strategies) has a fixed point = Nash equilibrium.

## Homotopy Type Theory (HoTT)

### Univalence Axiom and Lean

HoTT provides an alternative foundation where:
- Types are spaces
- Equality is paths
- Higher inductive types give quotients

**Relevance to formalization:** While Lean 4 doesn't use HoTT directly, the perspective is useful:
- NP membership is a **truncated** type (mere proposition: solution exists)
- Certificates are **pointed** types (constructive: here's the solution)
- The gap between $\text{Prop}$ and $\text{Type}$ in Lean mirrors the P vs NP distinction

### Cubical Type Theory

Cubical Agda implements HoTT with computation for the univalence axiom. Some researchers have explored formalizing complexity theory in this setting.

## Morse Theory Analogy

### Discrete Morse Theory

**Definition (Forman):** A discrete Morse function on a simplicial complex $\Delta$ assigns values to faces, satisfying an acyclicity condition.

**Critical cells** determine the homotopy type of $\Delta$.

**For the Subset Sum complex:** The number of critical cells of the non-solution complex $\Delta$ relates to the number of "hard" sub-instances.

## Lean Formalization

### Mathlib Resources
- `Mathlib.Topology.Basic` — topological spaces
- `Mathlib.Topology.Category.TopCat` — category of topological spaces
- `Mathlib.AlgebraicTopology.SimplicialSet` — simplicial sets
- `Mathlib.Combinatorics.SimpleGraph` — graph theory

### Targets
1. **Independence complex definition** — straightforward
2. **Tucker's lemma** — combinatorial, formalizable
3. **Borsuk-Ulam statement** — in Mathlib (partial)
4. **Kneser graph chromatic number** — ambitious but doable
