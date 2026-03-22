# Parameterized Complexity & Subset Sum

## Parameterized Complexity Theory

### Definitions

A **parameterized problem** is a language $L \subseteq \Sigma^* \times \mathbb{N}$ where the second component $k$ is the **parameter**.

**Fixed-Parameter Tractable (FPT):** $L$ is in FPT if decidable in time $f(k) \cdot \text{poly}(n)$ for some computable $f$.

$$\text{FPT} \subseteq \text{W}[1] \subseteq \text{W}[2] \subseteq \cdots \subseteq \text{W}[P] \subseteq \text{XP}$$

### Subset Sum Parameterizations

#### Parameter: Solution Size $k$

**$k$-Subset Sum:** Given $A, t$, and $k$, does there exist $I \subseteq A$ with $|I| = k$ and $\sum_{i \in I} a_i = t$?

**Hardness:** $k$-Subset Sum is **W[1]-hard** (Downey-Fellows, 1995).

*Reduction from $k$-Clique:* Encode a graph's adjacency information into integers so that a $k$-clique corresponds to a $k$-element subset with a specific sum.

**Consequence:** $k$-Subset Sum is unlikely to be in FPT (would imply $\text{W}[1] = \text{FPT}$, which is believed false).

**Best algorithm:** $O(n^{\lceil k/2 \rceil})$ by meet-in-the-middle (generalized).

#### Parameter: Maximum Value $M$

**Pseudo-polynomial DP:** Time $O(nM)$, which is FPT when parameterized by $M$.

$$f(M) \cdot \text{poly}(n) = M \cdot n = f(M) \cdot n$$

#### Parameter: Number of Distinct Values $d$

If only $d$ distinct values appear among $a_1, \ldots, a_n$:

**ILP formulation:** $\sum_{j=1}^d c_j v_j = t$ with $0 \leq c_j \leq m_j$ (multiplicity).

By **Lenstra's theorem:** ILP in $d$ variables is FPT in $d$.

$$\text{Time: } d^{O(d)} \cdot \text{poly}(n)$$

#### Parameter: Tree-Depth / Treewidth

For Subset Sum on a structured input (e.g., elements associated with nodes of a tree decomposition):

FPT in treewidth via dynamic programming on the tree decomposition.

## The W-Hierarchy

### W[1]-Hardness of $k$-Sum

**$k$-SUM problem:** Given $n$ integers, do any $k$ of them sum to 0?

$$3\text{-SUM}: \exists\, i,j,l : a_i + a_j + a_l = 0$$

**3-SUM Hypothesis:** 3-SUM requires $\Omega(n^2)$ time (no $O(n^{2-\varepsilon})$ algorithm).

**Relationship:**

$$k\text{-SUM reduces to } k\text{-Subset Sum}$$

For even $k$: $k$-SUM solvable in $O(n^{k/2} \log n)$ (meet-in-the-middle).
For odd $k$: $k$-SUM solvable in $O(n^{\lceil k/2 \rceil})$.

### W[2]-Completeness

**Weighted $k$-Dominating Set** is W[2]-complete.

**Connection:** W[2] can be characterized by short Turing machine nondeterministic computations with bounded witness.

## Kernelization

### Definition

A **kernelization** of a parameterized problem is a polynomial-time algorithm that transforms $(x, k)$ into $(x', k')$ with:
1. $|x'| + k' \leq f(k)$ for some computable $f$
2. $(x, k) \in L \iff (x', k') \in L$

**Theorem (cross-composition framework):** $k$-Subset Sum has **no polynomial kernel** unless $\text{NP} \subseteq \text{co-NP/poly}$ (widely disbelieved).

### Lower Bounds on Kernel Size

**Theorem (Dell-van Melkebeek, 2010):** Under standard assumptions, $k$-Subset Sum has no kernel of size $O(k^{2-\varepsilon})$.

## Fine-Grained Complexity

### ETH and SETH

**Exponential Time Hypothesis (ETH):** 3-SAT requires $2^{\Omega(n)}$ time.

**Strong ETH (SETH):** For every $\varepsilon > 0$, there exists $k$ such that $k$-SAT requires $2^{(1-\varepsilon)n}$ time.

### Implications for Subset Sum

**Under ETH:**
- Subset Sum requires $2^{\Omega(n)}$ time
- $k$-Subset Sum for $k = \Theta(n)$ requires $2^{\Omega(n)}$ time

**Under SETH:**
- Subset Sum requires $2^{(1-o(1))n}$ time (optimal up to subexponential factors)

**Recent results (Abboud et al.):** SETH-based lower bounds for Subset Sum variants.

### Min-Plus Convolution

**$(min, +)$-convolution:** Given $A, B : [n] \to \mathbb{Z}$:

$$(A \star B)(k) = \min_{i+j=k} A(i) + B(j)$$

**Hypothesis:** $(min,+)$-convolution requires $\Omega(n^2)$ time.

**Connection:** Subset Sum's DP is essentially $(min,+)$ convolution (or the Boolean variant: $(or, and)$-convolution).

## Color-Coding

**Technique (Alon-Yuster-Zwick, 1995):** Randomly color elements with $k$ colors. A $k$-subset is "colorful" if all elements have different colors.

For $k$-Subset Sum with colorful constraint: solvable in $O(2^k \cdot n)$ time.

**De-randomization:** Universal sets give deterministic $2^{O(k)} \cdot \text{poly}(n)$.

## Lean Formalization

### Targets
1. **FPT definition** — clean and mathematical
2. **Pseudo-polynomial time for bounded $M$** — trivial FPT
3. **$k$-Sum lower bounds** — conditional
4. **Kernelization impossibility** — requires cross-composition framework

### Mathlib Resources
- `Mathlib.Combinatorics.SimpleGraph.Clique` — clique definitions
- `Mathlib.Data.Polynomial` — polynomials for kernel bounds
