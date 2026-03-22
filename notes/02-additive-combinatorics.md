# Additive Combinatorics & Subset Sum

Additive combinatorics is perhaps the *most directly relevant* field to the Subset Sum problem. It studies the additive structure of sets and how "structured" vs. "random" a set is based on its sumset behavior.

## Core Objects

### Sumsets

For sets $A, B \subseteq G$ (an abelian group):

$$A + B = \{a + b : a \in A,\, b \in B\}$$

$$kA = \underbrace{A + A + \cdots + A}_{k} = \left\{\sum_{i=1}^k a_i : a_i \in A\right\}$$

$$k \hat{\cdot} A = \left\{\sum_{i \in I} a_i : I \subseteq A,\, |I| = k\right\} \quad \text{(restricted sumset)}$$

The **subset sum set** (all achievable sums) is:

$$\Sigma(A) = \bigcup_{k=0}^{|A|} k\hat{\cdot}\, A = \left\{\sum_{a \in I} a : I \subseteq A\right\}$$

Subset Sum asks: **is $t \in \Sigma(A)$?**

### Doubling Constant

$$\sigma(A) = \frac{|A + A|}{|A|}$$

This is the fundamental measure of additive structure:
- $\sigma(A) \geq 1$ always (trivially, $A \subseteq A + A$ if $0 \in A$)
- $\sigma(A) = 1$ iff $A$ is a coset of a subgroup (in finite groups)
- $\sigma(A) \approx 2$ means $A$ is an arithmetic progression
- $\sigma(A) \approx |A|$ means $A$ is "random" / unstructured

## Freiman's Theorem

**Theorem (Freiman, 1973):** If $A \subseteq \mathbb{Z}$ with $|A + A| \leq K|A|$, then $A$ is contained in a **generalized arithmetic progression** (GAP) of dimension $d = d(K)$ and size $C(K)|A|$.

A **$d$-dimensional GAP:**

$$P = \{a_0 + x_1 v_1 + \cdots + x_d v_d : 0 \leq x_i < L_i\}$$

with $|P| \leq L_1 L_2 \cdots L_d$.

### Quantitative Bounds

The best bounds on Freiman's theorem:

| Result | Dimension $d$ | Size $C(K)|A|$ | Reference |
|--------|--------------|-----------------|-----------|
| Freiman (1973) | $d \leq f(K)$ | $C(K)|A|$ | Original |
| Ruzsa (1994) | $d \leq K - 1$ | $K^{K^4} |A|$ | Covering lemma |
| Chang (2002) | $d \leq K - 1$ | $e^{O(K^2 \log K)} |A|$ | Improved |
| Sanders (2012) | — | $e^{O(K \log^3 K)} |A|$ | Quasi-polynomial |
| Green-Tao (2006) | — | $e^{O(K \log K)} |A|$ | For $\mathbb{F}_p$ |

### Freiman's Theorem in $\mathbb{F}_p$

**Theorem (Green-Ruzsa, 2007):** If $A \subseteq \mathbb{F}_p$ with $|A + A| \leq K|A|$ and $|A| \leq p/K$, then $A$ is contained in a GAP of dimension $d \leq C(K)$ and size $\leq C'(K)|A|$.

**Relevance to Subset Sum:** In $\mathbb{Z}/p\mathbb{Z}$, if the input set has small doubling, Freiman tells us it lives inside an arithmetic progression — drastically constraining the adversary's strategy space.

## Plünnecke-Ruzsa Inequality

**Theorem:** If $|A + A| \leq K|A|$, then for all $m, n \geq 0$:

$$|mA - nA| \leq K^{m+n} |A|$$

Proof uses **Plünnecke's graph-theoretic method** (magnification ratios in layered graphs).

**Corollary:** Small doubling implies *all* iterated sumsets are controlled:

$$|kA| \leq K^k |A|$$

**Lean formalization:** The Plünnecke-Ruzsa inequality has a clean, self-contained proof (Petridis 2012) that is very amenable to formalization. It uses only finite sets and basic counting.

## Ruzsa Covering Lemma

**Lemma (Ruzsa):** If $|A + B| \leq K|A|$, then there exists $T \subseteq B$ with $|T| \leq K$ such that:

$$B \subseteq T + A - A$$

This is a workhorse lemma: if a sumset is small, one set can be "covered" by a few translates of the other.

## Balog-Szemerédi-Gowers Theorem

**Theorem (BSG):** If $A \subseteq G$ and at least $\delta |A|^2$ pairs $(a_1, a_2) \in A \times A$ have their sum $a_1 + a_2$ lying in a set of size $\leq K|A|$, then there exists $A' \subseteq A$ with $|A'| \geq c(\delta, K)|A|$ such that:

$$|A' + A'| \leq C(\delta, K)|A'|$$

**Relevance:** Even *partial* additive structure (many collisions among sums) forces a large subset to have small doubling → Freiman kicks in.

## Cauchy-Davenport Theorem

**Theorem:** For $A, B \subseteq \mathbb{Z}/p\mathbb{Z}$ (prime $p$):

$$|A + B| \geq \min(p,\, |A| + |B| - 1)$$

**Iterated version:**

$$|A_1 + A_2 + \cdots + A_k| \geq \min\left(p,\, \sum_{i=1}^k |A_i| - k + 1\right)$$

**Corollary:** If $|A| > p/2$, then $A + A = \mathbb{Z}/p\mathbb{Z}$ (all elements achievable).

**Relevance to Subset Sum:** In $\mathbb{Z}/p\mathbb{Z}$, once the "effective" set size exceeds $p/2$, *every* target is achievable. This gives a density threshold for easy instances.

## Sum-Product Phenomenon

**Theorem (Erdős-Szemerédi, 1983):** For $A \subseteq \mathbb{Z}$:

$$\max(|A + A|, |A \cdot A|) \geq c|A|^{1+\varepsilon}$$

for some absolute $\varepsilon > 0$.

**Best known (Rudnev-Stevens, 2022):** $\varepsilon = 1/3 + 5/5277$.

**Bourgain-Katz-Tao (2004) in $\mathbb{F}_p$:** If $A \subseteq \mathbb{F}_p$ with $p^\delta < |A| < p^{1-\delta}$, then:

$$\max(|A + A|, |A \cdot A|) \geq c|A|^{1+\varepsilon}$$

**Relevance to Subset Sum:** The adversary constructing hard instances cannot simultaneously control both additive and multiplicative structure. If the input set has small sumset ($A + A$ small), it must have large product set ($A \cdot A$ large), which can be algorithmically exploited.

## Kneser's Theorem

**Theorem (Kneser, 1953):** For $A, B \subseteq G$ (finite abelian group):

$$|A + B| \geq |A + H| + |B + H| - |H|$$

where $H = \text{Stab}(A + B) = \{g \in G : g + A + B = A + B\}$.

**Note:** This generalizes Cauchy-Davenport to all finite abelian groups (not just $\mathbb{Z}/p\mathbb{Z}$).

**Lean note:** Kneser's theorem is formalized in Mathlib (`Mathlib.Combinatorics.Additive.Kneser`).

## Polynomial Method (Combinatorial Nullstellensatz)

**Theorem (Alon, 1999):** Let $f \in \mathbb{F}[x_1, \ldots, x_n]$ with $\deg f = \sum d_i$ where $d_i = \deg_{x_i} f$. If the coefficient of $\prod x_i^{d_i}$ is nonzero, and $|A_i| = d_i + 1$, then there exist $a_i \in A_i$ with $f(a_1, \ldots, a_n) \neq 0$.

**Application to Davenport constant:** Proves the Erdős-Ginzburg-Ziv theorem directly.

**Application to restricted sumsets:** Dias da Silva-Hamidoune theorem:

$$|k\hat{\cdot}\, A| \geq \min(p,\, k(|A| - k) + 1)$$

for $A \subseteq \mathbb{Z}/p\mathbb{Z}$.

## Freiman-Ruzsa Conjecture (now theorem)

**Conjecture (proved by Gowers-Green-Manners-Tao, 2023):** If $A \subseteq \mathbb{F}_2^n$ with $|A + A| \leq K|A|$, then $A$ can be covered by at most $2K^{O(1)}$ cosets of a subgroup of size $\leq |A|$.

**Polynomial Freiman-Ruzsa (PFR), now proved:** The exponential losses in Freiman's theorem can be replaced with polynomial losses (in $\mathbb{F}_2^n$).

**Relevance:** This is a *major* breakthrough (2023). It means small-doubling sets are essentially subgroups up to polynomial factors. For Subset Sum over $\mathbb{F}_2^n$, this tightly constrains what "structured" input sets look like.

## Sumset Growth and Subset Sums

**Theorem (Erdős-Heilbronn, proved by Dias da Silva-Hamidoune 1994):**

$$|2\hat{\cdot}\, A| \geq \min(p,\, 2|A| - 3)$$

for $A \subseteq \mathbb{Z}/p\mathbb{Z}$.

**Theorem (Eberhard-Green-Manners, 2014):** If $A \subseteq \mathbb{Z}/p\mathbb{Z}$ with $|A| = n$, then:

$$|\Sigma(A)| \geq \min(p,\, 2^{cn/\sqrt{\log n}})$$

This gives *exponential* growth of the subset sum set even in the modular setting, unless $A$ is very structured.

## Connection to Lean Formalization

### Already in Mathlib
- `Mathlib.Combinatorics.Additive.Kneser` — Kneser's theorem
- `Mathlib.Combinatorics.Additive.FreimanRuzsa` — PFR (partial)
- `Mathlib.Combinatorics.Additive.PluenneckeRuzsa` — Plünnecke-Ruzsa
- `Mathlib.Combinatorics.Additive.ErdosGinzburgZiv` — EGZ theorem

### High-Value Formalization Targets
1. **Cauchy-Davenport full proof** — short, clean, high impact
2. **Plünnecke-Ruzsa via Petridis** — elegant, self-contained
3. **Dias da Silva-Hamidoune** — connects to polynomial method
4. **Sum-product in $\mathbb{F}_p$** — technically demanding but central

### Key Definitions for Lean

```lean
-- Doubling constant
def doublingConst (A : Finset G) : ℕ := (A + A).card / A.card

-- Subset sum set (all achievable sums)
def subsetSumSet (A : Finset G) : Finset G :=
  (A.powerset).image (fun S => S.sum id)

-- Generalized arithmetic progression
structure GAP (G : Type*) [AddCommGroup G] where
  origin : G
  generators : Fin d → G
  lengths : Fin d → ℕ

def GAP.toFinset (P : GAP G) : Finset G :=
  -- {P.origin + ∑ i, x i • P.generators i : 0 ≤ x i < P.lengths i}
```
