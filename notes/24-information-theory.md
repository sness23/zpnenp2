# Information Theory & Subset Sum

## Entropy and Subset Sum

### Shannon Entropy of the Solution Distribution

For a Subset Sum instance $(A, t)$ with $N(t)$ solutions, the **entropy** of the uniform distribution on solutions:

$$H = \log_2 N(t)$$

**At critical density ($d \approx 1$):** $N(t) = O(1)$, so $H = O(1)$.
**At high density ($d \gg 1$):** $N(t) = 2^{\Theta(n)}$, so $H = \Theta(n)$.

### Entropy of the Input-Output Channel

View Subset Sum as a channel: input $x \in \{0,1\}^n$ (uniform), output $S(x) = \sum a_i x_i$.

$$H(S) = -\sum_s p(s) \log p(s), \quad p(s) = \frac{N(s)}{2^n}$$

$$H(X) = n \quad \text{(input entropy)}$$

$$H(X \mid S) = H(X) - H(S) = n - H(S)$$

**Information-theoretic bound:** To determine $x$ from $S(x)$, we need at least $H(X \mid S)$ bits of additional information (the "ambiguity" of the Subset Sum function).

### Conditional Entropy and Hardness

$$H(X \mid S = t) = \log_2 N(t)$$

- $N(t) = 1$: unique solution, $H = 0$ → in principle, no search needed (but finding it may still be hard!)
- $N(t) = 2^{\Theta(n)}$: many solutions, $H = \Theta(n)$ → easy to find one by random sampling

**The hard case:** $N(t) = \Theta(1)$, where $H = O(1)$. Few solutions exist, but finding them requires exploring $2^n$ possibilities.

## Kolmogorov Complexity

### Randomness of Hard Instances

**Kolmogorov complexity** $K(x)$: length of the shortest program producing $x$.

**For Subset Sum instances $(A, t)$:**
- $K(A, t)$ measures the "incompressibility" of the instance
- Random instances have $K(A, t) \approx n \log M + \log M = (n+1) \log M$

**Theorem (informal):** The hardest Subset Sum instances are **Kolmogorov random** — they have no short description that could be exploited algorithmically.

### Resource-Bounded Kolmogorov Complexity

**$K^t(x)$:** Shortest program producing $x$ in time $\leq t$.

**Connection to NP:** $x \in \text{SubsetSum} \iff K^{\text{poly}}(\text{certificate for } x) \leq \text{poly}(|x|)$.

**MKTP (Minimum $K^t$-complexity Problem):** Deciding if $K^t(x) \leq s$ is NP-complete for appropriate $t, s$ (Allender et al., 2006).

## Mutual Information

### Between Input Elements

For random instances, the elements $a_1, \ldots, a_n$ are independent:

$$I(a_i; a_j) = 0$$

But **conditioned on the solution existing**, elements become correlated:

$$I(a_i; a_j \mid \text{solution exists}) > 0$$

This conditional dependence is what makes the problem hard: elements that individually look random collectively conspire to make or break solutions.

### Information-Theoretic Lower Bounds

**Theorem:** Any algorithm for Subset Sum must process at least $\Omega(n \log M)$ bits of information (total input size).

This is trivial but contrasts with the $O(n)$ query complexity: reading the inputs is $O(n \log M)$ bits, but processing them to find a solution requires $2^{\Omega(n)}$ "work."

## Coding Theory

### Error-Correcting Codes and Subset Sum

**Syndrome decoding:** Given a parity-check matrix $H \in \mathbb{F}_2^{r \times n}$ and syndrome $\mathbf{s} = H\mathbf{e}$, find error vector $\mathbf{e}$ of minimum weight.

This is a **Subset Sum variant over $\mathbb{F}_2^r$:** find a sparse $\{0,1\}$-linear combination of columns of $H$ equaling $\mathbf{s}$.

**NP-hardness:** Syndrome decoding is NP-hard (Berlekamp-McEliece-van Tilborg, 1978).

### McEliece Cryptosystem

Based on the hardness of syndrome decoding → indirectly based on Subset Sum-type hardness.

### Linear Codes as Subset Sum

A **linear code** $\mathcal{C} = \{x : Hx = 0\}$ for parity-check $H$.

**Codeword existence** = Subset Sum: does $\sum_{i \in I} h_i = 0$ for some $I$?

**Minimum distance** = minimum weight codeword = minimum-cardinality Subset Sum solution (target 0 in $\mathbb{F}_2^r$).

## Source Coding

### Arithmetic Coding and Subset Sum

The subset sum generating function $F_A(x) = \prod(1 + x^{a_i})$ can be viewed as defining an **arithmetic code:**
- Each $a_i$ is a "symbol" with two states (included/excluded)
- The encoded message is the sum $\sum a_i x_i$

**Decoding** the sum back to the original binary string $x$ is exactly the Subset Sum problem.

### Lossless Compression of Solutions

The set of all Subset Sum solutions for a given instance can be compressed:

**If $N(t)$ solutions exist:** need $\log_2 N(t)$ bits to identify one.

**If the solutions have structure** (e.g., they all agree on many coordinates): even fewer bits needed.

## Rate-Distortion Theory

### Approximate Subset Sum

Allow solutions with $|\sum a_i x_i - t| \leq \varepsilon$:

**Rate-distortion function:**

$$R(D) = \min_{p(\hat{x} \mid x) : \mathbb{E}[d(x, \hat{x})] \leq D} I(X; \hat{X})$$

where $d$ measures how far the sum is from $t$.

**Implication:** The FPTAS for optimization Subset Sum operates at a "rate" determined by the approximation parameter $\varepsilon$.

## Min-Entropy and Randomness Extraction

### Min-Entropy

$$H_\infty(S) = -\log_2 \max_s \Pr[S = s]$$

For subset sums of random elements:
- If the distribution is nearly uniform over $\{0, \ldots, M\}$: $H_\infty \approx \log M$
- If concentrated: $H_\infty \ll \log M$

### Leftover Hash Lemma

**Theorem:** If $H_\infty(X) \geq k$, then $f(X)$ is $\varepsilon$-close to uniform for a random hash function $f : \{0,1\}^n \to \{0,1\}^{k - 2\log(1/\varepsilon)}$.

**Application:** The Subset Sum function $f_A(x) = \sum a_i x_i \mod M$ acts as a randomness extractor for appropriate $M$:

$$\text{If } n > \log M + 2\log(1/\varepsilon), \text{ then } f_A \text{ is } \varepsilon\text{-close to uniform}$$

This is the **Impagliazzo-Naor** result recast in extraction terms.

## Lean Formalization

### Mathlib Resources
- `Mathlib.MeasureTheory.Measure.MeasureSpace` — measures
- `Mathlib.Probability.ProbabilityMassFunction` — PMFs
- `Mathlib.InformationTheory` — entropy (limited)

### Targets
1. **Shannon entropy of Subset Sum distribution** — define and bound
2. **Information-theoretic input lower bound** — $\Omega(n \log M)$
3. **Leftover hash lemma connection** — Subset Sum as extractor
4. **Syndrome decoding = Subset Sum over $\mathbb{F}_2^r$** — clean reduction
