# Zero-Sum Theory & Subset Sum

Zero-sum theory is the study of zero-sum subsequences in sequences over abelian groups. It is the **most directly connected** classical field to the modular Subset Sum problem.

## Fundamental Constants

Let $G$ be a finite abelian group. The key invariants:

### Davenport Constant $D(G)$

$$D(G) = \min\{d : \text{every sequence of length } d \text{ over } G \text{ has a nonempty zero-sum subsequence}\}$$

### Erdős-Ginzburg-Ziv Constant $s(G)$

$$s(G) = \min\{d : \text{every sequence of length } d \text{ over } G \text{ has a zero-sum subsequence of length } \exp(G)\}$$

where $\exp(G)$ is the exponent (largest order of an element).

**EGZ Theorem:** $s(\mathbb{Z}/n\mathbb{Z}) = 2n - 1$.

### Small Davenport Constant $d(G)$

$$d(G) = D(G) - 1 = \max\{|S| : S \text{ is a zero-sum free sequence over } G\}$$

### Olson Constant $\text{OL}(G)$

$$\text{OL}(G) = \min\{d : \text{every sequence of length } d \text{ over } G \text{ has a zero-sum subsequence of length } \leq \exp(G)\}$$

### $\eta$ Constant

$$\eta(G) = \min\{d : \text{every sequence of length } d \text{ over } G \text{ has a zero-sum subsequence of length in } [1, \exp(G)]\}$$

## Known Values

### For cyclic groups $\mathbb{Z}/n\mathbb{Z}$:

$$D(\mathbb{Z}/n\mathbb{Z}) = n$$
$$s(\mathbb{Z}/n\mathbb{Z}) = 2n - 1$$
$$\eta(\mathbb{Z}/n\mathbb{Z}) = n$$

### For rank-2 groups $\mathbb{Z}/m\mathbb{Z} \oplus \mathbb{Z}/n\mathbb{Z}$ ($m \mid n$):

$$D(\mathbb{Z}/m\mathbb{Z} \oplus \mathbb{Z}/n\mathbb{Z}) = m + n - 1$$

$$s(\mathbb{Z}/m\mathbb{Z} \oplus \mathbb{Z}/n\mathbb{Z}) = 2m + 2n - 3 \quad \text{(proved for many cases)}$$

### The $D(G)$ conjecture for general $G$:

If $G \cong \bigoplus_{i=1}^r \mathbb{Z}/n_i\mathbb{Z}$ with $n_1 \mid n_2 \mid \cdots \mid n_r$:

$$D(G) = 1 + \sum_{i=1}^r (n_i - 1)$$

**Status:** Proved for $r \leq 2$. Open for $r \geq 3$ (even for $G = (\mathbb{Z}/n\mathbb{Z})^3$).

## Inverse Zero-Sum Theory

Given the extremal value $D(G)$, **characterize** all zero-sum free sequences of maximal length $D(G) - 1$.

### Cyclic Group Case

**Theorem (formalized in zpnenp):** Let $S$ be a zero-sum free sequence of length $n - 1$ over $\mathbb{Z}/n\mathbb{Z}$. Then $S = g^{[n-1]}$ for some generator $g$ of $\mathbb{Z}/n\mathbb{Z}$.

*Notation:* $g^{[k]}$ means $g$ repeated $k$ times.

**Proof (prefix sum argument):**

Define prefix sums $\sigma_k = \sum_{i=1}^k s_i$. Since $S$ is zero-sum free:
1. All $\sigma_k \neq 0$ (no prefix sums to zero)
2. All $\sigma_k$ are distinct (otherwise $\sigma_j - \sigma_i = 0$ gives a zero-sum subsequence)
3. So $\{\sigma_1, \ldots, \sigma_{n-1}\} = \mathbb{Z}/n\mathbb{Z} \setminus \{0\}$ (injection into $n-1$ nonzero elements)
4. The differences $s_k = \sigma_k - \sigma_{k-1}$ form a bijection on $\mathbb{Z}/n\mathbb{Z} \setminus \{0\}$ → adjacent-swap argument forces all equal.

### Rank-2 Case

**Theorem (Gao, Geroldinger, Schmid):** The inverse problem for $\mathbb{Z}/n\mathbb{Z} \oplus \mathbb{Z}/n\mathbb{Z}$ is solved: maximal zero-sum free sequences are characterized (multiple structural types).

## Weighted Zero-Sum Problems

**Weighted Davenport constant** $D_w(G)$: given a weight set $w \subseteq \mathbb{Z}$,

$$D_w(G) = \min\{d : \text{every sequence } (a_1, \ldots, a_d) \text{ has } I \subseteq [d] \text{ with } \sum_{i \in I} w_i a_i = 0 \text{ for some weights } w_i \in w\}$$

When $w = \{0, 1\}$, this recovers the standard Davenport constant.

**Subset Sum is the $w = \{0, 1\}$ case** with arbitrary target (not just zero).

## Zero-Sum over Non-Abelian Groups

For non-abelian groups, zero-sum theory becomes much harder because the sum depends on ordering.

**Theorem (Olson):** For any group $G$ of order $n$:

$$D(G) \leq n$$

For abelian groups this is tight ($D(\mathbb{Z}/n\mathbb{Z}) = n$). For non-abelian groups, $D(G)$ can be strictly smaller.

## Connection to Factorization Theory

Zero-sum theory has deep connections to **non-unique factorization** in algebraic number theory.

**Key link:** Let $\mathcal{O}_K$ be the ring of integers of a number field $K$ with class group $G = \text{Cl}(K)$. Then:
- The **elasticity** of factorization in $\mathcal{O}_K$ relates to $D(G)$
- Lengths of factorizations correspond to zero-sum sequences

$$\rho(\mathcal{O}_K) = \frac{D(G)}{2}$$

where $\rho$ is the elasticity (ratio of longest to shortest factorization).

## Gao's Theorem

**Theorem (Gao, 2000):** $s(\mathbb{Z}/n\mathbb{Z}) = 2n - 1$ (reproof of EGZ with structural insight).

**Gao's approach:** Every sequence $S$ of length $2n - 1$ over $\mathbb{Z}/n\mathbb{Z}$ contains a zero-sum subsequence of length $n$.

**Structural insight:** By Davenport ($D(\mathbb{Z}/n\mathbb{Z}) = n$), any $n$ elements contain a nonempty zero-sum subsequence. Among $2n - 1$ elements, after removing a zero-sum subsequence, enough elements remain to find another. Iterate to get one of length exactly $n$.

## Harborth Constant

$$\mathfrak{g}(G) = \min\{d : \text{every } \{0,1\}\text{-valued sequence of length } d \text{ contains a zero-sum subsequence}\}$$

This is the **set** version (no repetitions) of the Davenport constant. Directly models Subset Sum with target 0.

## The Critical Window

For Subset Sum on $n$ elements from $\{1, \ldots, M\}$ with target $t$:

- If $M \ll 2^n/n$: very sparse, lattice methods work (LLL solves in poly time)
- If $M \gg 2^n \cdot n$: very dense, pigeonhole gives many solutions
- If $M \approx 2^n$: **critical density** $d = n / \log_2 M \approx 1$

The zero-sum theory perspective: at critical density, the structure of the input set (additive structure in $\mathbb{Z}$) determines hardness. The inverse theorems characterize what that structure looks like.

## Lean Formalization Status

### Formalized in zpnenp
- `D(ℤ/nℤ) = n` (full proof)
- Inverse Davenport for cyclic groups (full proof)
- Inverse EGZ (partial, 1 sorry)
- Connection to Subset Sum decision problem

### Next Targets
1. **$D(G)$ for rank-2 groups** — requires multivariate pigeonhole
2. **Weighted Davenport constants** — generalizes the framework
3. **Gao's theorem** — clean reproof of EGZ
4. **Harborth constant** — directly models Subset Sum
