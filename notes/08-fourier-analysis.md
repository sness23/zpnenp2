# Fourier Analysis on Groups & Subset Sum

## Discrete Fourier Analysis on $\mathbb{Z}/N\mathbb{Z}$

### Characters

The characters of $\mathbb{Z}/N\mathbb{Z}$ are:

$$\chi_k(x) = e^{2\pi i k x / N} = \omega^{kx}, \quad k = 0, 1, \ldots, N-1$$

where $\omega = e^{2\pi i / N}$.

### Fourier Transform

For $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$:

$$\hat{f}(k) = \sum_{x=0}^{N-1} f(x) \omega^{-kx}$$

$$f(x) = \frac{1}{N} \sum_{k=0}^{N-1} \hat{f}(k) \omega^{kx}$$

### Convolution Theorem

$$\widehat{f * g}(k) = \hat{f}(k) \cdot \hat{g}(k)$$

where $(f * g)(x) = \sum_{y} f(y) g(x - y)$.

**Subset Sum connection:** The indicator function of $\Sigma(A)$ is:

$$\mathbf{1}_{\Sigma(A)} = \mathbf{1}_{A_1} * \mathbf{1}_{A_2} * \cdots * \mathbf{1}_{A_n}$$

where $A_i = \{0, a_i\}$. In Fourier space:

$$\widehat{\mathbf{1}_{\Sigma(A)}}(k) = \prod_{i=1}^n (1 + \omega^{-k a_i})$$

## Counting Subset Sum Solutions via Fourier

The number of subsets summing to $t$ (mod $N$):

$$N(t) = \frac{1}{N} \sum_{k=0}^{N-1} \omega^{-kt} \prod_{i=1}^n (1 + \omega^{k a_i})$$

**Proof:**

$$N(t) = \sum_{x \in \{0,1\}^n} \mathbf{1}\left[\sum a_i x_i \equiv t\right] = \sum_{x} \frac{1}{N} \sum_k \omega^{k(\sum a_i x_i - t)} = \frac{1}{N} \sum_k \omega^{-kt} \prod_i (1 + \omega^{k a_i})$$

### The $k = 0$ Term

$$\frac{1}{N} \prod_{i=1}^n 2 = \frac{2^n}{N}$$

This is the "expected" count if subset sums were uniformly distributed.

### Parseval's Identity

$$\sum_{k=0}^{N-1} \left|\prod_{i=1}^n (1 + \omega^{ka_i})\right|^2 = N \cdot 2^n$$

**Interpretation:** The total "energy" of the generating function is $N \cdot 2^n$.

## Large Fourier Coefficients and Structure

### Spectrum

The **$\alpha$-large spectrum** of $A$:

$$\text{Spec}_\alpha(A) = \{k \in \mathbb{Z}/N\mathbb{Z} : |\hat{\mathbf{1}}_A(k)| \geq \alpha |A|\}$$

**Chang's lemma:** $|\text{Spec}_\alpha(A)| \leq O(\alpha^{-2} \log(N/|A|))^{O(1)}$.

### Bogolyubov's Lemma

**Lemma:** If $|A| \geq \delta N$, then $2A - 2A$ contains a subgroup of $\mathbb{Z}/N\mathbb{Z}$ of index $\leq O(1/\delta^2)$.

**Relevance to Subset Sum:** Dense enough sets have their sumset containing large structured subsets.

## Fourier Analysis and Additive Structure

### Roth's Theorem (Fourier Proof)

**Theorem (Roth, 1953):** Any subset $A \subseteq [N]$ with $|A| \geq N / \log \log N$ contains a 3-term arithmetic progression.

**Proof idea:** Use Fourier analysis to find either:
1. The count of 3-APs $\approx |A|^3/N^2$ (expected by random), OR
2. A large Fourier coefficient → pass to a subprogression where $A$ is denser

**Connection to Subset Sum:** The same density-increment strategy applies: either the subset sums are well-distributed (many targets achievable) or there's a structural constraint (Fourier concentration) that restricts possible inputs.

### Meshulam's Theorem

**Theorem:** If $A \subseteq \mathbb{F}_p^n$ with $|A| \geq 3^n / n$, then $A$ contains a 3-term AP.

Uses the same Fourier-analytic density increment over $\mathbb{F}_3^n$.

## Boolean Fourier Analysis

### Fourier Expansion on $\{0,1\}^n$

Every function $f : \{0,1\}^n \to \mathbb{R}$ has:

$$f(x) = \sum_{S \subseteq [n]} \hat{f}(S) \chi_S(x)$$

where $\chi_S(x) = (-1)^{\sum_{i \in S} x_i}$ and $\hat{f}(S) = \mathbb{E}_x[f(x) \chi_S(x)]$.

### Application to Subset Sum

Define $f : \{0,1\}^n \to \{0,1\}$ by $f(x) = 1$ iff $\sum a_i x_i = t$.

The Fourier coefficients encode the "complexity" of the Subset Sum predicate:

$$\hat{f}(\emptyset) = \Pr[f = 1] = \frac{N(t)}{2^n}$$

**Total influence:**

$$I(f) = \sum_{i=1}^n \hat{f}(\{i\})^2 \cdot (\text{higher terms})$$

For random instances near critical density: $I(f) = \Theta(n)$, meaning each variable has "equal influence" — the problem is "maximally complex" in the Boolean analysis sense.

### Noise Sensitivity

**Definition:** $\text{NS}_\delta(f) = \Pr[f(x) \neq f(y)]$ where $y$ is $x$ with each bit flipped independently with probability $\delta$.

For Subset Sum at critical density: noise sensitivity is $\Theta(1)$ — changing a constant fraction of bits likely changes the answer. This is characteristic of "hard" Boolean functions.

## Hypercontractive Inequality

**Bonami-Beckner inequality:** For $f : \{0,1\}^n \to \mathbb{R}$:

$$\|T_\rho f\|_q \leq \|f\|_p$$

where $T_\rho$ is the noise operator, $q - 1 = \rho^2(p - 1)$.

**Application:** Bounds on the "weight" of Fourier spectrum at various levels → constraints on how "simple" the Subset Sum predicate can be.

## Freiman's Theorem via Fourier

**Key step in Green-Ruzsa proof:** If $|A + A| \leq K|A|$ in $\mathbb{F}_p$, then $A$ has many large Fourier coefficients → by Bogolyubov-type arguments, $2A - 2A$ contains a large subspace → $A$ is contained in a coset of small codimension.

## Lean Formalization

### Mathlib Resources
- `Mathlib.Analysis.Fourier.FourierTransform` — continuous Fourier
- `Mathlib.NumberTheory.Cyclotomic` — roots of unity
- `Mathlib.Analysis.InnerProductSpace` — Hilbert space structure

### Formalization Targets
1. **Discrete Fourier transform on $\mathbb{Z}/N\mathbb{Z}$** — algebraic, clean
2. **Parseval's identity** — key identity
3. **Convolution theorem** — connects sums to products
4. **Fourier counting formula for Subset Sum** — the core representation
5. **Chang's lemma** — bounds on large spectrum (more advanced)
