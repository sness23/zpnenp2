# zpnenp2 — Subset Sum, NP-Completeness & Protein Math Shorts

A multi-faceted project combining:
1. **Lean 4 formalization** of new mathematical angles on Subset Sum
2. **24-topic mathematical survey** with LaTeX equations
3. **Video production pipeline** for TikTok/YouTube Shorts
4. **Protein platformer game** prototype (Atomica integration)

## Project Structure

```
zpnenp2/
├── Zpnenp2/                  # Lean 4 source (7 modules, 14 sorries)
│   ├── SubsetSum.lean        # Core definitions (generalized)
│   ├── Fourier.lean          # Character sums, counting formula
│   ├── GeneratingFunction.lean # Polynomial product ∏(1+X^a)
│   ├── GCD.lean              # GCD necessary condition, modular reduction
│   ├── QueryComplexity.lean  # Adversary argument: must read all inputs
│   ├── Lattice.lean          # CJLOSS matrix, SVP connection
│   └── ProofComplexity.lean  # Nullstellensatz, certificates
├── notes/                    # 32 markdown files
│   ├── 00-INDEX.md           # Master index of 24 math topics
│   ├── 01-complexity-theory.md through 24-information-theory.md
│   ├── VISION-protein-math-shorts.md
│   ├── DESIGN-video-system.md
│   ├── DESIGN-atomica-platformer.md
│   ├── DESIGN-climbing-psychology.md
│   ├── DESIGN-pdb-to-level.md
│   ├── BRAINSTORM-protein-platformer.md
│   └── PLAN-implementation.md
├── plans/                    # Production plans
│   ├── 01-episode-scripts.md # All 72 short scripts
│   ├── 02-visual-style.md    # Colors, typography, layout
│   └── 03-tech-stack.md      # Tools and dependencies
├── scripts/                  # Python pipeline
│   ├── render_slides.py      # LaTeX → PNG slides
│   ├── make_voiceover.py     # Text → WAV audio
│   ├── compose_short.py      # Slides + audio → MP4 video
│   ├── pdb_to_level.py       # PDB protein → platformer level JSON
│   └── protein_climber.py    # Pygame climbing prototype
├── renders/                  # 60 PNG slide renders (12 episodes)
├── audio/                    # 12 WAV + 12 TXT voiceover files
├── output/                   # 12 composed MP4 shorts (1080×1920)
├── levels/                   # Platformer level JSONs
│   └── 1MBN.json            # Myoglobin (153 platforms)
├── assets/
│   └── 1MBN.pdb             # Myoglobin PDB structure
├── lakefile.toml             # Lean project config
└── lean-toolchain            # Lean 4.28.0
```

## Quick Start

### Lean formalization
```bash
lake build                    # builds all 7 modules
```

### Video pipeline
```bash
python3 scripts/render_slides.py --all
python3 scripts/make_voiceover.py --all
python3 scripts/compose_short.py --all
# Output: output/ep01-s1.mp4 through output/ep05-s2.mp4
```

### Protein platformer
```bash
python3 scripts/pdb_to_level.py assets/1MBN.pdb --output levels/1MBN.json
python3 scripts/protein_climber.py levels/1MBN.json
# Controls: arrows/WASD move, SPACE jump (hold=higher), R restart
```

## Relationship to zpnenp

The main zpnenp project has 149 theorems across 13 modules covering
zero-sum theory, inverse theorems, and structural complexity.

zpnenp2 explores **new territory**:
- Fourier/character-sum counting (not in zpnenp)
- Generating function polynomial characterization (not in zpnenp)
- GCD necessary conditions and modular reduction (not in zpnenp)
- Query/information complexity lower bounds (not in zpnenp)
- Lattice formulation and CJLOSS construction (not in zpnenp)
- Proof complexity and Nullstellensatz (not in zpnenp)
