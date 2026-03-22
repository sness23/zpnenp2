# Probability Theory, Random Instances & Subset Sum

## Random Subset Sum Instances

### The Standard Model

Draw $a_1, \ldots, a_n$ uniformly from $\{0, 1, \ldots, M-1\}$ and target $t$ uniformly from $\{0, 1, \ldots, \sum a_i\}$.

**Density parameter:** $d = n / \log_2 M$.

### Phase Transition

**Theorem (informal):** The probability that a random Subset Sum instance has a solution undergoes a **sharp phase transition** near critical density $d = 1$:

$$\Pr[\text{solution exists}] \to \begin{cases} 1 & \text{if } d > 1 + \varepsilon \\ 0 & \text{if } d < 1 - \varepsilon \end{cases}$$

as $n \to \infty$.

**Precise threshold:** The expected number of solutions is:

$$\mathbb{E}[N(t)] = \binom{2^n}{1} \cdot \frac{1}{M} \approx \frac{2^n}{M} = 2^{n(1 - 1/d)}$$

- $d > 1$: $\mathbb{E}[N(t)] \to \infty$ exponentially → solution exists w.h.p.
- $d < 1$: $\mathbb{E}[N(t)] \to 0$ exponentially → solution unlikely
- $d = 1$: $\mathbb{E}[N(t)] = O(1)$ → the critical window

### Second Moment Method

To show solutions exist w.h.p. when $d > 1$:

$$\Pr[N(t) > 0] \geq \frac{\mathbb{E}[N(t)]^2}{\mathbb{E}[N(t)^2]}$$

**Compute $\mathbb{E}[N(t)^2]$:**

$$\mathbb{E}[N(t)^2] = \sum_{x, y \in \{0,1\}^n} \Pr\left[\sum a_i x_i = t = \sum a_i y_i\right]$$

$$= \sum_{x, y} \Pr\left[\sum a_i (x_i - y_i) = 0\right] \cdot \Pr\left[\sum a_i x_i = t \mid \sum a_i(x_i - y_i) = 0\right]$$

The dominant contribution comes from pairs $(x, y)$ with small Hamming distance $|x \oplus y|$.

## Probabilistic Analysis of Algorithms

### DP Algorithm on Random Instances

The standard DP algorithm runs in $O(nt)$ time. For random instances:
- If $t = \Theta(nM)$: runtime is $O(n^2 M)$, pseudo-polynomial
- At critical density ($M \approx 2^n$): runtime is $O(n \cdot 2^n)$, no better than brute force

### Random Walk Perspective

The partial sums $S_k = \sum_{i=1}^k a_i x_i$ form a random walk:
- Each step: either 0 (don't include $a_i$) or $a_i$ (include)
- Target: hit $t$ after $n$ steps

For random $a_i \in \{0, \ldots, M-1\}$ and random $x_i \in \{0,1\}$:

$$\mathbb{E}[S_n] = \frac{nM}{4}, \quad \text{Var}(S_n) = \frac{nM^2}{48}(3 + n)$$

### Birthday Paradox and Collisions

Meet-in-the-middle exploits the **birthday paradox**: among $2^{n/2}$ random values in $\{0, \ldots, M\}$, collisions appear when $2^n / M = \Omega(1)$, i.e., at density $d = \Omega(1)$.

**Pigeonhole collision theorem:**

If $|S| > M$, then at least two subsets have the same sum. This gives a subset summing to 0 (their symmetric difference).

$$2^n > M \iff d > 1 \implies \text{zero-sum subset exists}$$

## Concentration Inequalities

### Chernoff Bound for Subset Sums

For $X = \sum_{i=1}^n a_i X_i$ where $X_i \sim \text{Bernoulli}(1/2)$:

$$\Pr[|X - \mu| > t] \leq 2 \exp\left(-\frac{2t^2}{\sum a_i^2}\right) \quad \text{(Hoeffding)}$$

### Anti-Concentration

**Littlewood-Offord problem:** What is the maximum probability that $\sum \pm a_i = 0$?

**Theorem (Erdős, 1945):** If $|a_i| \geq 1$ for all $i$, then:

$$\Pr\left[\sum_{i=1}^n \epsilon_i a_i = 0\right] \leq \binom{n}{\lfloor n/2 \rfloor} 2^{-n} \sim \frac{c}{\sqrt{n}}$$

**Halász's theorem (1977):** Sharper bounds using the arithmetic structure of $\{a_i\}$:

$$\Pr\left[\sum \epsilon_i a_i = 0\right] \leq \frac{C}{\sigma}$$

where $\sigma^2 = \sum a_i^2$.

### Inverse Littlewood-Offord

**Theorem (Tao-Vu, 2009):** If $\Pr[\sum \epsilon_i a_i = t] \geq n^{-C}$ for some $t$, then most of the $a_i$ lie in a GAP of bounded rank and small size.

**Relevance:** High collision probability → arithmetic structure → Freiman applies.

## Markov Chain Monte Carlo

### Sampling Subset Sum Solutions

**Problem:** Sample uniformly from $\{x \in \{0,1\}^n : \sum a_i x_i = t\}$.

**Approach:** Random walk on the solution space with local moves (flip one or two bits while maintaining the sum).

**Mixing time:** For random instances above critical density, the Markov chain mixes in $O(n^2 \log n)$ steps (Dyer et al.).

### Simulated Annealing

Minimize $|\sum a_i x_i - t|$ by:
1. Start with random $x \in \{0,1\}^n$
2. Flip a random bit $x_i$
3. Accept if closer to $t$, else accept with probability $e^{-\Delta / T}$
4. Cool: $T \to T \cdot (1 - \varepsilon)$

## Random Matrices and Subset Sum

### Komlós Conjecture

**Conjecture:** For any vectors $v_1, \ldots, v_n \in \mathbb{R}^d$ with $\|v_i\| \leq 1$:

$$\min_{\varepsilon \in \{-1,1\}^n} \left\|\sum \varepsilon_i v_i\right\|_\infty = O(1)$$

**Status:** Best known bound is $O(\sqrt{\log n})$ (Banaszczyk, 1998).

**Connection:** This is a multidimensional "balanced Subset Sum" — finding signs to nearly cancel a set of vectors.

### Singularity of Random Matrices

**Theorem (Tao-Vu, 2007):** A random $\{0,1\}$-matrix is singular with probability $\leq (3/4 + o(1))^n$.

Uses **inverse Littlewood-Offord** theory — the same structural results that constrain Subset Sum.

## Lean Formalization

### Mathlib Resources
- `Mathlib.Probability.ProbabilityMassFunction` — discrete distributions
- `Mathlib.Probability.Independence` — independence
- `Mathlib.Analysis.SpecificLimits.Basic` — limits

### Targets
1. **Expected number of solutions** — counting argument
2. **Pigeonhole collision** — already formalized in zpnenp
3. **Birthday paradox bound** — clean probability
4. **Erdős-Littlewood-Offord** — anti-concentration bound
