# Additive Number Theory & Subset Sum

## Classical Additive Problems

Subset Sum is fundamentally a problem in **additive number theory**: given a finite set $A$ of integers and a target $t$, does $t$ lie in the sumset $\Sigma(A)$?

### Partition Function

The number of ways to write $n$ as a sum of positive integers (without regard to order):

$$p(n) \sim \frac{1}{4n\sqrt{3}} e^{\pi\sqrt{2n/3}}$$

(Hardy-Ramanujan asymptotic, 1918)

Counting Subset Sum solutions is a **restricted** partition problem where:
- Elements come from a specific set $A$ (not all positive integers)
- Each element used at most once
- Order doesn't matter

### Generating Functions

The subset sum generating function for $A = \{a_1, \ldots, a_n\}$:

$$F_A(x) = \prod_{i=1}^n (1 + x^{a_i})$$

Then $t \in \Sigma(A)$ iff the coefficient $[x^t] F_A(x) \neq 0$.

The number of solutions: $\#\{I \subseteq [n] : \sum_{i \in I} a_i = t\} = [x^t] F_A(x)$.

**Algorithmic consequence:** Evaluate $F_A(x)$ modulo $x^{t+1}$ using polynomial multiplication:
- Naive: $O(nt)$ — the standard DP algorithm
- FFT-based: $O(n \cdot t \log t)$ or better with structured inputs

### Waring's Problem Connection

**Waring's problem:** Every positive integer is a sum of at most $g(k)$ perfect $k$-th powers.

$$g(k) = 2^k + \left\lfloor (3/2)^k \right\rfloor - 2$$

This is a *universal* Subset Sum problem where $A = \{1^k, 2^k, 3^k, \ldots\}$ and we ask if every $t$ is achievable.

The **Vinogradov bound** (1935): Every sufficiently large odd number is a sum of three primes.

$$N = p_1 + p_2 + p_3 \quad \text{for all odd } N > N_0$$

### Goldbach-type Problems

These are Subset Sum over the set of primes:
- **Goldbach's conjecture:** $\Sigma_2(\mathbb{P}) \supseteq \{n \in 2\mathbb{Z} : n > 2\}$
- **Ternary Goldbach (Vinogradov):** $\Sigma_3(\mathbb{P}) \supseteq \{n \in 2\mathbb{Z}+1 : n > N_0\}$

## Erdős-Ginzburg-Ziv (EGZ) Theorem

**Theorem (EGZ, 1961):** Among any $2n - 1$ integers, there exist $n$ whose sum is divisible by $n$.

Equivalently: if $|A| \geq 2n - 1$ and $A$ is a multiset over $\mathbb{Z}/n\mathbb{Z}$, then there exists $B \subseteq A$ with $|B| = n$ and $\sum_{b \in B} b \equiv 0 \pmod{n}$.

**Proof sketch (Chevalley-Warning for prime $n = p$):**

Consider the polynomial over $\mathbb{F}_p$:

$$f(x_1, \ldots, x_{2p-1}) = \left(\sum_{i=1}^{2p-1} a_i x_i\right)^{p-1} \cdot \left(\sum_{i=1}^{2p-1} x_i^{p-1} - 1\right) \cdot \prod_{k=0}^{p-1}\left(\sum_{i=1}^{2p-1} x_i^{p-1} - k\right)$$

Use Chevalley-Warning: $\deg f < (2p-1)$ (number of variables) implies $|\{x : f(x) = 0\}| \equiv 0 \pmod{p}$. Since the zero vector is a root, there must be a nonzero root.

**Alternative proof (Combinatorial Nullstellensatz):**

Apply Alon's theorem to:

$$g(x_1, \ldots, x_{2p-1}) = \left(\sum a_i x_i\right)^{p-1} \cdot \prod_{i=1}^{2p-1} x_i^{p-1}$$

## Davenport Constant

**Definition:** $D(G)$ is the smallest $d$ such that every sequence of length $d$ over $G$ contains a nonempty zero-sum subsequence.

**Theorem:** $D(\mathbb{Z}/n\mathbb{Z}) = n$.

| Group $G$ | $D(G)$ | Status |
|-----------|--------|--------|
| $\mathbb{Z}/n\mathbb{Z}$ | $n$ | Proved (formalized in zpnenp) |
| $\mathbb{Z}/n_1\mathbb{Z} \oplus \mathbb{Z}/n_2\mathbb{Z}$ | $n_1 + n_2 - 1$ | Proved |
| $\mathbb{Z}/n\mathbb{Z}^r$ (rank $r$) | $r(n-1) + 1$ | Proved for $r \leq 2$, open for $r \geq 3$ |
| General finite abelian $G = \bigoplus \mathbb{Z}/n_i\mathbb{Z}$ | $1 + \sum (n_i - 1)$ | **Conjectured** |

### Inverse Davenport Theory

**Question:** What do maximal zero-sum free sequences look like?

**Theorem (formalized in zpnenp):** A sequence of length $n - 1$ over $\mathbb{Z}/n\mathbb{Z}$ is zero-sum free if and only if it consists of $n - 1$ copies of a single unit element.

**Proof idea:** The prefix sums of a zero-sum free sequence form an injective map into $\mathbb{Z}/n\mathbb{Z} \setminus \{0\}$, hence a bijection. The adjacent-swap argument shows all elements must be equal.

## Schur Numbers

**Schur's theorem (1916):** For every $r$, there exists $S(r)$ such that any $r$-coloring of $\{1, \ldots, S(r)\}$ contains a monochromatic solution to $x + y = z$.

$$S(1) = 1, \quad S(2) = 4, \quad S(3) = 13, \quad S(4) = 44, \quad S(5) = 160$$

This is a Ramsey-theoretic Subset Sum: find $a, b, c$ in the same color class with $a + b = c$.

## Sidon Sets (B_h Sets)

A **Sidon set** (or $B_2$ set) is $A$ where all pairwise sums $a + b$ ($a \leq b$) are distinct:

$$|A + A| = \binom{|A|}{2} + |A|$$

**Relevance:** Sidon sets are "anti-structured" from the Subset Sum perspective — they maximize the number of distinct achievable sums.

**Bounds:** A Sidon set in $\{1, \ldots, N\}$ has $|A| \leq \sqrt{N} + O(N^{1/4})$.

## Sumfree Sets

A **sum-free set** $A$ is one where $A \cap (A + A) = \emptyset$: no element is the sum of two others.

**Theorem (Eberhard-Green-Manners, 2014):** The number of sum-free subsets of $\{1, \ldots, n\}$ is $2^{n/2 + o(n)}$.

**Connection to Subset Sum:** Sum-free sets are exactly the sets where the target
$t$ is never achievable as a 2-element subset sum when $t \in A$.

## The Coin Problem

**Frobenius number:** Given coprime positive integers $a_1, \ldots, a_n$, the largest integer NOT representable as a non-negative integer combination:

$$g(a_1, \ldots, a_n) = \max\{t \in \mathbb{Z}_{\geq 0} : t \notin \mathbb{N} a_1 + \cdots + \mathbb{N} a_n\}$$

For two coprime integers: $g(a, b) = ab - a - b$.

**Relation to Subset Sum:** The coin problem is Subset Sum with *repetitions allowed* (unbounded knapsack). The Frobenius number marks the phase transition: beyond it, all targets are achievable.

## Lean Formalization Targets

### High Priority
1. **EGZ for prime $p$** — Chevalley-Warning proof is clean
2. **Davenport constant computations** — extend to $\mathbb{Z}/n_1\mathbb{Z} \oplus \mathbb{Z}/n_2\mathbb{Z}$
3. **Generating function characterization** — connect `Finset.sum` to formal power series

### Mathlib Resources
- `Mathlib.RingTheory.Polynomial.ChevalleyWarning` — Chevalley-Warning theorem
- `Mathlib.Combinatorics.Additive.ErdosGinzburgZiv` — EGZ (recently added)
- `Mathlib.RingTheory.PowerSeries` — Formal power series
- `Mathlib.NumberTheory.Padics` — p-adic methods
