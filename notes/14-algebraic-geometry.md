# Algebraic Geometry & Subset Sum

## Polynomial Systems Formulation

Subset Sum as a system of polynomial equations over $\mathbb{F}$ (any field):

$$\begin{cases}
\sum_{i=1}^n a_i x_i = t & \text{(sum constraint)} \\
x_i^2 - x_i = 0 & \text{for } i = 1, \ldots, n \quad \text{(Boolean constraint)}
\end{cases}$$

This defines an **algebraic variety:**

$$V = V(f_0, f_1, \ldots, f_n) \subseteq \mathbb{A}^n$$

where $f_0 = \sum a_i x_i - t$ and $f_i = x_i^2 - x_i$.

**Subset Sum has a solution iff $V(\overline{\mathbb{F}}) \cap \{0,1\}^n \neq \emptyset$.**

## Hilbert's Nullstellensatz

**Theorem (Hilbert):** The polynomial system $\{f_1 = 0, \ldots, f_m = 0\}$ has **no** solution over $\overline{\mathbb{F}}$ iff:

$$\exists g_1, \ldots, g_m \in \mathbb{F}[x_1, \ldots, x_n] : \sum g_i f_i = 1$$

### Nullstellensatz Certificate for Subset Sum

For a NO instance of Subset Sum, a Nullstellensatz certificate is:

$$g_0 \cdot \left(\sum a_i x_i - t\right) + \sum_{i=1}^n g_i \cdot (x_i^2 - x_i) = 1$$

The **degree** of this certificate (max degree of $g_i f_i$) is the key complexity measure.

**Lower bound (Grigoriev, 1998):** Random instances of Subset Sum over $\mathbb{F}_p$ require Nullstellensatz certificates of degree $\Omega(n)$.

**Upper bound:** Always $\leq n + 1$ (by Bézout's theorem: $2^n$ is the Bézout bound for $n$ degree-2 equations and 1 degree-1 equation).

### Effective Nullstellensatz

**Theorem (Kollár, 1988):** If $f_1, \ldots, f_m$ have no common zero and $\deg f_i \leq d$, then:

$$\sum g_i f_i = 1 \text{ with } \deg g_i \leq \max(3, d)^n$$

For Subset Sum: $d = 2$, so certificates of degree $\leq 3^n$ always exist. But the *actual* degree is $O(n)$ (since we have $n$ degree-2 equations plus one linear).

## Gröbner Bases

### Computing Solutions via Gröbner Bases

**Input:** Ideal $I = \langle f_0, f_1, \ldots, f_n \rangle$ where $f_0 = \sum a_i x_i - t$, $f_i = x_i^2 - x_i$.

**Compute** a Gröbner basis $G$ of $I$ w.r.t. lexicographic order.

**If** $1 \in G$: NO instance.
**If** $1 \notin G$: read off solutions from the triangular shape of $G$.

### Complexity of Gröbner Basis Computation

**General:** Doubly exponential in $n$ (Mayr-Meyer).

**For Boolean systems ($x_i^2 = x_i$):** The ideal $I$ has $\leq 2^n$ zeros, so Gröbner basis computation over $\mathbb{Q}$ takes $O(2^n \cdot \text{poly}(n))$ — no better than exhaustive search.

**Over $\mathbb{F}_2$:** The field equations $x_i^2 = x_i$ are automatic, and the Gröbner basis w.r.t. lex order is equivalent to Gaussian elimination on the "extended" system → can be faster for structured instances.

### XL Algorithm

**Extended Linearization (Courtois et al., 2000):**

1. Multiply all equations by all monomials up to degree $D$
2. Linearize: treat each monomial as a new variable
3. Solve the linear system

**For Subset Sum with Boolean constraints:** The monomials are multilinear (degree $\leq n$), so the number of "variables" is $\sum_{k=0}^D \binom{n}{k}$.

At degree $D = n$: full linearization, $2^n$ variables → brute force.

At degree $D = O(\sqrt{n})$: the system may become determined for some instances → subexponential algorithm (heuristic, not proven).

## Algebraic Complexity Theory

### Valiant's Classes VP and VNP

**VP:** Families of polynomials computable by polynomial-size arithmetic circuits.

**VNP:** Families of polynomials obtainable from VP by exponential summation:

$$f_n(x) = \sum_{e \in \{0,1\}^m} g(x, e)$$

where $g \in \text{VP}$.

**Subset Sum polynomial:**

$$P_n(a_1, \ldots, a_n, t) = \sum_{x \in \{0,1\}^n} \prod_{i=1}^n x_i^{a_i} \cdot [{\textstyle\sum} a_i x_i = t]$$

This is in **VNP** (by definition — sum over Boolean vectors).

**VP vs VNP** is the algebraic analog of P vs NP.

### Permanent vs Determinant

**Valiant's Theorem:** The permanent is VNP-complete:

$$\text{perm}(A) = \sum_{\sigma \in S_n} \prod_{i=1}^n A_{i,\sigma(i)}$$

**Connection:** If $\text{perm}$ requires exponential-size determinantal representations, then VP ≠ VNP.

## Tropical Geometry

### Tropical Semiring

$(\mathbb{R} \cup \{\infty\}, \min, +)$: addition is $\min$, multiplication is $+$.

**Tropical Subset Sum:**

$$\min_{x \in \{0,1\}^n} \left|\sum a_i x_i - t\right|$$

The tropical variety of the Subset Sum polynomial encodes the "optimal deviation" from the target.

### Newton Polytope

The **Newton polytope** of $F_A(x) = \prod(1 + x^{a_i})$ is:

$$\text{Newt}(F_A) = \text{conv}\left\{\sum_{i \in I} a_i : I \subseteq [n]\right\} = [0, \sum a_i] \cap \mathbb{Z}$$

The vertices of the Newton polytope are the extreme achievable sums.

## Intersection Theory

### Bézout's Theorem

**Theorem:** $n$ hypersurfaces of degrees $d_1, \ldots, d_n$ in $\mathbb{P}^n$ intersect in at most $\prod d_i$ points (counted with multiplicity).

**For Subset Sum:** $n$ quadrics ($x_i^2 = x_i$) and 1 hyperplane ($\sum a_i x_i = t$):

$$\#\text{solutions} \leq 2^n \cdot 1 = 2^n$$

This is tight: there can be $2^n$ solutions (e.g., $a_i = 0$ for all $i$, $t = 0$).

## Lean Formalization

### Mathlib Resources
- `Mathlib.RingTheory.Polynomial.Basic` — polynomials
- `Mathlib.RingTheory.Ideal.Basic` — ideals
- `Mathlib.RingTheory.MvPolynomial` — multivariate polynomials
- `Mathlib.AlgebraicGeometry.PrimeSpectrum` — Spec

### Targets
1. **Subset Sum as algebraic variety** — define the ideal
2. **Nullstellensatz certificate for NO instances** — existence proof
3. **Bézout bound** — $\leq 2^n$ solutions
4. **Boolean ideal** — properties of $\langle x_i^2 - x_i \rangle$
