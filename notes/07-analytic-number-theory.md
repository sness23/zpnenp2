# Analytic Number Theory & Subset Sum

## The Circle Method (Hardy-Littlewood-Vinogradov)

The most powerful analytic technique for additive problems. Core idea: use Fourier analysis on $\mathbb{Z}$ (or $\mathbb{Z}/M\mathbb{Z}$) to count solutions.

### Setup

The number of Subset Sum solutions:

$$N(t) = \#\{x \in \{0,1\}^n : \sum a_i x_i = t\}$$

**Fourier representation:**

$$N(t) = \int_0^1 F(\alpha) e(-\alpha t)\, d\alpha$$

where $e(\theta) = e^{2\pi i \theta}$ and the **generating function:**

$$F(\alpha) = \prod_{i=1}^n (1 + e(\alpha a_i))$$

### Major and Minor Arcs

Partition $[0, 1)$ into:

**Major arcs** $\mathfrak{M}$: neighborhoods of rationals $a/q$ with small $q$:

$$\mathfrak{M}(q, a) = \left\{\alpha : \left|\alpha - \frac{a}{q}\right| < \frac{P}{qN}\right\}$$

where $P$ is a parameter and $N = \sum a_i$.

**Minor arcs** $\mathfrak{m} = [0,1) \setminus \mathfrak{M}$.

### Major Arc Contribution

Near $\alpha = a/q$, write $\alpha = a/q + \beta$:

$$F(a/q + \beta) \approx \frac{1}{q} S(q, a) \cdot I(\beta)$$

where:
- $S(q, a) = \sum_{r=0}^{q-1} e(ar^2/q)$ is a **Gauss-type sum** (adapted to our $a_i$)
- $I(\beta) = \prod_{i=1}^n (1 + e(\beta a_i))$ is the continuous integral

The **singular series:**

$$\mathfrak{S}(t) = \sum_{q=1}^\infty \sum_{\substack{a=0 \\ \gcd(a,q)=1}}^{q-1} \frac{S(q,a)}{q^n} e(-at/q)$$

**When $\mathfrak{S}(t) > 0$:** there are no local (modular) obstructions to $t$ being a subset sum.

### Minor Arc Bound

Need: $|F(\alpha)|$ is small on $\mathfrak{m}$.

**Weyl's bound** (for structured $a_i$): If $\alpha$ is far from rationals with small denominators:

$$|F(\alpha)| \leq 2^n \cdot n^{-c}$$

for some $c > 0$ depending on the Diophantine properties of $\alpha$.

### Application to Subset Sum

**Theorem (informal):** For "generic" instances with $n$ elements from $\{1, \ldots, M\}$:

$$N(t) \approx \frac{2^n}{M} \cdot \mathfrak{S}(t)$$

when $2^n \gg M$ (high density). The factor $2^n / M$ is the "expected" number of solutions by counting.

At critical density $d = 1$: $M \approx 2^n$, so $N(t) \approx \mathfrak{S}(t) \approx O(1)$. This is where the method breaks down and the problem is hardest.

## Exponential Sums

### Gauss Sums

$$G(a, q) = \sum_{x=0}^{q-1} e(ax^2/q)$$

$$|G(a, q)| = \sqrt{q} \quad \text{for } \gcd(a, q) = 1$$

### Complete Exponential Sums for Subset Sum

$$S(\alpha) = \prod_{i=1}^n (1 + e(\alpha a_i)) = \sum_{I \subseteq [n]} e\left(\alpha \sum_{i \in I} a_i\right)$$

**Bound:** $|S(\alpha)| \leq 2^n$ always, with equality only at $\alpha = 0$.

**Average:** $\int_0^1 |S(\alpha)|^2 d\alpha = 2^n$ (Parseval).

### Weyl Sums and Discrepancy

For the sequence $\{a_i \alpha \mod 1\}$, the **Weyl sum:**

$$W_N(\alpha) = \sum_{i=1}^n e(\alpha a_i)$$

**Weyl's equidistribution theorem:** If $\{a_i \alpha\}$ is equidistributed mod 1, then $|W_N(\alpha)| = o(N)$ for irrational $\alpha$.

**Erdős-Turán inequality:** The discrepancy $D_N$ of $\{a_i \alpha\}$ satisfies:

$$D_N \leq \frac{1}{H+1} + \sum_{h=1}^H \frac{1}{h} |W_N(h\alpha)|$$

## Generating Functions (Analytic)

### Dirichlet Series Connection

The **partition function** approach: define

$$\zeta_A(s) = \prod_{a \in A} \frac{1}{1 - a^{-s}}$$

This is a Dirichlet series whose coefficients count representations.

For Subset Sum (each element used 0 or 1 times):

$$P_A(s) = \prod_{a \in A} (1 + a^{-s})$$

### Saddle-Point Method

For large $n$, estimate $N(t)$ via saddle-point:

$$N(t) = \frac{1}{2\pi i} \oint \frac{F_A(z)}{z^{t+1}} dz$$

where $F_A(z) = \prod (1 + z^{a_i})$. The saddle point $z_0$ satisfies:

$$\frac{z_0 F_A'(z_0)}{F_A(z_0)} = t$$

i.e., $\sum \frac{a_i z_0^{a_i}}{1 + z_0^{a_i}} = t$.

## Vinogradov's Method

Vinogradov's improvement of the circle method gives better minor arc bounds.

**Key idea:** Instead of Weyl differencing, use bilinear forms:

$$\left|\sum_{n} e(\alpha f(n))\right|^2 = \sum_{h} \sum_{n} e(\alpha(f(n+h) - f(n)))$$

**Application to Subset Sum:** When $a_i$ have arithmetic structure (e.g., $a_i = i^k$), Vinogradov's bounds apply.

## Sieve Methods

### Large Sieve Inequality

$$\sum_{r=1}^R |S(\alpha_r)|^2 \leq (2^n + R) \cdot 2^n$$

when $\|\alpha_r - \alpha_s\| \geq \delta$ for all $r \neq s$.

This bounds how "spread out" the Subset Sum generating function can be at well-spaced points — useful for showing most targets are achievable.

### Selberg Sieve

Can be adapted to count the number of subsets avoiding certain residue conditions.

## Connection to $L$-functions

### Modular Subset Sum and Characters

For Subset Sum mod $p$, use Dirichlet characters $\chi$:

$$N(t, p) = \frac{1}{p} \sum_{\chi \mod p} \bar{\chi}(t) \prod_{i=1}^n (1 + \chi(a_i))$$

The contribution of the principal character $\chi_0$ gives:

$$N(t, p) \approx \frac{2^n}{p} + \frac{1}{p} \sum_{\chi \neq \chi_0} \bar{\chi}(t) \prod_{i=1}^n (1 + \chi(a_i))$$

**If** the character sums are small (GRH-like bounds), then $N(t, p) \approx 2^n / p$ — uniform distribution of subset sums mod $p$.

## Lean Formalization

### Feasible Targets
1. **Exponential sum identities** — algebraic, not analytic
2. **Parseval for finite groups** — already in Mathlib
3. **Character sum formulation** — clean algebraic framework

### Ambitious Targets
4. **Circle method setup** — would need integration theory
5. **Weyl bounds** — requires analytic estimates
6. **Singular series convergence** — deep analysis

### Mathlib Resources
- `Mathlib.Analysis.Fourier` — Fourier analysis
- `Mathlib.NumberTheory.LSeries` — L-functions
- `Mathlib.NumberTheory.DirichletCharacter` — characters
