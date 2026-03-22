# Atomica Protein Platformer: Game Design Document

## Concept

Transform Atomica from a 3D protein exploration game into a **protein platformer**
where players run, jump, and collect items on the surface of real protein structures.
The game syncs with mathematical content for the educational video series.

## Core Loop

```
EXPLORE → COLLECT → SURVIVE → SCORE → LEARN

1. Player spawns on protein surface (N-terminus)
2. Platforms = alpha-carbon positions along backbone
3. Jump between residues, collect proof tokens
4. Avoid obstacles (counterexample blocks)
5. Reach binding site (level goal)
6. Score = mathematical quantity from current topic
7. 15-second speed mode for video capture
```

## Protein as Level

### Level Generation from PDB

```
Input: PDB file (e.g., 1ERM.pdb)
  ↓
Parse: Extract alpha-carbon coordinates
  ↓
Surface: Compute solvent-accessible surface
  ↓
Platforms: Place at Cα positions
  ↓
Connect: Edges between sequential residues
  ↓
Obstacles: Place at non-standard residues or ligand sites
  ↓
Goal: Binding pocket = finish line
  ↓
Output: UE5 level blueprint
```

### Residue → Platform Type

| Amino Acid Property | Platform Type | Visual |
|-------------------|--------------|--------|
| Hydrophobic (A, V, L, I, F, W, M) | Solid stone | Dark grey |
| Polar (S, T, N, Q, Y, C) | Glass (transparent) | Light blue |
| Positive (K, R, H) | Bounce pad (+) | Red/gold |
| Negative (D, E) | Magnet pad (−) | Blue/purple |
| Glycine (G) | Tiny platform (flexible) | White dot |
| Proline (P) | Fixed angle platform | Yellow |
| Disulfide (C-C) | Bridge between chains | Gold bridge |

### Secondary Structure → Level Geometry

```
ALPHA HELIX (3.6 residues per turn)
  → Spiral staircase going up
  → Player runs in circles, gaining height
  → Radius: proportional to helix width (~5.4Å)

BETA SHEET (extended, flat)
  → Flat highway of platforms
  → Multiple parallel lanes (parallel sheet)
  → Arrows showing strand direction
  → Antiparallel: platforms alternate direction

LOOP / COIL (irregular)
  → Random wiggly platforms
  → Hardest to traverse
  → May have gaps requiring long jumps

TURN (sharp bend)
  → Corner platform, changes direction
  → Possible powerup location (strategic)
```

### Multi-Chain Proteins

```
Chain A ────────── BRIDGE ────────── Chain B
                  (disulfide or
                   salt bridge)

Player must cross between chains via interaction bridges.
Each chain = different "world" with its own theme.
```

## Game Mechanics

### Movement

```
Controls (gamepad-friendly for streaming):
  Left stick / WASD: Move on protein surface
  A / Space: Jump
  B / Shift: Slide (along beta sheets)
  X / E: Interact (pick up tokens)
  Y / Q: Use powerup

Physics:
  Gravity: toward protein center of mass
  Surface walking: constrained to solvent-accessible surface
  Jump height: ~10Å (enough to skip 2-3 residues)
  Speed: 20 residues/second at full sprint
```

### Proof Tokens (Collectibles)

```
TOKEN TYPES:
  Σ (Sigma)     — Worth 1 sum point
  ∀ (Forall)    — Clears all obstacles in view
  ∃ (Exists)    — Reveals hidden platform
  ∈ (Element)   — Adds to your "set" (combo builder)
  ≤ (Bound)     — Slows timer
  ∎ (QED)       — Level complete (at binding site)

Collecting tokens in the right ORDER gives bonus:
  Σ → ∈ → ≤ = "Cauchy-Davenport combo" (3x multiplier)
  ∀ → ∃ → ∎ = "Proof complete" (instant level clear)
```

### Obstacles

```
COUNTEREXAMPLE BLOCKS (red):
  - Block your path
  - Must jump over or find alternate route
  - Represent: "this approach doesn't work"

COMPLEXITY WALLS (gradient red→black):
  - Get thicker as you progress
  - Represent: exponential blowup
  - Must find "shortcut" (algorithmic insight) to pass

BARRIER GATES (labeled BGS, RR, AW):
  - Three special gates per level
  - BGS (Baker-Gill-Solovay): blocks oracle-based paths
  - RR (Razborov-Rudich): blocks generic paths
  - AW (Aaronson-Wigderson): blocks algebraic paths
  - Must find the ONE non-blocked path

ENTROPY ZONES (shimmering heat):
  - Platforms move randomly
  - Represent: random instances at critical density
  - Harder to navigate but more tokens available
```

### Powerups

```
LEMMA ORB (green):
  - Clears nearest obstacle
  - "Apply lemma to simplify"

REDUCTION RAY (purple):
  - Transforms current level section into easier layout
  - "Reduce to a known problem"

INDUCTION SHIELD (blue):
  - Temporary invincibility
  - "By induction, the base case is trivially true"

PIGEONHOLE MAGNET (orange):
  - Attracts all nearby tokens
  - "By pigeonhole, at least one must be close"

FOURIER FLASH (rainbow):
  - Reveals all hidden platforms briefly
  - "Transform to frequency domain"
```

## Scoring System

### Dynamic Score = Mathematical Quantity

The score display changes based on the current math topic:

```
EPISODE 02 (Additive Combinatorics):
  Score = |A + A| where A = collected tokens
  Display: "|A + A| = 23 / bound: 2|A|-1 = 25"
  Challenge: Get |A+A| to match Cauchy-Davenport bound exactly

EPISODE 04 (Zero-Sum Theory):
  Score = longest zero-sum free subsequence
  Display: "d(G) = 7 / D(G) = 8"
  Challenge: collect exactly D(G)-1 tokens without zero-sum

EPISODE 05 (Lattices):
  Score = ||v|| (norm of current position vector in lattice)
  Display: "||v|| = 3.7 / λ₁ = 2.1"
  Challenge: get close to shortest vector

EPISODE 09 (Probability):
  Score = density d = n/log₂M
  Display: "d = 0.83 → phase: HARD"
  Challenge: navigate the critical density zone
```

### Combo System

```
THEOREM CHAIN:
  Collect tokens representing steps in a proof:

  Step 1: "Let A ⊆ ℤ/pℤ" (collect Σ)
  Step 2: "|A+A| ≥ min(p, |A|+|A|-1)" (collect ≤)
  Step 3: "QED" (collect ∎)

  Complete chain = THEOREM BONUS (10x score multiplier)

  Display: "CAUCHY-DAVENPORT PROVED! +1000"
```

## Level Design: Featured Proteins

### Level 1: Myoglobin (1MBN)
- **Why:** Simple, single chain, iconic protein
- **Structure:** 8 alpha helices = 8 spiral staircases
- **Boss area:** Heme group (iron-porphyrin binding pocket)
- **Theme:** Introduction, "here's what a protein looks like"
- **Math topic:** Episode 01 (Complexity basics)

### Level 2: GFP (1EMA)
- **Why:** Green Fluorescent Protein, visually stunning
- **Structure:** Beta barrel = cylindrical tube of platforms
- **Boss area:** Chromophore (glowing center)
- **Theme:** "The problem lights up"
- **Math topic:** Episode 08 (Fourier — the protein literally fluoresces)

### Level 3: Hemoglobin (1HHO)
- **Why:** 4 chains, quaternary structure
- **Structure:** 4 linked spiral worlds
- **Boss area:** 4 heme groups (collect all 4)
- **Theme:** Multi-chain = multi-party communication
- **Math topic:** Episode 23 (Communication Complexity)

### Level 4: Insulin (4INS)
- **Why:** Small, medically important, 2 chains
- **Structure:** A-chain + B-chain linked by disulfide bridges
- **Boss area:** Receptor binding surface
- **Theme:** "Two parties, one solution"
- **Math topic:** Episode 06 (Cryptography — insulin pumps use crypto!)

### Level 5: CRISPR-Cas9 (4UN3)
- **Why:** Large, complex, culturally relevant
- **Structure:** Massive multi-domain protein
- **Boss area:** Guide RNA channel
- **Theme:** "Editing the problem itself"
- **Math topic:** Episode 20 (GCT — changing the representation)

### Level 6: ATP Synthase (5T4O)
- **Why:** Rotary molecular motor
- **Structure:** Spinning platforms!
- **Boss area:** The rotating subunit
- **Theme:** "Dynamics and energy"
- **Math topic:** Episode 17 (Dynamical Systems)

### Level 7: Ribosome (4V9D)
- **Why:** Enormous, the "factory"
- **Structure:** Two subunits (30S + 50S), RNA + protein
- **Boss area:** Peptidyl transferase center
- **Theme:** "Manufacturing proofs at scale"
- **Math topic:** Episode 19 (Formalization — the ribosome IS a proof checker)

### Level 8: COVID Spike (6VXX)
- **Why:** Timely, recognizable shape
- **Structure:** Trimer, receptor binding domain
- **Boss area:** ACE2 binding interface
- **Theme:** "The problem that went viral"
- **Math topic:** Episode 09 (Probability — pandemic phase transition)

## Technical Implementation

### UE5 Integration

```
Existing Atomica codebase (atomicaue):
  ├── Source/
  │   ├── AtomicaCore/         — PDB parsing, molecule rendering
  │   ├── AtomicaPlatformer/   — NEW: platformer mechanics
  │   │   ├── PlatformGenerator.cpp  — Cα → platform placement
  │   │   ├── PlayerController.cpp   — surface-constrained movement
  │   │   ├── TokenSystem.cpp        — collectible proof tokens
  │   │   ├── ScoreManager.cpp       — dynamic math scoring
  │   │   └── LevelFromPDB.cpp       — PDB → UE5 level
  │   └── AtomicaUI/           — HUD, score display, LaTeX overlay
  └── Content/
      ├── Proteins/            — PDB-derived level assets
      ├── Tokens/              — Σ, ∀, ∃, ∈ meshes
      ├── Effects/             — particle systems
      └── Audio/               — jump sounds, proof-complete fanfare
```

### UEFN (Fortnite Creative) Version

```
Simpler implementation for multiplayer:
  - Protein surface as custom terrain
  - Collectibles as Verse-scripted pickups
  - Leaderboard for fastest proof completion
  - Multiplayer: race to prove theorem first
```

## Video Capture Mode

### "Director Mode" for Shorts

```
Special mode optimized for 15-second video capture:

1. Camera: Locked third-person, slightly above and behind
2. Auto-play: Player runs on autopilot (scripted path)
3. Token collection: Timed to match math slide transitions
4. Score: Updates in sync with voiceover
5. Duration: Exactly 15.0 / 30.0 / 60.0 seconds
6. Output: Raw gameplay at 1080x960 (half of vertical frame)
7. No HUD except score (clean for compositing)

Trigger:
  Press F5 → "RECORDING IN 3... 2... 1..."
  Plays scripted sequence matching script JSON
  Saves to captures/{episode}-{short}-gameplay.mp4
```

## Connections Between Math and Biology

This isn't just aesthetic — the connections are REAL:

```
SUBSET SUM ↔ PROTEIN FOLDING
  Energy minimization: ΔG = Σ(interaction energies)
  Finding the native state = finding the subset of
  conformations that minimizes total free energy
  THIS IS LITERALLY NP-HARD (Crescenzi & Kann, 1999)

LATTICE PROBLEMS ↔ CRYSTALLOGRAPHY
  X-ray crystallography solves a lattice problem
  to determine protein structure
  Patterson function = autocorrelation = sumset structure

FOURIER ↔ DIFFRACTION
  Electron density = Fourier transform of diffraction pattern
  ρ(r) = (1/V) Σ F(h) exp(-2πi h·r)

ZERO-SUM ↔ CHARGE NEUTRALITY
  Proteins must be charge-neutral at physiological pH
  Zero-sum of charged residues (K,R,H,D,E)

PHASE TRANSITION ↔ PROTEIN FOLDING/UNFOLDING
  Temperature-dependent: folded ↔ unfolded
  Critical temperature = melting temperature Tm
  Sharp transition, just like random Subset Sum at d=1

ENTROPY ↔ CONFORMATIONAL ENTROPY
  ΔG = ΔH - TΔS
  Folding sacrifices conformational entropy for enthalpic gain
  Same tradeoff as in Subset Sum: structured = constrained
```
