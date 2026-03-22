# Why People Climb: The Psychology of Vertical Platformers

## The Primal Pull

Humans have a deep, pre-rational response to height:
- **Achievement**: "I am ABOVE where I was"
- **Risk**: "If I fall, I lose everything"
- **Mastery**: "I learned this surface with my hands"
- **Exploration**: "What's up there? I NEED to know"

These aren't game mechanics. They're **mammalian instincts**. Every climbing
game that works taps into them.

## Case Studies

### Jump King (2019)

```
WHAT:     2D precision platformer, climb a tall tower
HOOK:     No checkpoints. Fall = lose ALL progress.
FEEL:     Tension, frustration, triumph
SALES:    2+ million copies
WHY:      The stakes are REAL. Every jump matters.

KEY MECHANIC:
  - Hold jump to charge → release to jump
  - Angle and power determined by charge time
  - You CANNOT cancel a jump once airborne
  - This single mechanic creates infinite depth
```

**What to steal:**
- Charge-jump mechanic (simple, deep)
- No hand-holding (no arrows, no guides)
- Visible fall distance (you see the void below)
- Rare checkpoints (landing on a specific residue type?)

### Getting Over It with Bennett Foddy (2017)

```
WHAT:     Climb using a hammer (absurd physics)
HOOK:     You WILL fall to the bottom. Repeatedly.
FEEL:     Rage, zen acceptance, euphoria
SALES:    3+ million copies
WHY:      The designer TALKS to you while you play.
          He explains WHY this is hard. WHY you keep trying.
          The narration IS the game.

KEY MECHANIC:
  - Mouse controls the hammer (analog, physics-based)
  - No discrete "platforms" — continuous surface
  - Gravity is your constant enemy
  - Some surfaces are slippery, some are grippy
```

**What to steal:**
- **Narration during gameplay** → THIS IS PERFECT for our math shorts!
  The voiceover explaining Cauchy-Davenport while you climb IS Getting Over It
- Continuous surface instead of discrete platforms
- The protein surface itself IS the terrain (not floating platforms)

### Only Up! (2023)

```
WHAT:     3D climbing game, go up forever
HOOK:     Starts in a junkyard, ends in space
FEEL:     Wonder, vertigo, "just one more ledge"
SALES:    Massive viral success on Twitch/TikTok
WHY:      The SCALE escalates. What starts small becomes cosmic.

KEY MECHANIC:
  - Standard 3D platformer controls
  - No enemies, no combat, just jumping
  - Environment tells a story through scale
  - The further up you go, the more surreal it gets
```

**What to steal:**
- **Scale escalation**: start on one protein, end up on a ribosome, end up on a cell
- The environments get more beautiful/strange as you climb
- Viral potential on TikTok (watching someone climb IS content)

### Doodle Jump (2009)

```
WHAT:     Infinite vertical scroller, auto-jump on landing
HOOK:     Simple, infinite, score-based
FEEL:     Casual, "one more try", commute-friendly
SALES:    10+ million downloads
WHY:      Zero learning curve. Tilt phone to move.

KEY MECHANIC:
  - You bounce automatically when you land
  - Tilt to steer left/right
  - Platforms disappear, move, break
  - Score = height
```

**What to steal:**
- Auto-bounce (no jump button, just steer)
- Platform variety (solid, moving, breaking)
- One-handed play (for mobile/shorts)
- Infinite mode with leaderboard

### Celeste (2018)

```
WHAT:     Precision 2D platformer with narrative
HOOK:     Extremely tight controls, dash mechanic, forgiveness
FEEL:     Flow state, determination, emotional
SALES:    1+ million copies, universal acclaim
WHY:      Controls feel PERFECT. Failure is instant but restart is instant.
          The game is about anxiety, depression, climbing as metaphor.

KEY MECHANIC:
  - Jump, dash (8 directions), wall-climb, wall-jump
  - Dash refreshes on landing
  - Screen-by-screen progression (each screen is a puzzle)
  - Death counter (shows at end, no shame)
```

**What to steal:**
- **Dash mechanic** (jump + air-dash could work on proteins)
- Screen-by-screen (each secondary structure element = one "screen")
- Death counter as a feature, not shame
- The metaphor: climbing the protein IS overcoming the NP-hard problem

## What Our Game Should Feel Like

### The Pitch

> "You're a water molecule. You're climbing a protein. You have no map.
> The helix is a spiral staircase. The sheet is a highway. The loop is chaos.
> Every amino acid is different under your feet. And the voiceover is teaching
> you zero-sum theory while you fall."

### The Unique Sauce

No other climbing game has:
1. **Real structures** — these are ACTUAL proteins from the PDB
2. **Educational stealth** — you learn amino acid properties by falling off them
3. **Math narration** — the voiceover teaches deep mathematics
4. **Scientific accuracy** — the geometry is real, the chemistry is real
5. **Community levels** — enter ANY PDB ID, climb any protein in the world

### Emotional Arc of One Run

```
0-10 seconds:  Spawn at N-terminus. Look up. It's massive. "I'm so small."
10-30 seconds: Start climbing the first helix. Rhythmic. Spiral staircase.
               Feel confident. "I can do this."
30-60 seconds: Exit helix into a loop region. Chaos. Platforms at weird angles.
               "Where do I go?" First fall. Drop 20 residues.
               Voiceover: "In zero-sum theory, the adversary constructs..."
60-90 seconds: Navigate the loop. Learn the amino acid types. "Glycine is tiny!"
               Make it through. "YES."
90-120 seconds: Beta sheet bridge. Sprint across. Fast and exhilarating.
                See the binding pocket below — a deep cave. "Should I go in?"
120-150 seconds: Reach the top region. Platforms are further apart.
                 "Almost there. Don't fall don't fall don't fall."
150-180 seconds: SUMMIT. C-terminus. Look down at the entire protein below you.
                 Score displayed. "GG."
                 Voiceover: "And THAT is why Subset Sum is NP-complete."
```

## Fear of Falling

### Why Height Works

The key emotion isn't satisfaction — it's **fear of losing progress**.

Game design principle: **loss aversion is 2x stronger than gain satisfaction.**
Losing 50 residues of height HURTS more than gaining 50 feels good.

### Designing Meaningful Falls

```
SMALL FALL (5-10 residues):
  "Oof. OK, I know where I went wrong."
  Player recovers quickly, tries again with knowledge.

MEDIUM FALL (20-50 residues):
  "Nooo! I was past that loop!"
  Frustration, but the player remembers the route.
  Second attempt is faster (skill retained).

CATASTROPHIC FALL (100+ residues):
  "..."
  Player must decide: keep going or restart?
  This is the Getting Over It moment.
  The voiceover says something philosophical.
```

### Fall Prevention (Checkpoints?)

```
OPTION A: No checkpoints (Jump King mode)
  Most hardcore. Most rewarding summit. Most rage.
  Best for: short proteins (< 100 residues), hardcore players

OPTION B: Helix checkpoints
  Each completed helix is a checkpoint.
  Fall within a loop? Return to the last helix.
  Thematic: helices are "stable" structures.
  Best for: medium proteins, most players

OPTION C: Binding site checkpoints
  Landing in a binding pocket saves progress.
  But you have to climb back OUT of the pocket.
  Risk/reward: it's safe but you lose height.
  Best for: exploration-focused play

OPTION D: Increasing checkpoints with math progress
  Each math equation you collect = a checkpoint at that height.
  Connect learning to safety.
  "Knowledge protects you from falling."
  Best for: educational version
```

## The "No Path" Mechanic Deep Dive

### Why Having No Path is Better Than Having a Path

With a marked path:
- Player follows path mindlessly
- No exploration
- No discovery
- No learning about the structure

With no path:
- Player must OBSERVE the protein
- "That looks like a ledge... is it?"
- "That helix goes UP, but that loop might shortcut..."
- Player develops INTUITION about protein structure
- Player LEARNS by failing ("oh, glycine is too small to land on")

### Visual Cues (Subtle, Not Explicit)

```
DON'T DO:
  ❌ Glowing arrows pointing up
  ❌ Highlighted "correct" platforms
  ❌ Dotted line showing the path

DO:
  ✅ Amino acids colored by type (player learns colors = safety)
  ✅ Subtle shadow/lighting shows depth (which ledges are closer)
  ✅ Sound cues: the protein "resonates" when you're near a stable spot
  ✅ Particle effects: water molecules float near polar residues (safe!)
  ✅ Previous player ghosts (multiplayer: see where others climbed)
```

### Route-Finding as Puzzle

Multiple routes exist on every protein:

```
ROUTE A: Follow the backbone (sequential)
  - Longest path but most platforms
  - Safe but slow
  - For beginners

ROUTE B: Skip between helices (structural shortcut)
  - Jump from one helix to another that's spatially close
  - Faster but requires knowledge of 3D structure
  - For intermediate players

ROUTE C: Side chain parkour
  - Use bulky side chains (Trp, Phe, Tyr) as stepping stones
  - Shortest path but hardest jumps
  - For experts

ROUTE D: Disulfide bridge highways
  - Cysteine-cysteine bridges connect distant parts
  - Warp tunnels across the protein
  - High risk, high reward
```

## Visual Design for Protein Levels

### The Ribbon as Background

```
The ribbon rendering is the BACKDROP, not the gameplay surface.

Layer 1 (far background): Dark space, stars, floating water molecules
Layer 2 (mid background): Protein ribbon rendering (semi-transparent)
Layer 3 (gameplay): Cα platforms, side chain decorations
Layer 4 (foreground): Player, particles, UI

The ribbon is always visible, rotating slowly.
It shows you the SHAPE of the mountain you're climbing.
But you can't stand on the ribbon — you stand on the atoms.
```

### Color by Secondary Structure

```
HELIX platforms:     Red/coral    (classic PDB coloring)
SHEET platforms:     Yellow/gold
LOOP platforms:      Green/grey
TURN platforms:      Cyan/teal
DISULFIDE bridges:   Gold with glow
BINDING POCKET:      Dark purple with sparkles
LIGAND:              Bright green (the prize)
```

### Lighting

```
Light source: from below (dramatic uplighting)
  - Creates shadows on the platforms above you
  - Makes height feel more dramatic
  - Rim lighting on the protein ribbon

Volumetric fog at the bottom:
  - You can't see where you'd fall to
  - "The void" below creates tension
  - Fog clears as you climb higher (reward)

Glow from binding pockets:
  - Visible from far away
  - Guides exploration without arrows
```

## Sound Design

```
AMBIENT:    Low rumble of molecular vibrations
            Water molecules tinkling
            Distant protein folding sounds (creaking, shifting)

JUMPING:    Soft "tik" on landing (varies by amino acid hardness)
            "Boing" on lysine/arginine (positively charged = bouncy)
            "Splat" on serine/threonine (polar = sticky)
            "Tink" on phenylalanine (aromatic ring resonance)

FALLING:    Whoosh of air
            Heartbeat getting faster
            Impact sound proportional to fall distance

CLIMBING:   Music builds as you get higher
            Key changes at each secondary structure transition
            Full orchestral at the summit

NARRATION:  Math voiceover plays during loop regions
            (loops are slow, careful sections — perfect for learning)
            Voiceover pauses during helix sprints
            (let the player focus on the rhythm)
```

## Connection to Atomica

### What Already Exists in Atomica

```
FROM EXPLORATION REPORT:
  - PDB loading and parsing ✅
  - Molecular surface rendering ✅
  - Player character ✅
  - Camera system ✅
  - UE5 framework ✅
  - Steam integration ✅

WHAT NEEDS TO CHANGE:
  - Physics: add gravity, jumping, falling
  - Level: orient protein vertically
  - Platforms: extract from Cα atoms
  - Camera: vertical follow instead of orbital
  - HUD: height score, residue info
  - Controls: simplified for platformer
```

### Migration Path

```
Phase 1: Add jump mechanic to existing Atomica movement
Phase 2: Add gravity (toward "down" direction, not protein center)
Phase 3: Generate platform colliders at Cα positions
Phase 4: Orient protein vertically (PCA axis)
Phase 5: Add score = height tracking
Phase 6: Add fall detection + respawn
Phase 7: Add checkpoint system (helices)
Phase 8: Polish: particles, sound, music
```
