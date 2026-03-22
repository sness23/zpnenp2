# Measure Theory & Subset Sum

## Sumset Measures

### The Brunn-Minkowski Inequality

**Theorem:** For compact sets $A, B \subseteq \mathbb{R}^n$:

$$\mu(A + B)^{1/n} \geq \mu(A)^{1/n} + \mu(B)^{1/n}$$

where $\mu$ is Lebesgue measure.

**Discrete analog (Ruzsa):** For $A, B \subseteq \mathbb{Z}$:

$$|A + B| \geq |A| + |B| - 1$$

(This is just the trivial Cauchy-Davenport bound, but Brunn-Minkowski in higher dimensions is much deeper.)

### Plünnecke's Inequality (Measure Version)

For measurable $A \subseteq \mathbb{R}$ with $\mu(A + A) \leq K \mu(A)$:

$$\mu(kA - lA) \leq K^{k+l} \mu(A)$$

## Random Subset Sum Distribution

### Distribution of $\sum a_i X_i$

For fixed $a_1, \ldots, a_n$ and i.i.d. $X_i \sim \text{Bernoulli}(1/2)$:

$$S = \sum_{i=1}^n a_i X_i$$

**Characteristic function:**

$$\varphi_S(\xi) = \mathbb{E}[e^{i\xi S}] = \prod_{i=1}^n \frac{1 + e^{i\xi a_i}}{2} = 2^{-n} \prod_{i=1}^n (1 + e^{i\xi a_i})$$

**Mean:** $\mu = \frac{1}{2} \sum a_i$

**Variance:** $\sigma^2 = \frac{1}{4} \sum a_i^2$

### Central Limit Theorem

If $\max |a_i| / \sigma \to 0$ (Lindeberg condition), then:

$$\frac{S - \mu}{\sigma} \xrightarrow{d} \mathcal{N}(0, 1)$$

**Implication:** For "well-spread" inputs, the subset sum distribution is approximately Gaussian:

$$\Pr[S = t] \approx \frac{1}{\sigma\sqrt{2\pi}} e^{-(t-\mu)^2 / 2\sigma^2}$$

**Number of solutions:** $N(t) = 2^n \Pr[S = t] \approx \frac{2^n}{\sigma\sqrt{2\pi}} e^{-(t-\mu)^2/2\sigma^2}$

### Berry-Esseen Bound

$$\sup_x \left|\Pr\left[\frac{S-\mu}{\sigma} \leq x\right] - \Phi(x)\right| \leq \frac{C \sum |a_i|^3}{\sigma^3}$$

For $a_i \in \{1, \ldots, M\}$: the bound is $O(M / \sqrt{n})$, which goes to 0 when $M = o(\sqrt{n})$.

## Measure-Theoretic Structure of Solutions

### The Solution Set as a Measure

Define $\mu_t$ as the uniform measure on $\{x \in \{0,1\}^n : \sum a_i x_i = t\}$:

$$\mu_t(B) = \frac{|\{x \in B : \sum a_i x_i = t\}|}{N(t)}$$

**Marginals:** $\mu_t(\{x : x_i = 1\}) = \frac{N_i(t)}{N(t)}$ where $N_i(t)$ counts solutions with $x_i = 1$.

### Entropy of the Solution Measure

$$H(\mu_t) = -\sum_{x : \sum a_i x_i = t} \mu_t(x) \log \mu_t(x) = \log N(t)$$

(since $\mu_t$ is uniform on $N(t)$ points).

**Maximum entropy:** $H = n \log 2$ (when all $2^n$ strings are solutions, i.e., $a_i = 0$, $t = 0$).

**At critical density:** $H = O(1)$ (only $O(1)$ solutions).

## Hausdorff Dimension

### Cantor-Like Sets and Subset Sum

The set $\Sigma(A) \subseteq [0, \sum a_i]$ for large $n$ has a fractal-like structure.

For $a_i = 3^i$ (powers of 3): $\Sigma(A) \cap [0, \frac{3^n - 1}{2}]$ is essentially the **Cantor set** (in base 3 representation).

**Hausdorff dimension:**

$$\dim_H(\Sigma(A)) = \lim_{n \to \infty} \frac{\log |\Sigma(\{a_1, \ldots, a_n\})|}{\log \sum a_i}$$

For random $a_i \in \{1, \ldots, M\}$:
- $M \gg 2^n$: $\dim_H \approx n \log 2 / \log M < 1$ (sparse, Cantor-like)
- $M \ll 2^n$: $\dim_H = 1$ (dense, interval-like)
- $M \approx 2^n$: $\dim_H \approx 1$ but with fine structure

## Capacity and Potential Theory

### Logarithmic Capacity

For $E \subseteq \mathbb{R}$, the **logarithmic capacity:**

$$\text{cap}(E) = \lim_{n \to \infty} \left(\min_{\mu \in \mathcal{P}(E)} \iint \log \frac{1}{|x-y|}\, d\mu(x)\, d\mu(y)\right)^{-1}$$

The capacity of $\Sigma(A)$ measures how "large" the achievable sum set is from a potential-theoretic perspective.

## Discrepancy Theory

### The Discrepancy of Subset Sums

The **discrepancy** of the subset sum distribution:

$$D_N = \sup_{[a,b] \subseteq [0,1]} \left|\frac{|\{I : \sum_{i \in I} a_i / M \in [a,b]\}|}{2^n} - (b - a)\right|$$

**Low discrepancy** means subset sums are nearly uniformly distributed → most targets achievable.

**Erdős-Turán-Koksma inequality:**

$$D_N \leq \frac{C}{H+1} + C \sum_{h=1}^H \frac{1}{h} \left|\frac{1}{2^n} \sum_{I \subseteq [n]} e^{2\pi i h \sum_{j \in I} a_j / M}\right|$$

## Lean Formalization

### Mathlib Resources
- `Mathlib.MeasureTheory.Measure.Lebesgue` — Lebesgue measure
- `Mathlib.Probability.Distributions.Gaussian` — Gaussian distribution
- `Mathlib.MeasureTheory.Function.ConditionalExpectation` — conditional expectation
- `Mathlib.Topology.MetricSpace.HausdorffDimension` — Hausdorff dimension (partial)

### Targets
1. **Characteristic function of subset sum** — product formula
2. **CLT for subset sums** — Lindeberg condition
3. **Brunn-Minkowski discrete analog** — lower bound on sumset
4. **Entropy of solution distribution** — information theory
