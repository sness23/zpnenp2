# Mathematical Connections Map

How the 24 fields interconnect through Subset Sum.

## The Central Object

$$\text{SubsetSum}(S, t): \quad \exists\, I \subseteq S : \sum_{i \in I} a_i = t$$

This single question sits at the intersection of essentially all of mathematics.

## Connection Graph

```
                        ┌─────────────────────┐
                        │  SUBSET SUM          │
                        │  ∃I: Σaᵢ = t         │
                        └──────────┬──────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
    ┌─────────▼──────────┐ ┌──────▼──────────┐ ┌──────▼──────────┐
    │ ALGEBRA             │ │ ANALYSIS         │ │ COMPUTATION     │
    │                     │ │                  │ │                 │
    │ • Group theory      │ │ • Fourier        │ │ • Complexity    │
    │ • Ring theory       │ │ • Circle method  │ │ • Circuits      │
    │ • Algebraic geom    │ │ • Measure theory │ │ • Parameterized │
    │ • Category theory   │ │ • Probability    │ │ • Communication │
    │ • GCT               │ │ • Dynamics       │ │ • Information   │
    └─────────┬──────────┘ └──────┬──────────┘ └──────┬──────────┘
              │                    │                    │
              └────────────────────┼────────────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
    ┌─────────▼──────────┐ ┌──────▼──────────┐ ┌──────▼──────────┐
    │ COMBINATORICS       │ │ GEOMETRY         │ │ LOGIC           │
    │                     │ │                  │ │                 │
    │ • Additive comb     │ │ • Lattices       │ │ • Proof systems │
    │ • Zero-sum theory   │ │ • Geometry of #  │ │ • SAT encoding  │
    │ • Number theory     │ │ • Topology       │ │ • Formalization │
    │ • Optimization      │ │ • Cryptography   │ │ • Descriptive   │
    └────────────────────┘ └─────────────────┘ └─────────────────┘
```

## Key Bridges Between Fields

### Generating Function Bridge
```
Additive Combinatorics ←→ Polynomial Algebra ←→ Algorithms
      sumsets                  ∏(1+x^a)              DP = poly mult
      Freiman                  coefficients           FFT speedup
      Cauchy-Davenport         formal power series    Bringmann
```

The polynomial $F_A(x) = \prod(1+x^{a_i})$ simultaneously encodes:
- Combinatorics: coefficients count subsets
- Algebra: polynomial ring structure
- Algorithms: multiplication = DP recurrence
- Fourier: evaluate at roots of unity

### Zero-Sum ↔ Complexity Bridge (zpnenp's contribution)
```
Zero-Sum Theory ←→ Structural Theory ←→ Complexity
   D(ℤ/nℤ) = n       Inverse Davenport     Adversary game
   EGZ theorem        Freiman structure      Hard core
   Davenport const    Sum-product            Barrier analysis
```

### Lattice ↔ Cryptography Bridge
```
Geometry of Numbers ←→ Cryptography ←→ Quantum Computing
   CJLOSS lattice       Merkle-Hellman      Grover: √ speedup
   LLL algorithm         LWE/SIS             Shor: doesn't help
   SVP/CVP               Post-quantum        Still exponential
   Density threshold     Kyber/Dilithium     Lattice crypto safe
```

### Fourier ↔ Structure Bridge
```
Fourier Analysis ←→ Additive Structure ←→ Algorithms
   Character sums       Freiman: small doubling → GAP     Lattice methods
   Large spectrum        Ruzsa: covering lemma             Birthday paradox
   Parseval energy       BSG: partial structure → full     FPTAS rounding
   Equidistribution      PFR: polynomial bounds            Random sampling
```

### Logic ↔ Computation Bridge
```
Proof Complexity ←→ Computational Complexity ←→ Formalization
   Nullstellensatz       P vs NP                 Lean 4 / Coq
   Cutting planes        NP-completeness         Cook-Levin
   Resolution            Circuit lower bounds     Curry-Howard
   Degree bounds         Natural proofs           Certificates = types
```

## The Three Regimes

Every connection above reflects the same phase structure:

```
       EASY              HARD              EASY
    ←────────→  ←──────────────────→  ←────────→
    d ≪ 1           d ≈ 1                d ≫ 1

    Lattice          Critical           Pigeonhole
    methods          density            Birthday
    LLL works        NP-hard            Many solutions
    Few solutions    O(1) solutions     Dense sumsets

    Low density      THE HARD           High density
    regime           WINDOW             regime
```

**d = n / log₂(max|aᵢ|)** is the density parameter.

| Field | Low density (d≪1) | Critical (d≈1) | High density (d≫1) |
|-------|-------------------|----------------|---------------------|
| **Lattices** | LLL solves it | SVP is hard | Doesn't apply |
| **Fourier** | Few large coefficients | Balanced spectrum | All coefficients small |
| **Probability** | Solutions unlikely | Phase transition | Solutions everywhere |
| **Additive comb** | Structured sumsets | Critical structure | Full coverage |
| **Zero-sum** | Below D(G) | At threshold | Above D(G) |
| **Crypto** | Attackable | Hardness assumed | Not useful |

## What zpnenp2 Adds

The main zpnenp project works in the **structural/combinatorial** world
(zero-sum theory, inverse theorems, Freiman, sum-product).

zpnenp2 adds three new perspectives:

### 1. The Algebraic Perspective (GeneratingFunction.lean)
- The polynomial ∏(1+x^a) as a unified object
- Coefficients = solution counts
- DP = polynomial multiplication
- Connects algebra to algorithms

### 2. The Analytic Perspective (Fourier.lean)
- Character sums count solutions exactly
- k=0 term = expected count
- Large coefficients = structure
- Connects analysis to combinatorics

### 3. The Geometric Perspective (Lattice.lean)
- CJLOSS matrix transforms Subset Sum to SVP
- Short vectors = solutions
- Density controls which regime
- Connects geometry to cryptography

### Plus: Information-Theoretic and Proof-Theoretic Perspectives
- QueryComplexity.lean: must read all inputs (information)
- ProofComplexity.lean: proof of NO is hard (logic)
- GCD.lean: simplest obstruction (number theory)

## The Grand Picture

```
        zpnenp (structural)              zpnenp2 (multi-perspective)

        Zero-sum theory                  Generating functions
        Inverse Davenport                Fourier counting
        Freiman structure                Lattice formulation
        Sum-product                      Query complexity
        Adversary game                   Proof complexity
        Barrier analysis                 GCD obstructions

                    ↘                  ↙
                     ╲                ╱
                      ╲  SUBSET SUM  ╱
                       ╲            ╱
                        ╲    = ?   ╱
                         ╲  NP    ╱
                          ╲      ╱
                           ╲    ╱
                            P ≠ NP
```

Every formalized theorem constrains what a proof of P ≠ NP must look like.
The more perspectives we formalize, the narrower the gap becomes.
