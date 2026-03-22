# Linear Algebra & Spectral Methods & Subset Sum

## Matrix Formulation

### Subset Sum as Matrix-Vector Problem

$$\mathbf{a}^T \mathbf{x} = t, \quad \mathbf{x} \in \{0,1\}^n$$

where $\mathbf{a} = (a_1, \ldots, a_n)^T$.

Over $\mathbb{R}$: trivially solvable (any hyperplane has infinitely many points).
Over $\{0,1\}^n$: NP-complete.

**The hardness is entirely in the integrality constraint.**

### Multi-Target Subset Sum

$$A\mathbf{x} = \mathbf{t}, \quad \mathbf{x} \in \{0,1\}^n$$

where $A \in \mathbb{Z}^{m \times n}$. This is **integer programming** (ILP), which contains Subset Sum as the $m = 1$ case.

## Transfer Matrix Method

### Counting via Matrix Powers

Define a transfer matrix $M$ of size $(t+1) \times (t+1)$ for the DP:

$$M_i = I + P_i$$

where $P_i$ is the permutation matrix for "add $a_i$" (shift by $a_i$ positions).

$$\text{Number of solutions} = (\mathbf{e}_0^T) \cdot \prod_{i=1}^n M_i \cdot \mathbf{e}_t$$

For $a_i$ all equal ($a_i = a$): $\prod M_i = (I + P_a)^n$, and eigenvalues give closed-form counts:

$$\lambda_k = 1 + \omega^{ka}, \quad k = 0, \ldots, t$$

where $\omega = e^{2\pi i / (t+1)}$.

## Spectral Methods

### Graph Laplacian Approach

Construct a graph $G$ where:
- Vertices: elements of $\{0, 1, \ldots, t\}$ (possible partial sums)
- Edges: $j \leftrightarrow j + a_i$ for each element $a_i$

**Random walk on this graph:** Start at 0, at each step either stay or add $a_i$.

The **spectral gap** $\lambda_2$ of the normalized Laplacian determines mixing time:

$$t_{\text{mix}} = O\left(\frac{\log n}{\lambda_2}\right)$$

**Fast mixing → many achievable targets** (the walk visits most of $\{0, \ldots, t\}$).

### Cayley Graphs

For modular Subset Sum ($\mathbb{Z}/N\mathbb{Z}$), the relevant graph is the **Cayley graph** $\text{Cay}(\mathbb{Z}/N\mathbb{Z}, A)$:
- Vertices: $\mathbb{Z}/N\mathbb{Z}$
- Edges: $x \sim x + a$ for $a \in A$

**Eigenvalues of $\text{Cay}(\mathbb{Z}/N\mathbb{Z}, A)$:**

$$\lambda_k = \sum_{a \in A} \omega^{ka}, \quad k = 0, \ldots, N-1$$

**Expander property:** If $|\lambda_k| \leq \delta |A|$ for all $k \neq 0$, then Cay is a $\delta$-expander → random walks on Cay mix rapidly → subset sums are nearly uniformly distributed.

## Tensor Methods

### Subset Sum and Tensor Rank

The Subset Sum problem for $n$ binary variables can be encoded as a tensor:

$$T = \sum_{x \in \{0,1\}^n} \mathbf{e}_{\sum a_i x_i} \otimes \mathbf{e}_{x_1} \otimes \cdots \otimes \mathbf{e}_{x_n}$$

**Tensor rank** relates to the circuit complexity of computing Subset Sum.

### Matrix Multiplication and Subset Sum

**Theorem (Williams, 2005):** If boolean matrix multiplication can be done in $O(n^{3-\varepsilon})$ time, then Subset Sum can be solved in $O(2^{(1-\delta)n})$ time for some $\delta > 0$.

Conversely, faster Subset Sum algorithms can improve certain matrix products.

## Smith Normal Form

For the integer matrix equation $A\mathbf{x} = \mathbf{t}$ with $A \in \mathbb{Z}^{m \times n}$:

**Smith Normal Form:** There exist unimodular $U, V$ such that:

$$UAV = \text{diag}(d_1, d_2, \ldots, d_r, 0, \ldots, 0)$$

where $d_1 \mid d_2 \mid \cdots \mid d_r$.

**Integer solutions exist iff** $d_i \mid (U\mathbf{t})_i$ for all $i$.

For Subset Sum ($m = 1$): $A = (a_1, \ldots, a_n)$, and the Smith normal form reduces to $\gcd(a_1, \ldots, a_n) \mid t$.

**But this is necessary, not sufficient** for $\{0,1\}$ solutions!

## Linear Algebra over Finite Fields

### $\mathbb{F}_2$ Subset Sum

Over $\mathbb{F}_2$: Subset Sum becomes $\sum a_i x_i = t$ mod 2.

This is a **single linear equation** over $\mathbb{F}_2$ → solvable in $O(n)$ time!

**Implication:** The hardness of Subset Sum comes from the **arithmetic** (carrying), not the **algebra**.

### $\mathbb{F}_p$ Subset Sum

Over $\mathbb{F}_p$: the constraint is a single equation in $n$ unknowns.

**Number of solutions:** By Chevalley-Warning, for $n \geq 2$:

$$\#\{x \in \mathbb{F}_p^n : \sum a_i x_i = t,\, x_i^p = x_i\} \equiv 0 \pmod{p}$$

*But* we want $x_i \in \{0,1\}$, not $x_i \in \mathbb{F}_p$. The Boolean constraint $x_i^2 = x_i$ has degree 2 per variable, total degree $2n$, so Chevalley-Warning gives non-trivial information only when $2n > n$, which is always.

## Eigenvalue Methods for Complexity

### Decision Tree Complexity

The **quantum query complexity** of Subset Sum relates to spectral properties of the "element tester" matrix.

**Beals et al. (2001):** Quantum query complexity $Q(f) = \Omega(\sqrt{D(f)})$ where $D(f)$ is deterministic query complexity.

For Subset Sum: $D = n$ (must read all inputs), so $Q = \Omega(\sqrt{n})$.

## Lean Formalization

### Mathlib Resources
- `Mathlib.LinearAlgebra.Matrix` — matrix operations
- `Mathlib.LinearAlgebra.Eigenspace` — eigenvalues
- `Mathlib.LinearAlgebra.SmithNormalForm` — SNF (partial)
- `Mathlib.Combinatorics.SimpleGraph.Regularity` — graph regularity

### Targets
1. **GCD necessary condition** — $\gcd(a_1,\ldots,a_n) \mid t$ necessary for solutions
2. **$\mathbb{F}_2$ case is linear** — Subset Sum trivial mod 2
3. **Cayley graph eigenvalues** — spectral characterization
4. **Transfer matrix DP equivalence** — matrix product = DP table
