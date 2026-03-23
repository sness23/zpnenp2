# Session Log: zpnenp2 Development

## What We Did

### Phase 1: Mathematical Survey (24 notes)

Started from the question: "What fields of mathematics are relevant to
Subset Sum and NP-completeness?" Wrote comprehensive markdown notes
covering every field, each with LaTeX equations, key theorems, and
Lean formalization targets.

**Fields covered:**
1. Computational Complexity Theory — NP-completeness, reductions, barriers, fine-grained
2. Additive Combinatorics — Freiman, PFR, Cauchy-Davenport, sum-product
3. Additive Number Theory — EGZ, generating functions, Waring, Goldbach
4. Zero-Sum Theory — Davenport constant, inverse theorems, weighted variants
5. Lattices & Geometry of Numbers — LLL, CJLOSS, SVP/CVP, density thresholds
6. Cryptography — Merkle-Hellman, LWE, SIS, post-quantum
7. Analytic Number Theory — circle method, exponential sums, singular series
8. Fourier Analysis on Groups — DFT, convolution, Boolean Fourier, Chang's lemma
9. Probability & Random Instances — phase transitions, birthday paradox, Littlewood-Offord
10. Algebra & Group Theory — group algebras, characters, factorization theory
11. Optimization & Approximation — DP, FPTAS, Bringmann, SDP
12. Logic & Proof Complexity — SAT encodings, cutting planes, Nullstellensatz
13. Linear Algebra & Spectral Methods — transfer matrices, Cayley graphs, F₂ case
14. Algebraic Geometry — polynomial systems, Gröbner bases, VP vs VNP
15. Topology & Topological Combinatorics — Borsuk-Ulam, independence complex
16. Category Theory — NP as category, monoidal sumsets, realizability
17. Dynamical Systems & Ergodic Theory — Furstenberg, symbolic dynamics, entropy
18. Measure Theory — Brunn-Minkowski, CLT for sums, Hausdorff dimension
19. Proof Assistants & Formalization — Lean approaches, Coq comparison, roadmap
20. Geometric Complexity Theory — Mulmuley program, Kronecker coefficients
21. Circuit Complexity — AC⁰, TC⁰, natural proofs, monotone circuits
22. Parameterized Complexity — W[1]-hardness, kernelization, SETH
23. Communication Complexity — two-party, extension complexity, query complexity
24. Information Theory — entropy, Kolmogorov complexity, coding theory

### Phase 2: Video Production System

Designed and built a pipeline for "Protein Math Shorts" — split-screen
vertical videos with math equations on top and Atomica gameplay on bottom.

**The idea:** 15-second TikTok/YouTube Shorts that teach one theorem
per video while protein platformer gameplay runs underneath. The
"Subway Surfers effect" keeps attention while math absorbs passively.

**Built:**
- `render_slides.py` — renders LaTeX equations as PNGs via matplotlib
- `make_voiceover.py` — generates speech from text via espeak-ng
- `compose_short.py` — FFmpeg composites slides + audio + bottom panel → 1080×1920 MP4
- 12 episodes produced covering 5 topics (complexity, additive combinatorics,
  additive number theory, zero-sum theory, lattices)
- Full scripts for all 72 shorts across 24 episodes

**Visual style:** Dark background (#0a0a0f), cyan accents, Computer Modern
equations, gold for key results, dot navigation between slides.

### Phase 3: Protein Platformer Design

Deep brainstorm on turning protein structures into climbing games.

**Core insight:** Proteins are natural platformer levels.
- Alpha helices = spiral staircases (safe, rhythmic)
- Beta sheets = flat highways (fast running sections)
- Loops = chaos (unpredictable, where you fall)
- Binding pockets = boss arenas / treasure rooms
- Each amino acid type = different platform behavior

**What makes climbing games addictive (studied Jump King, Getting Over It,
Only Up!, Doodle Jump, Celeste):**
- Visible progress (look down, see your whole path)
- Fear of falling (loss aversion 2× stronger than gain)
- No explicit path (discovery, exploration)
- "One more try" loop (fast restart)
- Skill mastery (same controls, harder geometry)

**Built:**
- `pdb_to_level.py` — converts any PDB protein structure to a platformer level JSON
  (parses Cα atoms, assigns secondary structure, orients vertically via PCA,
  maps amino acids to platform properties, finds spatial shortcuts)
- `protein_climber.py` — playable pygame prototype
  (153 platforms from myoglobin, charge-jump mechanic, amino acid-specific
  platform types, backbone visualization, height scoring)
- 20 amino acid → platform type mapping (glycine=tiny, lysine=bounce, etc.)
- Level generated from myoglobin 1MBN (153 residues, 107 shortcuts, mostly helix)

**Key design decisions:**
- You are nanometer-scale (a water molecule climbing a protein mountain)
- No explicit path — you have to feel the structure
- Helices are checkpoints (structurally stable = safe)
- Learning through failure (fall off glycine → learn it's tiny → learn biochemistry)
- Score = height in Angstroms
- Connection to math: each jump IS a binary choice (include/exclude),
  the climbing route IS a Subset Sum instance

### Phase 4: Lean Formalization (New Angles)

Set up zpnenp2 as a fresh Lean 4 project with Mathlib v4.28.0.
Wrote 7 modules targeting mathematical territory NOT in the main zpnenp repo.

**What's formalized (building, 0 errors, 14 sorries):**

| Module | Key Theorems | Sorries | New Territory |
|--------|-------------|---------|---------------|
| SubsetSum | Generalized to AddCommMonoid, solution counting | 2 | More general than zpnenp |
| Fourier | Root-of-unity sums, binary product identity, k=0 term | 2 | Character sums |
| GeneratingFunction | ∏(1+X^a) polynomial, DP=poly mult, degree bound | 4 | Polynomial algebra |
| GCD | gcd divides all subset sums, modular reduction, CW fails | 4 | Number theory |
| QueryComplexity | Adversary argument: must read all n+1 inputs | 1 | Information theory |
| Lattice | CJLOSS matrix, solution→short vector, binary norm | 1 | Geometry of numbers |
| ProofComplexity | Boolean polynomial, Nullstellensatz setup, certificates | 0 | Proof complexity |

**Fully proved (no sorry):**
- `element_necessary` — each element must be queried (adversary argument)
- `query_complexity_subsetSum` — query complexity = n+1
- `booleanPoly_vanishes_on_bits` — x²-x = 0 on {0,1}
- `subsetSum_certificate_size` — YES certificates have size ≤ n
- `not_subsetSum_requires_all_subsets` — NO proof must rule out all 2^n subsets
- `solution_gives_short_vector` — Σaᵢxᵢ = t implies lattice vector has zero last coord
- `binary_vector_norm_sq` — {0,1}-vector has ‖v‖² ≤ n
- `chevalley_warning_fails_for_subsetSum` — CW degree condition fails (2n+1 > n)

## Key Insights

### Mathematical
1. **24 fields connect to Subset Sum** — it's not just combinatorics, it touches
   Fourier analysis, algebraic geometry, topology, dynamics, measure theory, etc.
2. **The generating function IS the DP** — ∏(1+x^a) is exactly the DP table,
   polynomial multiplication IS the algorithm
3. **Chevalley-Warning doesn't help** — the degree condition 2n+1 < n never holds
4. **GCD is the simplest obstruction** — if gcd(elements) ∤ target, impossible
5. **Query complexity is exactly n+1** — must read everything
6. **The lattice perspective reveals density** — three regimes (low/critical/high)

### Creative
1. **Proteins ARE natural platformer levels** — the geometry creates gameplay
2. **Amino acids ARE platform types** — chemistry determines game mechanics
3. **The math-biology connection is REAL** — energy minimization IS subset sum
4. **Split-screen vertical is the format** — math on top, gameplay on bottom
5. **15 seconds per theorem** — fast, dense, rewatchable

## What's Next

### Math (highest priority)
- Kill sorries, especially in QueryComplexity (target_necessary YES/NO proofs)
- Prove generating_function_expansion (the binary product identity)
- Formalize the Fourier counting formula end-to-end
- Connect GCD.lean's modular reduction to zpnenp's zero-sum theory

### Videos
- Better TTS (ElevenLabs or record voice) to replace espeak-ng
- Record Atomica/protein_climber gameplay for bottom panel
- Add episodes 6-24 to render_slides.py
- Upload first batch to TikTok/YouTube

### Game
- Tune physics (jump height, platform spacing, camera)
- Add more protein levels (insulin, GFP, hemoglobin)
- Integrate with Atomica UE5 codebase
- "Director mode" for automated video capture
