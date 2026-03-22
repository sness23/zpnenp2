# Episode Scripts: All 72 Shorts

## Format

Each short: 15 seconds, 3 slides, voiceover, gameplay tag.

---

## Episode 01: Complexity Theory

### Short 01-1: "What IS Subset Sum?"
```
SLIDE 1 (0-5s):
  EQUATION: S = {a₁, a₂, ..., aₙ} ⊂ ℤ
  CAPTION: "You have n integers..."

SLIDE 2 (5-10s):
  EQUATION: ∃ I ⊆ {1,...,n} : Σᵢ∈I aᵢ = t
  CAPTION: "Can you pick some that add to t?"

SLIDE 3 (10-15s):
  EQUATION: 2ⁿ possible subsets
  CAPTION: "2-to-the-n choices. NP-COMPLETE."

VOICEOVER:
"You have n numbers. Can you pick a subset that adds up to exactly t?
Sounds simple. But there are 2-to-the-n possible subsets to check.
This problem is NP-complete. Nobody knows a fast algorithm."

GAMEPLAY: player_exploring, protein_overview
PROTEIN: 1MBN (myoglobin, simple intro)
```

### Short 01-2: "Meet in the Middle"
```
SLIDE 1 (0-5s):
  EQUATION: S = S₁ ∪ S₂, |S₁| = |S₂| = n/2
  CAPTION: "Split the set in half"

SLIDE 2 (5-10s):
  EQUATION: ∀σ ∈ Σ(S₂): check if t−σ ∈ Σ(S₁)
  CAPTION: "Hash one side, search the other"

SLIDE 3 (10-15s):
  EQUATION: O(2^{n/2}) instead of O(2ⁿ)
  CAPTION: "Square root speedup!"

VOICEOVER:
"Split your numbers into two halves. Compute all subset sums of one half,
store them in a hash table. For each sum from the other half, check if
the complement exists. Boom: 2-to-the-n-over-2 instead of 2-to-the-n."

GAMEPLAY: protein_splitting, two_halves
PROTEIN: 1HHO (hemoglobin, 4 chains = natural split)
```

### Short 01-3: "Three Barriers to P≠NP"
```
SLIDE 1 (0-5s):
  EQUATION: ∃A: P^A = NP^A
  TEXT: "RELATIVIZATION (Baker-Gill-Solovay 1975)"

SLIDE 2 (5-10s):
  EQUATION: OWF ⟹ no natural proof of P≠NP
  TEXT: "NATURAL PROOFS (Razborov-Rudich 1997)"

SLIDE 3 (10-15s):
  EQUATION: ∃Ã: P^Ã ≠ NP^Ã but algebrization fails
  TEXT: "ALGEBRIZATION (Aaronson-Wigderson 2009)"

VOICEOVER:
"Three barriers block every known approach to proving P not equal NP.
Relativization: oracles can go either way. Natural proofs: generic methods
can't work if one-way functions exist. Algebrization: even algebraic tricks
aren't enough. Any proof must dodge ALL THREE."

GAMEPLAY: three_walls, barrier_gates
PROTEIN: 4UN3 (CRISPR — "editing" the barriers)
```

---

## Episode 02: Additive Combinatorics

### Short 02-1: "Sumsets Always Grow"
```
SLIDE 1 (0-5s):
  EQUATION: A + B = {a+b : a∈A, b∈B}
  CAPTION: "Add every pair"

SLIDE 2 (5-10s):
  EQUATION: |A+B| ≥ |A| + |B| − 1
  CAPTION: "Cauchy-Davenport theorem"

SLIDE 3 (10-15s):
  EQUATION: |A| > p/2 ⟹ A+A = ℤ/pℤ
  CAPTION: "Past half? Everything reachable."

VOICEOVER:
"When you add two sets in Z mod p, the sumset is always bigger.
At least |A| plus |B| minus 1 elements. And once a set is bigger
than half the prime? The sumset is EVERYTHING. No hiding."

GAMEPLAY: collecting_atoms, expansion
PROTEIN: 1ERM
```

### Short 02-2: "Freiman's Theorem"
```
SLIDE 1 (0-5s):
  EQUATION: |A+A| ≤ K|A|
  CAPTION: "If the sumset is small..."

SLIDE 2 (5-10s):
  EQUATION: A ⊆ P(a₀; v₁,...,v_d; L₁,...,L_d)
  CAPTION: "...A lives in an arithmetic progression"

SLIDE 3 (10-15s):
  EQUATION: "STRUCTURE detected"
  CAPTION: "Small doubling = hidden order"

VOICEOVER:
"If adding a set to itself doesn't make it much bigger, that's suspicious.
Freiman's theorem says the set must be trapped inside a generalized
arithmetic progression. Small doubling means hidden structure."

GAMEPLAY: symmetric_level, repeated_platforms
PROTEIN: 1ERM
```

### Short 02-3: "Sum-Product: Can't Hide"
```
SLIDE 1 (0-5s):
  EQUATION: max(|A+A|, |A·A|) ≥ c|A|^{1+ε}
  CAPTION: "Erdős-Szemerédi 1983"

SLIDE 2 (5-10s):
  EQUATION: "Small sums ⟹ Large products"
  CAPTION: "Or vice versa. Can't have both small."

SLIDE 3 (10-15s):
  EQUATION: "The adversary is TRAPPED"
  CAPTION: "No escape from structure"

VOICEOVER:
"Erdős and Szemerédi proved something stunning. Either the sumset grows,
or the product set grows. You can NOT have both stay small. For Subset Sum
this means the adversary can't hide: their hard instances always leak structure."

GAMEPLAY: trapped_sequence, closing_walls
PROTEIN: 1ERM
```

---

## Episode 03: Additive Number Theory

### Short 03-1: "EGZ: 2n−1 Always Works"
```
SLIDE 1 (0-5s):
  EQUATION: |S| = 2n−1, S ⊂ ℤ
  CAPTION: "Take 2n−1 integers..."

SLIDE 2 (5-10s):
  EQUATION: ∃ T⊆S, |T|=n : Σ_{t∈T} t ≡ 0 (mod n)
  CAPTION: "n of them MUST sum to 0 mod n"

SLIDE 3 (10-15s):
  EQUATION: "Erdős-Ginzburg-Ziv (1961)"
  CAPTION: "Guaranteed. No exceptions."

VOICEOVER:
"Among any 2n minus 1 integers, you can ALWAYS find n that sum to zero
mod n. Always. This is the Erdős-Ginzburg-Ziv theorem. It's the backbone
of zero-sum theory and it directly constrains Subset Sum."

GAMEPLAY: collecting_2n_atoms, binding_pocket
PROTEIN: 1MBN
```

### Short 03-2: "The Generating Function"
```
SLIDE 1 (0-5s):
  EQUATION: F_A(x) = ∏ᵢ(1 + x^{aᵢ})
  CAPTION: "One polynomial encodes everything"

SLIDE 2 (5-10s):
  EQUATION: [x^t]F_A(x) = # of solutions
  CAPTION: "Coefficient = solution count"

SLIDE 3 (10-15s):
  EQUATION: "Algebra solves combinatorics"
  CAPTION: "Polynomial multiplication = DP"

VOICEOVER:
"This single polynomial encodes EVERY subset sum. Each factor is
'include or don't'. The coefficient of x-to-the-t counts exactly
how many subsets hit the target. Polynomial multiplication IS
dynamic programming."

GAMEPLAY: polynomial_growth, stacking
PROTEIN: 1EMA (GFP)
```

### Short 03-3: "Waring and Goldbach"
```
SLIDE 1 (0-5s):
  EQUATION: g(k): every n = Σ x_i^k
  CAPTION: "Waring: sums of k-th powers"

SLIDE 2 (5-10s):
  EQUATION: N = p₁ + p₂ + p₃ (N odd, large)
  CAPTION: "Goldbach: sums of primes"

SLIDE 3 (10-15s):
  EQUATION: "Subset Sum over special sets"
  CAPTION: "Same question, different inputs"

VOICEOVER:
"Waring asked: can every integer be written as a sum of k-th powers?
Goldbach asked: is every even number a sum of two primes? These are
Subset Sum problems where the input set is special — perfect powers
or primes."

GAMEPLAY: special_platforms, prime_residues
PROTEIN: 1MBN
```

---

## Episode 04: Zero-Sum Theory

### Short 04-1: "Davenport Constant = n"
```
SLIDE 1 (0-5s):
  EQUATION: D(ℤ/nℤ) = n
  CAPTION: "n elements guarantee a zero-sum"

SLIDE 2 (5-10s):
  EQUATION: "Pigeonhole on prefix sums"
  CAPTION: "σ₁, σ₂, ..., σₙ ∈ ℤ/nℤ"

SLIDE 3 (10-15s):
  EQUATION: σⱼ = σᵢ ⟹ Σ_{k=i+1}^{j} aₖ = 0
  CAPTION: "Collision = zero-sum!"

VOICEOVER:
"In Z mod n, any n elements must contain a nonempty zero-sum subset.
Why? Look at prefix sums. There are n of them but only n possible
values. Pigeonhole: two must collide. Their difference gives zero-sum."

GAMEPLAY: pigeonhole_collision, platform_overlap
PROTEIN: 1MBN
```

### Short 04-2: "Inverse Davenport"
```
SLIDE 1 (0-5s):
  EQUATION: |S| = n−1, zero-sum free
  CAPTION: "What does a MAXIMAL zero-sum free set look like?"

SLIDE 2 (5-10s):
  EQUATION: S = (g, g, g, ..., g), gcd(g,n) = 1
  CAPTION: "All copies of one generator!"

SLIDE 3 (10-15s):
  EQUATION: "RIGID structure. No freedom."
  CAPTION: "The hardest instance is maximally ordered"

VOICEOVER:
"The inverse Davenport theorem says: a maximal zero-sum free sequence
must be ALL COPIES of a single generator. That's incredibly rigid.
The hardest instances aren't random — they're maximally structured."

GAMEPLAY: symmetric_level, repeating_pattern
PROTEIN: 1ERM
```

### Short 04-3: "Zero-Sum Free = Surviving"
```
SLIDE 1 (0-5s):
  EQUATION: d(ℤ/nℤ) = n−1
  CAPTION: "You can survive n−1 steps"

SLIDE 2 (5-10s):
  EQUATION: "Step n: GAME OVER"
  CAPTION: "The n-th element forces a zero-sum"

SLIDE 3 (10-15s):
  EQUATION: "This is FORMALIZED in Lean 4"
  CAPTION: "Machine-checked mathematics"

VOICEOVER:
"In the zero-sum game, you can dodge for exactly n minus 1 steps.
On step n, pigeonhole catches you — game over. And this isn't just
a claim. It's proved in Lean 4. Machine-checked. Zero doubt."

GAMEPLAY: survival_countdown, final_jump_fail
PROTEIN: 1MBN
```

---

## Episode 05: Lattices

### Short 05-1: "Subset Sum IS a Lattice Problem"
```
SLIDE 1 (0-5s):
  EQUATION: B = [I_n | a]^T with −t row
  CAPTION: "Build a lattice from the instance"

SLIDE 2 (5-10s):
  EQUATION: v = (x₁,...,xₙ,0) ∈ L, ||v|| ≤ √n
  CAPTION: "Solutions = SHORT lattice vectors"

SLIDE 3 (10-15s):
  EQUATION: "Find short vector ⟹ solve Subset Sum"
  CAPTION: "Geometry to the rescue?"

VOICEOVER:
"Here's the trick: build a lattice from your Subset Sum instance.
Every solution becomes a SHORT vector in this lattice. Finding short
vectors is a different problem — and sometimes it's EASIER.
Lattice algorithms crack low-density instances."

GAMEPLAY: lattice_grid, shortest_path
PROTEIN: crystal structure (4INS)
```

### Short 05-2: "LLL: The Algorithm That Broke Crypto"
```
SLIDE 1 (0-5s):
  EQUATION: LLL: O(n⁵d log³B)
  CAPTION: "Polynomial time lattice reduction"

SLIDE 2 (5-10s):
  EQUATION: ||b₁'|| ≤ 2^{(n-1)/2} λ₁(L)
  CAPTION: "Finds approximately shortest vector"

SLIDE 3 (10-15s):
  EQUATION: "Broke Merkle-Hellman in 1984"
  CAPTION: "The first public-key cryptosystem, destroyed"

VOICEOVER:
"LLL reduces a lattice basis in polynomial time. It finds a vector
within 2-to-the-n-over-2 of the shortest. That's enough to break
Merkle-Hellman — the first ever public-key cryptosystem. One algorithm,
one broken dream."

GAMEPLAY: breaking_through, wall_collapse
PROTEIN: 4INS
```

### Short 05-3: "Density Controls Everything"
```
SLIDE 1 (0-5s):
  EQUATION: d = n / log₂(max|aᵢ|)
  CAPTION: "Density: elements vs. bit-size"

SLIDE 2 (5-10s):
  EQUATION: d < 0.94: LLL solves it
  CAPTION: "Low density → lattice attack works"

SLIDE 3 (10-15s):
  EQUATION: d ≈ 1: HARDEST
  CAPTION: "Critical density: the danger zone"

VOICEOVER:
"Density is everything. Too sparse? Lattice methods win. Too dense?
Pigeonhole wins. But at critical density, right around 1... that's
where Subset Sum fights back. That narrow window is where NP-hardness
lives."

GAMEPLAY: density_zones, narrow_passage
PROTEIN: 4INS
```

---

## Episodes 06-24: Condensed Scripts

### Episode 06: Cryptography
- **06-1**: "Merkle-Hellman knapsack" — superincreasing → disguised → broken
- **06-2**: "LWE = noisy Subset Sum" — $b = As + e$, noise makes it quantum-hard
- **06-3**: "Post-quantum survives" — Grover gives only √ speedup, still exponential

### Episode 07: Analytic Number Theory
- **07-1**: "Circle method counts solutions" — $N(t) = \int_0^1 F(\alpha)e(-\alpha t)d\alpha$
- **07-2**: "Major arcs = easy, minor arcs = hard" — partition the unit interval
- **07-3**: "Exponential sums oscillate" — $|∏(1+e(\alpha a_i))| ≤ 2^n$

### Episode 08: Fourier Analysis
- **08-1**: "DFT counts subset sums" — $N(t) = \frac{1}{N}\sum_k \omega^{-kt}\prod(1+\omega^{ka_i})$
- **08-2**: "Convolution = combining" — $\hat{f*g} = \hat{f}\hat{g}$
- **08-3**: "Parseval: energy conservation" — total energy = $N·2^n$

### Episode 09: Probability
- **09-1**: "Phase transition at d=1" — solution exists w.h.p. above, vanishes below
- **09-2**: "Birthday paradox" — $2^{n/2}$ random sums → collision
- **09-3**: "Anti-concentration" — Littlewood-Offord: $P[Σ±a_i=0] ≤ c/√n$

### Episode 10: Algebra
- **10-1**: "Characters count solutions" — $N(t) = |G|^{-1}\sum \bar\chi(t)\prod(1+\chi(a_i))$
- **10-2**: "Group algebra encodes everything" — $F_A = \prod(1+a) \in \mathbb{C}[G]$
- **10-3**: "Factorization ↔ zero-sum" — elasticity $\rho = D(G)/2$

### Episode 11: Optimization
- **11-1**: "DP in 15 seconds" — $T_i[j] = T_{i-1}[j] \lor T_{i-1}[j-a_i]$
- **11-2**: "FPTAS: (1−ε)OPT in poly time" — scale, round, solve
- **11-3**: "Bringmann: Õ(√n·t)" — color-coding + FFT convolution

### Episode 12: Logic & Proof Complexity
- **12-1**: "3-SAT → Subset Sum" — variables as digits, base m+1
- **12-2**: "Cutting planes: 2^Ω(n^{1/3})" — proof system lower bound
- **12-3**: "Proofs = programs" — Curry-Howard, Lean certificates

### Episode 13: Linear Algebra
- **13-1**: "Transfer matrix = DP" — $\prod M_i$ builds the table
- **13-2**: "Mod 2: trivially linear" — XOR, one equation, done
- **13-3**: "Cayley graph eigenvalues" — spectrum controls mixing

### Episode 14: Algebraic Geometry
- **14-1**: "It's a variety" — $V(Σa_ix_i - t, x_i^2-x_i)$
- **14-2**: "Nullstellensatz certificates" — $\sum g_i f_i = 1$ proves NO
- **14-3**: "Gröbner bases" — systematic polynomial elimination

### Episode 15: Topology
- **15-1**: "Borsuk-Ulam" — antipodal points, balanced partitions
- **15-2**: "Independence complex" — faces = non-solutions
- **15-3**: "Hindman: unavoidable IP sets" — infinite subset sums are monochromatic

### Episode 16: Category Theory
- **16-1**: "NP as a category" — problems = objects, reductions = arrows
- **16-2**: "Subset Sum is terminal" — all NP problems reduce to it
- **16-3**: "Monoidal sumsets" — $A \otimes B = A + B$

### Episode 17: Dynamics
- **17-1**: "Furstenberg correspondence" — density → recurrence → structure
- **17-2**: "Symbolic dynamics of DP" — shift space on {0,1}^N
- **17-3**: "Entropy measures chaos" — $h = \lim \frac{1}{n}\log|Σ(a_1,...,a_n)|$

### Episode 18: Measure Theory
- **18-1**: "CLT for subset sums" — bell curve, $(S-μ)/σ → N(0,1)$
- **18-2**: "Brunn-Minkowski" — $μ(A+B)^{1/n} ≥ μ(A)^{1/n} + μ(B)^{1/n}$
- **18-3**: "Fractal structure at critical density" — Cantor-like subset sums

### Episode 19: Formalization
- **19-1**: "Lean 4: machine-checked proofs" — code scrolling
- **19-2**: "149 theorems, 2 sorries" — zpnenp scoreboard
- **19-3**: "Defining P in Lean is HARD" — computation models diverge

### Episode 20: GCT
- **20-1**: "Permanent ≠ Determinant" — $\text{perm}_n$ vs $\det_m$
- **20-2**: "Representations as obstructions" — Young diagrams, Schur functors
- **20-3**: "The irony" — proving P≠NP may require solving #P-hard problems

### Episode 21: Circuit Complexity
- **21-1**: "PARITY breaks AC⁰" — switching lemma, $2^{Ω(n^{1/(d-1)})}$
- **21-2**: "Natural proofs: catch-22" — OWF ⟹ no generic lower bounds
- **21-3**: "Razborov's monotone hammer" — $2^{Ω(n^{1/3})}$ for CLIQUE

### Episode 22: Parameterized Complexity
- **22-1**: "k-Subset Sum is W[1]-hard" — no FPT unless W[1]=FPT
- **22-2**: "No polynomial kernel" — can't compress, Dell-van Melkebeek
- **22-3**: "SETH: 2^n is optimal" — $2^{(1-o(1))n}$ under SETH

### Episode 23: Communication Complexity
- **23-1**: "Alice and Bob split it" — Ω(n) bits needed
- **23-2**: "Extension complexity" — LP can't solve it, Yannakakis
- **23-3**: "Must read everything" — query complexity = n

### Episode 24: Information Theory
- **24-1**: "Entropy of solutions" — $H = \log_2 N(t)$
- **24-2**: "Subset Sum extracts randomness" — Impagliazzo-Naor PRG
- **24-3**: "Syndrome decoding = Subset Sum" — error correction over F₂ʳ
