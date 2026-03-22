# Cryptography & Subset Sum

## Historical: Knapsack Cryptosystems

### Merkle-Hellman Knapsack (1978)

The first public-key cryptosystem, based on Subset Sum.

**Key generation:**
1. Choose a **superincreasing** sequence $w = (w_1, \ldots, w_n)$: $w_i > \sum_{j<i} w_j$
2. Choose modulus $q > \sum w_i$ and multiplier $r$ with $\gcd(r, q) = 1$
3. **Public key:** $\beta_i = r \cdot w_i \mod q$ (disguised knapsack)
4. **Private key:** $(w, q, r)$

**Encryption of $m = (m_1, \ldots, m_n) \in \{0,1\}^n$:**

$$c = \sum_{i=1}^n m_i \beta_i$$

**Decryption:** Compute $c' = r^{-1} c \mod q = \sum m_i w_i$. Solve the superincreasing knapsack greedily.

**Broken by Shamir (1984):** The affine transformation $(w_i \mapsto rw_i \mod q)$ doesn't hide enough structure. LLL can recover the superincreasing structure.

### Iterated Merkle-Hellman

Apply multiple affine transformations. **Also broken** by Brickell (1985).

### Chor-Rivest Cryptosystem (1988)

Uses discrete logarithms in $\mathbb{F}_{p^h}$ to construct the knapsack. **Broken** for practical parameters by Vaudenay (2001).

### Why Knapsack Crypto Failed

The fundamental issue: the *random* Subset Sum problem may be hard, but the structured instances created by these cryptosystems have exploitable algebraic structure that LLL-type algorithms can detect.

**Lesson:** Hardness of a *generic* problem doesn't imply hardness of *structured instances*.

## Modern: Lattice-Based Cryptography

### The SIS Problem (Short Integer Solution)

**Definition:** Given $\mathbf{A} \in \mathbb{Z}_q^{n \times m}$, find $\mathbf{x} \in \mathbb{Z}^m$ with $\|\mathbf{x}\| \leq \beta$ and:

$$\mathbf{A}\mathbf{x} \equiv \mathbf{0} \pmod{q}$$

This is a **multidimensional modular Subset Sum** with a bound on solution size.

**Worst-case hardness (Ajtai, 1996):** SIS is at least as hard as worst-case GapSVP.

### The LWE Problem

$$\mathbf{b} = \mathbf{A}\mathbf{s} + \mathbf{e} \pmod{q}$$

When $\mathbf{e} = 0$: modular Subset Sum.
When $\mathbf{e} \neq 0$: "noisy" Subset Sum (harder).

### Ring-LWE and Module-LWE

Structured variants using polynomial rings $\mathbb{Z}_q[x]/(f(x))$:

$$b(x) = a(x) \cdot s(x) + e(x) \pmod{f(x), q}$$

These underlie CRYSTALS-Kyber (NIST PQC standard).

## Subset Sum Assumptions in Crypto

### Impagliazzo-Naor (1996)

**Theorem:** If any one-way function exists, then there exists a pseudorandom generator based on Subset Sum.

**Construction:** $G(x_1, \ldots, x_n) = \left(\sum_{i \in S_j} x_i \mod M\right)_{j=1}^m$ for random subsets $S_j$.

**Stronger result:** The Subset Sum function $f_{\mathbf{a}}(\mathbf{x}) = \sum a_i x_i \mod M$ is a **universal one-way hash function** for appropriate parameters.

### Average-Case Hardness

**Theorem (Impagliazzo-Naor):** For density $d = n / \log_2 M$:
- $d = o(1/n)$: solvable in polynomial time (lattice methods)
- $d = \Omega(1)$: as hard as worst-case (under OWF assumption)
- $d \to \infty$: solvable by pigeonhole

The **hardest** random instances are at $d \approx 1$.

### Random Subset Sum as PRG

The function:

$$f : \{0,1\}^n \to \mathbb{Z}_M, \quad f(\mathbf{x}) = \sum_{i=1}^n a_i x_i \mod M$$

For $M \approx 2^n$: the output is pseudorandom if Subset Sum is hard.

## Commitments and Zero-Knowledge

### Subset Sum-Based Commitments

**Commitment:** $C(m; r) = \sum_{i=1}^n m_i a_i + \sum_{j=1}^k r_j b_j \mod M$

- **Hiding:** output looks random (by PRG property)
- **Binding:** finding two openings ≡ solving Subset Sum

### Zero-Knowledge Proofs for Subset Sum

**Stern's protocol (1993):** ZK proof of knowledge of a Subset Sum solution.

1. Prover knows $\mathbf{x} \in \{0,1\}^n$ with $\mathbf{a} \cdot \mathbf{x} = t \mod M$
2. Prover commits to a random permutation of $\mathbf{x}$
3. Verifier challenges (3 types)
4. Repeat $O(n)$ times for soundness

### Hash Functions

**Ajtai's hash function:** $h(\mathbf{x}) = \mathbf{A}\mathbf{x} \mod q$ where $\mathbf{A} \in \mathbb{Z}_q^{n \times m}$.

Finding collisions = solving SIS = multidimensional Subset Sum.

## Post-Quantum Cryptography

Subset Sum / lattice problems are believed quantum-resistant:

- **Shor's algorithm** breaks RSA, DH, ECDH in polynomial time
- **Grover's algorithm** gives $O(2^{n/2})$ for search → only squares the Subset Sum brute force
- **Best quantum Subset Sum:** $O(2^{n/3})$ (Bernstein et al., 2013) — still exponential

NIST PQC standards based on lattice/Subset Sum variants:
- **CRYSTALS-Kyber** (KEM) — Module-LWE
- **CRYSTALS-Dilithium** (signatures) — Module-LWE + Module-SIS
- **FALCON** (signatures) — NTRU lattices

## Lean Formalization

### Targets
1. **Superincreasing knapsack is polynomial-time** — easy warmup
2. **Merkle-Hellman construction** — define the cryptosystem
3. **LLL breaks Merkle-Hellman** — would need LLL formalized
4. **SIS/LWE definitions** — foundational for lattice crypto
5. **Subset Sum → PRG (Impagliazzo-Naor)** — deep but important
