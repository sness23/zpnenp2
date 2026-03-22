# Geometric Complexity Theory (GCT) & Subset Sum

## Overview

**Geometric Complexity Theory** (Mulmuley-Sohoni, 2001) is the most ambitious program for proving P ≠ NP (and related separations) using algebraic geometry and representation theory.

## The Permanent vs Determinant Problem

### Setup

**Valiant's Hypothesis (algebraic P ≠ NP):** The permanent of an $n \times n$ matrix cannot be expressed as the determinant of an $m \times m$ matrix with $m = \text{poly}(n)$.

$$\text{perm}_n(X) = \sum_{\sigma \in S_n} \prod_{i=1}^n x_{i,\sigma(i)}$$

$$\det_m(Y) = \sum_{\sigma \in S_m} \text{sgn}(\sigma) \prod_{i=1}^m y_{i,\sigma(i)}$$

**Question:** What is the minimum $m$ such that $\text{perm}_n = \det_m$ (as an affine projection)?

**Known:** $m \geq 2^n - 1$ is needed (Mignon-Ressayre, 2004, for characteristic ≠ 2).

### GCT Approach

1. View $\text{det}_m$ and $\text{perm}_n$ as points in the space of homogeneous polynomials $\text{Sym}^n(\mathbb{C}^{m^2})$
2. Their **orbit closures** under $GL_{m^2}$ action are algebraic varieties
3. **Separation:** Find a polynomial vanishing on $\overline{GL \cdot \det_m}$ but not on $\text{perm}_n$ (an **obstruction**)
4. Use **representation theory** to find such obstructions

### Obstructions as Representations

A **GCT obstruction** is an irreducible $GL_{m^2}$-representation $V_\lambda$ that appears in:

$$\mathbb{C}[\overline{GL \cdot \text{perm}_n}] \text{ but not in } \mathbb{C}[\overline{GL \cdot \det_m}]$$

(or vice versa, depending on formulation).

**Key theorem (GCT):** If $\text{perm}_n \neq \det_m$ (as affine projection), then such an obstruction exists.

## Representation Theory Background

### Irreducible Representations of $GL_n$

Irreps of $GL_n(\mathbb{C})$ are indexed by **partitions** $\lambda = (\lambda_1 \geq \lambda_2 \geq \cdots \geq \lambda_n)$:

$$V_\lambda = \text{Schur functor } \mathbb{S}_\lambda(\mathbb{C}^n)$$

**Dimension:** Given by the hook-length formula:

$$\dim V_\lambda = \prod_{(i,j) \in \lambda} \frac{n + j - i}{h(i,j)}$$

where $h(i,j) = \lambda_i + \lambda_j' - i - j + 1$ is the hook length.

### Plethysm

The **plethysm** $\text{Sym}^d(V_\lambda)$ decomposes as:

$$\text{Sym}^d(V_\lambda) = \bigoplus_\mu c_{\lambda,d}^\mu V_\mu$$

Computing plethysm coefficients is **$\#P$-hard** (Bürgisser-Ikenmeyer, 2013).

**Irony:** The very coefficients needed to prove P ≠ NP via GCT are themselves computationally hard to determine.

## Connections to Subset Sum

### Kronecker Coefficients

The **Kronecker coefficient** $g(\lambda, \mu, \nu)$ is the multiplicity of $V_\nu$ in $V_\lambda \otimes V_\mu$ (as $S_n$-representations):

$$V_\lambda \otimes V_\mu = \bigoplus_\nu g(\lambda, \mu, \nu) V_\nu$$

**Connection to Subset Sum:** Computing Kronecker coefficients reduces to counting certain **Subset Sum-like** problems over integer partitions.

**Theorem (Bürgisser-Ikenmeyer-Panova):** Deciding positivity of Kronecker coefficients is NP-hard.

### Littlewood-Richardson Coefficients

$$V_\lambda \otimes V_\mu = \bigoplus_\nu c_{\lambda\mu}^\nu V_\nu \quad \text{(as } GL_n \text{-reps)}$$

The $c_{\lambda\mu}^\nu$ can be computed by the **Littlewood-Richardson rule** (a combinatorial algorithm involving semistandard Young tableaux).

**Connection:** The LR rule involves a kind of "constrained subset sum" on tableaux entries.

### Weight Multiplicities

The **weight multiplicity** $m_\lambda(\mu)$ = multiplicity of weight $\mu$ in $V_\lambda$.

$$m_\lambda(\mu) = \#\{\text{semistandard tableaux of shape } \lambda \text{ and weight } \mu\}$$

This is a **counting** problem related to integer partitions and subset sums.

**Kostant's formula:**

$$m_\lambda(\mu) = \sum_{w \in W} (-1)^{l(w)} P(w(\lambda + \rho) - (\mu + \rho))$$

where $P$ is the **Kostant partition function** — counting representations of a weight as a sum of positive roots. This is a **generalized Subset Sum**.

## The GCT Barriers

### Bürgisser-Ikenmeyer-Panova (2019)

**Theorem:** "Occurrence obstructions" (where a representation appears in one orbit closure but not the other) do **not** suffice to separate $\text{perm}_n$ from $\text{det}_m$ for $m = n^{O(1)}$.

**Implication:** GCT needs **multiplicity obstructions** (comparing how many times a representation appears), which are even harder to find.

### The Positivity Barrier

Deciding whether a given representation is an obstruction requires computing plethysm/Kronecker coefficients — both $\#P$-hard problems.

**Paradox:** To prove P ≠ NP, we may need to solve $\#P$-hard problems.

## Subset Sum-Specific GCT

### Arithmetic Circuit Complexity

Subset Sum has an arithmetic circuit of size $O(nt)$:

$$f(x_1, \ldots, x_n) = \sum a_i x_i - t$$

The **circuit complexity** of the Subset Sum polynomial is $O(n)$ (it's a linear form).

But the **decision problem** (is the output zero for some $\{0,1\}$ input?) has exponential complexity (unless P = NP).

**GCT perspective:** The gap between algebraic complexity ($O(n)$) and Boolean complexity ($2^{\Omega(n)}$ conjectured) is where the action is.

## Lean Formalization

### Feasibility

GCT is extremely abstract and requires deep algebraic geometry and representation theory. Formalization in Lean would require:

1. **Symmetric group representations** — partially in Mathlib
2. **Schur functors** — not in Mathlib
3. **Plethysm** — not in Mathlib
4. **Orbit closures** — requires algebraic geometry

### Realistic Targets
1. **Kostant partition function** — a generalized Subset Sum, directly relevant
2. **Littlewood-Richardson rule** — combinatorial, formalizable
3. **Hook-length formula** — clean combinatorial identity
4. **Statement of Valiant's hypothesis** — can state without full proof
