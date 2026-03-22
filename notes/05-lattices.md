# Lattice Theory, Geometry of Numbers & Subset Sum

## Lattices

A **lattice** $\mathcal{L} \subset \mathbb{R}^n$ is a discrete additive subgroup:

$$\mathcal{L} = \left\{\sum_{i=1}^d z_i \mathbf{b}_i : z_i \in \mathbb{Z}\right\} = \mathbb{Z}\mathbf{b}_1 + \cdots + \mathbb{Z}\mathbf{b}_d$$

where $\mathbf{b}_1, \ldots, \mathbf{b}_d$ are linearly independent vectors (the **basis**).

**Dimension/rank:** $d$. **Full-rank** if $d = n$.

### Fundamental Domain

$$\mathcal{F} = \left\{\sum_{i=1}^d x_i \mathbf{b}_i : 0 \leq x_i < 1\right\}$$

$$\text{vol}(\mathcal{F}) = \det(\mathcal{L}) = |\det(B)|$$

where $B = [\mathbf{b}_1 | \cdots | \mathbf{b}_d]$.

## Minkowski's Theorems

### First Theorem

**Theorem (Minkowski, 1896):** If $\mathcal{L} \subset \mathbb{R}^n$ is a full-rank lattice and $S \subset \mathbb{R}^n$ is convex, symmetric ($S = -S$), with $\text{vol}(S) > 2^n \det(\mathcal{L})$, then $S$ contains a nonzero lattice point.

### Successive Minima

The $i$-th successive minimum $\lambda_i(\mathcal{L})$:

$$\lambda_i(\mathcal{L}) = \min\{r : \dim(\text{span}(\mathcal{L} \cap B(0, r))) \geq i\}$$

**Minkowski's Second Theorem:**

$$\frac{2^n}{n!} \det(\mathcal{L}) \leq \prod_{i=1}^n \lambda_i(\mathcal{L}) \cdot V_n \leq 2^n \det(\mathcal{L})$$

where $V_n$ is the volume of the unit ball in $\mathbb{R}^n$.

## Subset Sum as a Lattice Problem

### The CJLOSS Lattice

Given a Subset Sum instance $\sum a_i x_i = t$ with $a_i \in \{0, \ldots, M-1\}$, construct the $(n+1) \times (n+1)$ lattice:

$$B = \begin{pmatrix} 1 & 0 & \cdots & 0 & a_1 \\ 0 & 1 & \cdots & 0 & a_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & a_n \\ 0 & 0 & \cdots & 0 & -t \end{pmatrix}$$

The lattice $\mathcal{L} = \{B^T z : z \in \mathbb{Z}^{n+1}\}$.

**Key observation:** If $x = (x_1, \ldots, x_n) \in \{0,1\}^n$ is a solution ($\sum a_i x_i = t$), then:

$$\mathbf{v} = (x_1, x_2, \ldots, x_n, 1) \cdot B = (x_1, \ldots, x_n, 0)$$

is a **short lattice vector** with $\|\mathbf{v}\| \leq \sqrt{n}$.

So **finding a Subset Sum solution reduces to finding a short vector in this lattice**.

### Density and Lattice Attacks

**Theorem (Lagarias-Odlyzko, 1985):** For density $d < 0.6463\ldots$ (the critical density for LLL), the CJLOSS lattice attack solves almost all random Subset Sum instances in polynomial time.

**Improved (Coster et al., 1992):** Density threshold raised to $d < 0.9408\ldots$ using a modified lattice.

**Modified lattice (CJLOSS):**

$$B' = \begin{pmatrix} 1 & 0 & \cdots & 0 & Na_1 \\ 0 & 1 & \cdots & 0 & Na_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & 1 & Na_n \\ 1/2 & 1/2 & \cdots & 1/2 & N(-t + \sum a_i / 2) \end{pmatrix}$$

for a large integer $N$. The target vector becomes $\mathbf{v} = (x_1 - 1/2, \ldots, x_n - 1/2, 0)$ with $\|\mathbf{v}\| = \sqrt{n}/2$.

## LLL Algorithm

### Gram-Schmidt Orthogonalization

Given basis $\mathbf{b}_1, \ldots, \mathbf{b}_n$, define:

$$\mathbf{b}_i^* = \mathbf{b}_i - \sum_{j=1}^{i-1} \mu_{i,j} \mathbf{b}_j^*, \quad \mu_{i,j} = \frac{\langle \mathbf{b}_i, \mathbf{b}_j^* \rangle}{\langle \mathbf{b}_j^*, \mathbf{b}_j^* \rangle}$$

### LLL-Reduced Basis

A basis is **LLL-reduced** (with parameter $\delta \in (1/4, 1)$) if:
1. **Size-reduced:** $|\mu_{i,j}| \leq 1/2$ for all $j < i$
2. **Lovász condition:** $\delta \|\mathbf{b}_{i-1}^*\|^2 \leq \|\mathbf{b}_i^* + \mu_{i,i-1} \mathbf{b}_{i-1}^*\|^2$ for all $i$

### LLL Guarantees

**Theorem (Lenstra-Lenstra-Lovász, 1982):** LLL runs in polynomial time $O(n^5 d \log^3 B)$ where $B = \max \|\mathbf{b}_i\|$, and produces a basis $\{\mathbf{b}_1', \ldots, \mathbf{b}_n'\}$ with:

$$\|\mathbf{b}_1'\| \leq 2^{(n-1)/2} \lambda_1(\mathcal{L})$$

The approximation factor $2^{(n-1)/2}$ is exponential in $n$, which is why LLL only works for low-density Subset Sum (the short vector is *very* short relative to the lattice).

### BKZ (Block Korkine-Zolotarev)

BKZ with block size $\beta$ achieves:

$$\|\mathbf{b}_1'\| \leq \beta^{(n-1)/(2(\beta-1))} \lambda_1(\mathcal{L})$$

For $\beta = n$: exact SVP (but exponential time).

BKZ-$\beta$ runs in time $2^{O(\beta)}$ per block, so total $2^{O(\beta)} \cdot \text{poly}(n)$.

**BKZ-2.0 (Chen-Nguyen, 2011):** Practical improvements using enumeration pruning.

## Shortest Vector Problem (SVP)

**Definition:** Given a lattice $\mathcal{L}$, find a nonzero vector $\mathbf{v} \in \mathcal{L}$ minimizing $\|\mathbf{v}\|$.

**Hardness:**
- SVP is NP-hard under randomized reductions (Ajtai, 1998)
- SVP is NP-hard to approximate within any constant factor (Khot, 2005)
- Best algorithm: $2^{O(n)}$ time, $2^{O(n)}$ space (enumeration/sieving)

### Closest Vector Problem (CVP)

**Definition:** Given $\mathcal{L}$ and target $\mathbf{t}$, find $\mathbf{v} \in \mathcal{L}$ minimizing $\|\mathbf{v} - \mathbf{t}\|$.

CVP is at least as hard as SVP. Subset Sum reduces to CVP (find the lattice point closest to a target derived from $t$).

## Geometry of Numbers Applications

### Minkowski's Theorem Applied to Subset Sum

For a Subset Sum instance with $n$ elements from $\{1, \ldots, M\}$:

The CJLOSS lattice has $\det(\mathcal{L}) = M$. By Minkowski:

$$\lambda_1(\mathcal{L}) \leq \sqrt{n+1} \cdot M^{1/(n+1)}$$

If $M^{1/(n+1)} \ll 1$ (i.e., $M \ll 1$, meaning density $d = n/\log M \gg 1$), then the shortest vector is very short → many solutions exist (pigeonhole).

If $M^{1/(n+1)} \gg \sqrt{n}$ (i.e., density $d \ll 1$), then the solution vector $(x_1, \ldots, x_n, 0)$ is the shortest vector → LLL can find it.

### Gaussian Heuristic

The expected number of lattice points in a region $R$:

$$\#(\mathcal{L} \cap R) \approx \frac{\text{vol}(R)}{\det(\mathcal{L})}$$

For Subset Sum: the "solution ball" has volume $\approx V_{n+1}(\sqrt{n})$, and $\det(\mathcal{L}) = M$.

Expected number of solutions $\approx V_{n+1}(\sqrt{n}) / M$.

When $n / \log_2 M \approx 1$ (critical density): expected number of solutions $\approx 1$.

## Lattice-Based Cryptography Connection

Subset Sum hardness at critical density underlies:

### Ajtai-Dwork Cryptosystem

Based on the hardness of approximating SVP within polynomial factors in worst case.

### NTRU

Operates on the polynomial ring $\mathbb{Z}[x]/(x^n - 1)$, which defines a lattice. Key recovery ≈ finding short vectors.

### Learning With Errors (LWE)

**Definition:** Given $(\mathbf{A}, \mathbf{b} = \mathbf{A}\mathbf{s} + \mathbf{e})$ where $\mathbf{A} \in \mathbb{Z}_q^{m \times n}$, $\mathbf{s} \in \mathbb{Z}_q^n$, $\mathbf{e}$ small error, find $\mathbf{s}$.

**Connection to Subset Sum:** When $\mathbf{e} = 0$ and $\mathbf{s} \in \{0,1\}^n$, LWE becomes exactly Subset Sum (modular version).

$$\text{Subset Sum} \subseteq \text{LWE (no error)} \subseteq \text{LWE (with error)}$$

### Regev's Theorem (2005)

**Theorem:** LWE is at least as hard as worst-case lattice problems (GapSVP, SIVP) with polynomial approximation factors.

This gives a **worst-case to average-case reduction** for lattice problems, which Subset Sum lacks (Impagliazzo-Naor gives a weaker version).

## Lean Formalization Prospects

### In Mathlib
- `Mathlib.Analysis.InnerProductSpace.GramSchmidtOrtho` — Gram-Schmidt
- `Mathlib.LinearAlgebra.Matrix.Determinant` — determinants
- `Mathlib.Analysis.Normed.Group.Basic` — normed groups

### Formalization Targets
1. **The CJLOSS lattice construction** — define the lattice from a Subset Sum instance
2. **Short vector ↔ solution correspondence** — the key reduction
3. **Minkowski's first theorem** — would enable density arguments
4. **LLL correctness** — very ambitious but would be landmark
