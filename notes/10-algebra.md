# Algebra & Group Theory & Subset Sum

## Zero-Sum Problems over Abelian Groups

The modular Subset Sum problem is fundamentally a question about **abelian groups**: given elements $a_1, \ldots, a_n \in G$ (a finite abelian group), find a nonempty subset summing to a target $t \in G$.

### Structure Theorem for Finite Abelian Groups

Every finite abelian group:

$$G \cong \mathbb{Z}/n_1\mathbb{Z} \oplus \mathbb{Z}/n_2\mathbb{Z} \oplus \cdots \oplus \mathbb{Z}/n_r\mathbb{Z}$$

with $n_1 \mid n_2 \mid \cdots \mid n_r$.

The **rank** $r$ and **exponent** $\exp(G) = n_r$ determine the zero-sum constants.

### Davenport Constant for General Groups

$$D(G) = 1 + d(G) \quad \text{where} \quad d(G) = \max\{|S| : S \text{ zero-sum free}\}$$

**Known:**
- $d(\mathbb{Z}/n\mathbb{Z}) = n - 1$
- $d(\mathbb{Z}/m\mathbb{Z} \oplus \mathbb{Z}/n\mathbb{Z}) = m + n - 2$ (for $m \mid n$)
- $d(G) \geq \sum (n_i - 1)$ for $G = \bigoplus \mathbb{Z}/n_i\mathbb{Z}$ (lower bound always holds)
- **Conjecture:** $d(G) = \sum (n_i - 1)$ (equality conjectured)

### Krull Monoids and Factorization

A **Krull monoid** $H$ has a divisor theory $H \hookrightarrow \mathcal{F}(P)$ (free abelian monoid on primes $P$), and the **class group** $G = \mathcal{F}(P) / H$ governs factorization.

**Key connection:** Factorization lengths in $H$ correspond to zero-sum sequences over $G$.

$$\rho(H) = \frac{D(G)}{2} \quad \text{(elasticity)}$$

$$\Delta(H) = \{|l - l'| : l, l' \text{ consecutive lengths}\} \quad \text{governed by zero-sum theory}$$

## Ring Theory Connections

### Polynomial Rings and Subset Sum

The Subset Sum generating polynomial:

$$f_A(x) = \prod_{a \in A} (1 + x^a) \in \mathbb{Z}[x]$$

$t \in \Sigma(A)$ iff $[x^t] f_A(x) \neq 0$.

**Over $\mathbb{F}_2[x]$:** $f_A(x) \mod 2$ encodes whether the number of solutions is odd.

### Ideal Theory

Subset Sum can be viewed as membership in a **sumset ideal:**

$$I_A = \{t \in \mathbb{Z} : t \in \Sigma(A)\}$$

This is not an ideal in the ring-theoretic sense, but it's closed under certain operations and has structure related to numerical semigroups.

### Numerical Semigroups

A **numerical semigroup** $S = \langle a_1, \ldots, a_n \rangle$ is the set of all non-negative integer combinations $\sum c_i a_i$ (with $c_i \geq 0$).

**Frobenius number:** $g(S) = \max(\mathbb{Z}_{\geq 0} \setminus S)$ exists iff $\gcd(a_1, \ldots, a_n) = 1$.

**Subset Sum vs. Numerical Semigroup:** Subset Sum restricts $c_i \in \{0, 1\}$; the numerical semigroup allows $c_i \in \mathbb{N}$.

## Group Algebras

The **group algebra** $\mathbb{C}[G]$ for a finite abelian group $G$:

$$\mathbb{C}[G] = \left\{\sum_{g \in G} c_g \cdot g : c_g \in \mathbb{C}\right\}$$

The Subset Sum generating function in $\mathbb{C}[G]$:

$$F_A = \prod_{a \in A} (1 + a) \in \mathbb{C}[G]$$

**Fourier transform on $\mathbb{C}[G]$:** Decompose via characters $\hat{G}$:

$$\mathbb{C}[G] \cong \bigoplus_{\chi \in \hat{G}} \mathbb{C}$$

$$F_A \mapsto \left(\prod_{a \in A} (1 + \chi(a))\right)_{\chi \in \hat{G}}$$

## Representation Theory

### Characters and Subset Sum

The number of Subset Sum solutions (target $t$ in group $G$):

$$N(t) = \frac{1}{|G|} \sum_{\chi \in \hat{G}} \overline{\chi(t)} \prod_{a \in A} (1 + \chi(a))$$

**Bound using character sums:** If $|\prod (1 + \chi(a))| \leq \varepsilon \cdot 2^n$ for all $\chi \neq \chi_0$:

$$\left|N(t) - \frac{2^n}{|G|}\right| \leq \varepsilon \cdot 2^n \cdot \frac{|G| - 1}{|G|} \leq \varepsilon \cdot 2^n$$

So bounded character sums → nearly uniform distribution of subset sums.

### Representations of $S_n$ and Subset Sum

The symmetric group $S_n$ acts on $\{0,1\}^n$ by permuting coordinates. The Subset Sum predicate $f(x) = [{\sum a_i x_i = t}]$ is **not** $S_n$-invariant (unless all $a_i$ are equal), but its **complexity** relates to which irreducible representations of $S_n$ appear in its decomposition.

## Galois Theory Connection

### Algebraic Integers and Subset Sum

For a cyclotomic field $\mathbb{Q}(\zeta_p)$ with $\zeta_p = e^{2\pi i/p}$:

The Subset Sum generating function evaluated at $\zeta_p$:

$$F_A(\zeta_p) = \prod_{a \in A} (1 + \zeta_p^a) \in \mathbb{Z}[\zeta_p]$$

This is an **algebraic integer**. Its norm:

$$N_{\mathbb{Q}(\zeta_p)/\mathbb{Q}}(F_A(\zeta_p)) = \prod_{k=1}^{p-1} \prod_{a \in A} (1 + \zeta_p^{ka})$$

**Relevance:** The norm is a rational integer encoding information about the distribution of subset sums mod $p$ across all residue classes simultaneously.

## Commutative Algebra

### Hilbert Function of Subset Sum

Consider the **subset sum graded ring:**

$$R = \bigoplus_{k=0}^n R_k, \quad R_k = \text{span}\{x^{\sum_{i \in I} a_i} : |I| = k\}$$

The **Hilbert function** $H(k) = \dim R_k = |k\hat{\cdot}\, A|$ counts restricted $k$-fold sums.

**Connection to EHP (Erdős-Heilbronn Problem):** $H(k) \geq \min(p, k(|A|-k)+1)$ over $\mathbb{F}_p$.

## Lean Formalization

### Mathlib Resources
- `Mathlib.GroupTheory.FiniteAbelian` — structure theorem
- `Mathlib.Algebra.Group.Defs` — group operations
- `Mathlib.RingTheory.Polynomial` — polynomial rings
- `Mathlib.GroupTheory.GroupAction` — group actions
- `Mathlib.RepresentationTheory` — representations

### Targets
1. **Subset Sum over general finite abelian groups** — extend from $\mathbb{Z}/n\mathbb{Z}$
2. **Character sum formulation** — algebraic, clean
3. **Group algebra embedding** — conceptual framework
4. **Connection to factorization theory** — Krull monoids
