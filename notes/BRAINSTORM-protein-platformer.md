# Brainstorm: Protein Climbing Platformer

## The Core Fantasy

You are **nanometer-scale**. A single protein is a skyscraper. You're climbing
it like a mountain, jumping from ledge to ledge, and you have NO IDEA where
the next safe foothold is. You have to *feel* the structure.

```
                    ╭──╮
                   ╱    ╲     ← you are HERE (a tiny dot)
              ╭───╯      ╰──╮
             ╱   α-helix     ╲
            │   spiral        │
            │   staircase     │      THE PROTEIN IS A
            ╰╮               ╭╯      MOUNTAIN YOU'RE
              ╲             ╱        CLIMBING BLIND
               ╰──╮   ╭──╯
                   │   │
              ╭────╯   ╰────╮
             ╱  β-sheet      ╲
            │   flat ledge    │
            ╰─────────────────╯
                   │
            ═══════╧═══════  ground (lipid membrane?)
```

## What Makes Climbing Games Addictive

### 1. Jump King / Getting Over It / Only Up!

**The hook:** You can ALWAYS see where you came from and where you could fall to.

- **Visible progress**: you look down and see your whole path
- **Visible risk**: one mistake = fall a LONG way
- **No checkpoints** (or rare ones): stakes are real
- **Near-misses**: landing on the edge of a platform, heart pounding
- **Skill mastery**: same controls, increasingly tricky geometry
- **"One more try"**: runs are fast, death is instant, restart is instant

**Why people keep climbing:**
- The sunk cost of height ("I can't stop now, I'm so high up")
- The mystery of what's above ("what does the top look like?")
- The pride of mastery ("I nailed that jump last time, I can do it again")
- Social proof ("my friend got higher than me")

### 2. Doodle Jump / Icy Tower

**The hook:** The platforms are GENERATED, you never know what's next.

- Auto-scrolling upward (you die if you fall below the screen)
- Platforms get smaller and further apart as you climb
- Power-ups break the monotony
- High score = height reached
- Infinite replayability because it's random each time

### 3. Celeste / Hollow Knight (precision platformers)

**The hook:** Extremely tight controls + level design that teaches through failure.

- You WILL die 100 times on a screen
- But each death teaches you something
- The satisfaction of finally clearing a hard section is enormous
- Narrative reward for persistence

## Why Protein Structure IS a Climbing Game

### Natural Vertical Structure

Proteins aren't random blobs — they have **directionality**:

```
N-terminus (bottom)
    │
    ↓ peptide backbone goes through...
    │
    ├── secondary structures (helices, sheets)
    ├── loops connecting them
    ├── domains
    │
    ↓
C-terminus (top? or wherever)
```

You can orient the protein so the backbone flows **upward**. Now it's a climbing route.

### Helix = Spiral Staircase

An alpha helix has **3.6 residues per turn**, rising **5.4Å per turn** (1.5Å per residue).

```
    ╭─●─╮          Turn 4 (residues 11-14)
   ●     ●
    ╰─●─╯
    ╭─●─╮          Turn 3 (residues 7-10)
   ●     ●
    ╰─●─╯
    ╭─●─╮          Turn 2 (residues 4-6)
   ●     ●
    ╰─●─╯
    ╭─●─╮          Turn 1 (residues 1-3)
   ●     ●
    ╰─●─╯

Each ● is a Cα atom = a platform
The spiral creates a NATURAL staircase
You run around and around, going up
```

**Gameplay feel**: Safe, rhythmic, almost meditative. Like running up a spiral
staircase in a castle. You build confidence here. But the helix can be
LONG — 20+ residues — and if you slip off the outer edge, you fall.

### Sheet = Highway / Flat Bridge

A beta sheet is **flat and extended**. Multiple strands run parallel.

```
  ──●──●──●──●──●──●──    strand 1 (flat bridge)
     │     │     │
  ──●──●──●──●──●──●──    strand 2 (parallel bridge below)
     │     │     │
  ──●──●──●──●──●──●──    strand 3
```

**Gameplay feel**: Fast running section. You sprint across the flat surface.
But sheets can be tilted, twisted, or have gaps between strands. You might
need to jump between parallel strands (like jumping between lanes on a highway).

### Loop = The Scary Part

Loops are **irregular**, no repeating pattern. This is where the geometry
goes wild.

```
         ●
        ╱ ╲
       ●   ●──●
      ╱       ╱
     ●    ●──╯
      ╲  ╱
       ●╯       ← WHERE DO I JUMP?!
```

**Gameplay feel**: This is the HARD part. Platforms are at weird angles,
random distances. You can't predict where the next one is. You have to
look carefully, time your jumps. This is where you fall. This is where
the game gets tense.

### Binding Pocket = Boss Arena / Treasure Room

The binding pocket is a **concave surface** — a bowl or cave in the protein.

```
    ╲                  ╱
     ╲   BINDING      ╱
      ╲  POCKET      ╱
       ╲   ⭐       ╱     ← ligand = treasure
        ╲          ╱
         ╲________╱
```

**Gameplay feel**: You descend into the pocket (risky — can you get back out?).
The ligand is the prize. Grab it and climb back up. Or it's a checkpoint/save point.

## The "No Path" Design

### Why You Don't Know Where to Jump

In real protein structures:
1. The ribbon representation is **smooth** — you see the shape but not individual atoms
2. Side chains stick out at **unpredictable** angles
3. The backbone twists and turns in 3D — what looks close from one angle is far from another
4. Some surfaces are **concave** (pockets) — you can fall IN
5. There's no "correct direction" — you pick your own route up

### How to Create the "Guess the Path" Feeling

**Option A: Hidden Platforms**
- The protein surface is visible (ribbon/surface rendering)
- But only SOME spots are solid enough to stand on (Cα atoms, hydrogen bond donors)
- Others look solid but you fall through
- You learn which amino acid types are "safe" → biology teaching!

**Option B: Fog of Height**
- You can see ~20 residues above you, everything higher is in fog/cloud
- As you climb, new sections reveal themselves
- Creates the "what's up there?" mystery

**Option C: Procedural Protein**
- Don't use a fixed PDB structure
- Generate random protein-like geometry (helices, sheets, loops in random order)
- Every run is different
- Use real Ramachandran plot to keep geometry physically realistic

**Option D: Real PDB, Random Orientation**
- Take a real protein, but orient it randomly each run
- What was "up" last time might be "sideways" this time
- Same structure, completely different climbing route

## Scale and Feel

### You Are TINY

```
Player height:  ~2Å  (about the size of a water molecule)
Residue spacing: ~3.8Å (Cα to Cα along backbone)
Helix diameter: ~12Å
Sheet width:    ~7Å per strand
Protein height: 50-500Å (a medium protein like myoglobin)

So the protein is 25-250x your height.
That's like climbing a 25-250 story building.
```

A small protein (100 residues) = 100 platforms to reach the top.
A large protein (1000 residues) = an epic climb.

### Camera

```
OPTION 1: Fixed vertical scroll (Doodle Jump style)
  - Camera follows you upward
  - You can see ~30 platforms at a time
  - Simple, proven, mobile-friendly

OPTION 2: Third-person follow (Jump King style)
  - Camera stays behind and above you
  - You see the 3D protein structure around you
  - More immersive, harder to control

OPTION 3: Side-view 2.5D
  - View the protein from the side
  - 3D ribbon rendering but 2D gameplay
  - Platforms are the "silhouette" of the structure
  - Easiest to implement, most readable

OPTION 4: First-person
  - You ARE on the protein, looking up
  - Most immersive, most disorienting
  - Hard to see platforms → increases "guessing" feel
```

**Recommendation for shorts:** Option 3 (side-view 2.5D) or Option 1 (vertical scroll).
They're visually clear in a small phone screen and make the climbing progress obvious.

## Amino Acid → Platform Properties

### The 20 Amino Acids as 20 Platform Types

| AA | Property | Platform | Feel |
|----|----------|----------|------|
| **G** (Gly) | Tiny, flexible | Tiny dot platform | Hard to land on |
| **A** (Ala) | Small, stable | Small solid platform | Reliable |
| **V** (Val) | Medium, hydrophobic | Medium, slightly slippery | OK |
| **L** (Leu) | Bulky, hydrophobic | Large, slippery | Easy to stand, hard to grip |
| **I** (Ile) | Bulky, branched | Large, oddly shaped | Unpredictable |
| **P** (Pro) | Rigid, forces turn | Fixed-angle platform | Forces you to change direction |
| **F** (Phe) | Ring, aromatic | Ring-shaped platform (hole in middle) | Can fall through! |
| **W** (Trp) | Largest, double ring | Huge platform with hole | Safe landing but risky center |
| **M** (Met) | Sulfur, flexible | Bouncy platform | Sends you higher |
| **S** (Ser) | Polar, OH group | Sticky platform | Slows you down |
| **T** (Thr) | Polar, branched | Sticky + oddly shaped | Hard to leave |
| **C** (Cys) | Can form bridges | Bridge connector | Links two distant points! |
| **Y** (Tyr) | Ring + OH | Ring platform, sticky edge | Mixed |
| **H** (His) | Can be charged | Switchable: solid ↔ phasing | Changes with pH! |
| **K** (Lys) | Long positive chain | Tall bouncy antenna | Catapults you up |
| **R** (Arg) | Long positive branched | Tall trampoline | Big bounce, hard to control |
| **D** (Asp) | Short negative | Magnet pull-down | Pulls you toward it |
| **E** (Glu) | Long negative | Longer magnet field | Attracts from further |
| **N** (Asn) | Polar amide | Glass platform (transparent) | Can't see it until close |
| **Q** (Gln) | Long polar amide | Long glass platform | Invisible bridge |

### Learning Through Play

Players would naturally learn:
- "Glycine platforms are tiny and hard" → glycine IS flexible and small
- "Proline forces me to turn" → proline DOES force backbone turns
- "Cysteine bridges connect distant parts" → disulfide bonds DO bridge chains
- "Lysine and arginine bounce me up" → they DO stick up from the surface
- "Phenylalanine has a hole" → it IS a ring structure

**The game teaches protein chemistry without ever showing a textbook.**

## Scoring and Progression

### Height = Score

```
SCORE: 147 Å
RESIDUE: 89/154 (PHE)
PROTEIN: 1MBN (Myoglobin)
HEIGHT RECORD: 203 Å (reached C-terminus!)
```

### Achievements

- **First Summit**: Reach the top of any protein
- **Helix Runner**: Sprint through a 20+ residue helix without stopping
- **Sheet Surfer**: Cross a 5-strand beta sheet
- **Loop Survivor**: Cross a 10+ residue loop without falling
- **Pocket Diver**: Enter and exit a binding pocket
- **Bridge Walker**: Cross a disulfide bridge between chains
- **Speed Fold**: Summit a protein in under 60 seconds
- **100 Proteins**: Climb 100 different PDB structures
- **Giant Killer**: Summit a 500+ residue protein

### Difficulty Curve

```
EASY PROTEINS (tutorial):
  - 1L2Y (Trp-cage, 20 residues) — tiny, quick climb
  - 2I9M (villin headpiece, 35 residues) — small but real

MEDIUM PROTEINS:
  - 1MBN (myoglobin, 154 residues) — 8 helices, classic
  - 1ERM (also myoglobin variant)
  - 4INS (insulin, 51+30 residues, 2 chains)

HARD PROTEINS:
  - 1HHO (hemoglobin, 4 chains, 574 residues total)
  - 3J3Q (ribosome subunit) — absolutely massive

BOSS PROTEINS:
  - 6VXX (COVID spike, trimer) — 3807 residues
  - 4V9D (ribosome) — thousands of residues, RNA + protein
```

## Multiplayer Ideas

### Race Mode
- 2-4 players climbing the same protein simultaneously
- Ghost trails show other players' paths
- First to the top wins

### Tag Mode
- One player is the "enzyme" — chasing others on the protein surface
- If tagged, you're "cleaved" (eliminated)
- Last one standing wins

### Cooperative
- Both players must reach the binding pocket
- One player is the "ligand," the other guides them
- Communication required ("jump left! no, YOUR left!")

## Connection to Subset Sum / Math Content

### The Climbing IS the Math

Each jump decision is a **binary choice** (jump here or not) — exactly Subset Sum.

```
You have n possible footholds above you: {a₁, a₂, ..., aₙ}
Each aᵢ is a height gain
You need to reach target height t

WHICH SUBSET DO YOU CHOOSE?

This IS Subset Sum.
Played physically.
On a protein.
```

### Math Pickups

As you climb, collect floating equations:
- Grabbing "$|A+B| \geq |A|+|B|-1$" unlocks a preview of platforms above (Cauchy-Davenport reveals structure)
- Grabbing "$D(\mathbb{Z}/n\mathbb{Z}) = n$" gives you exactly n safe jumps (Davenport constant)
- Grabbing "$2^{n/2}$" splits the screen to show two paths (meet-in-the-middle)

## Technical: PDB → Platformer Level

### Pipeline

```
PDB file (e.g., 1MBN.pdb)
    ↓
Parse: BioPython or custom parser
    ↓
Extract: Cα coordinates, secondary structure (DSSP)
    ↓
Orient: Align principal axis vertically (PCA)
    ↓
Scale: 1Å = 10 game units
    ↓
Generate platforms:
    - Each Cα → platform at (x, y, z)
    - Size based on amino acid type
    - Color based on property (hydrophobic=grey, positive=red, etc.)
    - Secondary structure → platform behavior
    ↓
Add decorations:
    - Ribbon rendering as background
    - Side chains as scenery
    - Water molecules as particles
    - Ligands as collectibles
    ↓
Export: UE5 level / Three.js scene / Godot scene
```

### Prototype Approach (fastest)

```python
# 1. Read PDB
from Bio.PDB import PDBParser
parser = PDBParser()
structure = parser.get_structure('protein', '1MBN.pdb')

# 2. Extract Cα positions
platforms = []
for residue in structure.get_residues():
    if 'CA' in residue:
        ca = residue['CA']
        platforms.append({
            'pos': ca.get_vector().get_array(),
            'aa': residue.get_resname(),
            'id': residue.get_id()[1],
        })

# 3. Orient vertically (PCA)
import numpy as np
coords = np.array([p['pos'] for p in platforms])
coords -= coords.mean(axis=0)
_, _, Vt = np.linalg.svd(coords)
coords = coords @ Vt.T  # align with principal components
# Z-axis = tallest dimension = UP

# 4. Output as JSON for game engine
import json
level = {
    'protein': '1MBN',
    'platforms': [
        {'x': float(c[0]), 'y': float(c[2]), 'z': float(c[1]),  # y=up
         'aa': p['aa'], 'id': p['id']}
        for c, p in zip(coords, platforms)
    ]
}
json.dump(level, open('level_1MBN.json', 'w'), indent=2)
```

### Rendering the Background Ribbon

Options:
1. **py3Dmol** → screenshot → static background
2. **Mol*** → WebGL → live background (web version)
3. **UE5 custom mesh** → import ribbon as static mesh (Atomica approach)
4. **Simple cylinder/arrow representation** → draw ourselves in game engine

For the SHORT VIDEOS, option 1 (screenshot) is fastest.
For the GAME, option 2 or 3.
