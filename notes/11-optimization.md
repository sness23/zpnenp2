# Optimization, Approximation & Subset Sum

## Integer Linear Programming Formulation

Subset Sum as an ILP:

$$\begin{align}
\text{find} \quad & x \in \{0,1\}^n \\
\text{s.t.} \quad & \sum_{i=1}^n a_i x_i = t
\end{align}$$

### LP Relaxation

$$\begin{align}
\text{find} \quad & x \in [0,1]^n \\
\text{s.t.} \quad & \sum_{i=1}^n a_i x_i = t
\end{align}$$

The LP relaxation is always feasible (for reasonable $t$) but gives no information about integer feasibility — the integrality gap is unbounded.

### Branch and Bound

Standard approach for ILP:
1. Solve LP relaxation at each node
2. Branch on a fractional variable $x_i$: set $x_i = 0$ or $x_i = 1$
3. Prune branches where LP bound exceeds target / is infeasible

**Worst case:** $2^n$ nodes (exhaustive enumeration).

**Average case for random instances:** empirically much faster, but no proven polynomial bound.

## Dynamic Programming

### Standard DP

**Algorithm:** Build table $T[j]$ = "is target $j$ achievable using elements $\{a_1, \ldots, a_i\}$?"

$$T_0[j] = [j = 0]$$
$$T_i[j] = T_{i-1}[j] \vee T_{i-1}[j - a_i]$$

**Time:** $O(nt)$. **Space:** $O(t)$.

**Pseudo-polynomial:** polynomial in $n$ and $t$, but $t$ can be exponential in the input size.

### DP as Polynomial Multiplication

$$T_i(x) = T_{i-1}(x) \cdot (1 + x^{a_i})$$

The DP table is the coefficient vector of $\prod (1 + x^{a_i})$.

Using **FFT-based polynomial multiplication:** $O(n \cdot t \log t)$.

Using **bitwise operations:** $O(nt / w)$ where $w$ is the word size (Koiliaris-Xu, 2019: $\tilde{O}(t\sqrt{n})$).

## FPTAS for Optimization Variant

### Optimization Subset Sum

$$\max \sum a_i x_i \quad \text{s.t.} \quad \sum a_i x_i \leq t, \quad x \in \{0,1\}^n$$

**Theorem:** There exists an FPTAS: for any $\varepsilon > 0$, find a solution of value $\geq (1-\varepsilon) \text{OPT}$ in time $O(n / \varepsilon)$.

**Ibarra-Kim FPTAS (1975):**

1. Scale: $a_i' = \lfloor a_i \cdot n / (\varepsilon \cdot a_{\max}) \rfloor$
2. Run DP with scaled values: table size $O(n / \varepsilon)$
3. Round back

**Error analysis:** Each element loses at most $\varepsilon a_{\max} / n$ → total error $\leq \varepsilon \cdot a_{\max} \leq \varepsilon \cdot \text{OPT}$.

### No FPTAS for Decision Problem

The **decision** version (does $\sum a_i x_i = t$ exactly?) has **no FPTAS** unless P = NP, because it's NP-complete.

Approximation only helps for the optimization variant.

## Approximation Algorithms

### Greedy for Knapsack

Sort by $a_i / w_i$ (value/weight ratio), take greedily. Gives $1/2$-approximation for 0/1 Knapsack.

### Randomized Rounding

1. Solve LP relaxation: $x^* \in [0,1]^n$
2. Round: $x_i = 1$ with probability $x_i^*$
3. Fix constraint violations

For Subset Sum: this gives solutions close to $t$ but not exactly $t$.

## Bringmann's $\tilde{O}(\sqrt{n} \cdot t)$ Algorithm

**Theorem (Bringmann, 2017):** Subset Sum can be solved in $\tilde{O}(\sqrt{n} \cdot t)$ time, improving the $O(nt)$ DP.

**Idea:** Use **color-coding** and structured polynomial multiplication:
1. Randomly partition elements into $O(\sqrt{n})$ groups
2. Compute subset sums within each group (small problem)
3. Combine using FFT-based convolution

**Koiliaris-Xu (2019):** Achieved $\tilde{O}(t \sqrt{n})$ deterministically.

**Bringmann-Wellnitz (2021):** Near-optimal $\tilde{O}(t + n)$ for the dense case.

## Semidefinite Programming

### SDP Relaxation of Subset Sum

Replace $x_i \in \{0,1\}$ with $x_i \in [-1, 1]$ and add constraints:

$$X = xx^T, \quad X \succeq 0, \quad X_{ii} = x_i^2$$

The SDP relaxation:

$$\begin{align}
\text{find} \quad & X \succeq 0 \\
\text{s.t.} \quad & \text{diag}(X) = \mathbf{1} \\
& \mathbf{a}^T \text{diag}(X) \cdot \text{something} = t
\end{align}$$

SDP bounds are tighter than LP but still have gaps for Subset Sum.

### Sum-of-Squares Hierarchy

The **SoS/Lasserre hierarchy** at level $d$:

$$\text{Level-}d: \quad \text{optimize over degree-}2d \text{ pseudo-expectations}$$

**Theorem (Grigoriev, 2001):** The SoS hierarchy requires $\Omega(n)$ levels to solve random 3-XOR (related to random Subset Sum instances).

## Online and Streaming Variants

### Online Subset Sum

Elements arrive one at a time; decide irrevocably whether to include each.

**Competitive ratio:** No deterministic algorithm achieves ratio better than $1/2$ (against an adversary).

### Streaming Subset Sum

Process elements in a stream, using $O(\text{polylog}(n, t))$ space.

**Impossibility:** Exact Subset Sum requires $\Omega(t)$ bits of space in the streaming model (information-theoretic lower bound).

## Lean Formalization

### Targets
1. **DP correctness** — prove the recurrence computes $\Sigma(A)$
2. **FPTAS correctness and approximation guarantee** — clean algorithmic proof
3. **LP relaxation always feasible** — simple linear algebra
4. **Pseudo-polynomial ≠ polynomial** — connect input size to runtime

### Mathlib Resources
- `Mathlib.Combinatorics.Optimization` — optimization primitives
- `Mathlib.Analysis.Convex` — convexity
- `Mathlib.LinearAlgebra.Matrix.PosDef` — positive definiteness
