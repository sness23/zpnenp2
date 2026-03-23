# Game Development Plan: Protein Climber

## Current State

- Pygame prototype: `scripts/protein_climber.py`
- Level generator: `scripts/pdb_to_level.py`
- One level: myoglobin 1MBN (153 platforms, 107 shortcuts)
- Basic mechanics: movement, jump (charge), gravity, collision
- 20 amino acid platform types with distinct properties
- Backbone visualization, height scoring, HUD

## Immediate Improvements (next session)

### Physics Tuning
- Increase platform collision tolerance (currently too tight)
- Adjust gravity for better game feel (currently 0.4, try 0.3)
- Increase jump power range (currently -8 to -12, try -7 to -14)
- Add coyote time (can jump briefly after leaving platform edge)
- Add wall slide / wall jump for helices

### Camera
- Smoother vertical tracking (increase lerp from 0.1 to 0.15)
- Add slight horizontal centering toward platforms
- Show more of the protein above (increase look-ahead)
- Parallax: backbone moves slower than platforms

### Visual Polish
- Platform glow when player is near
- Particle trail behind player
- Screen shake on hard landing
- Fade platforms in/out based on distance from player
- Background gradient shifts as you climb higher

## More Proteins

### Download and Generate Levels
```bash
# Small proteins (tutorial)
curl -sL https://files.rcsb.org/download/1L2Y.pdb -o assets/1L2Y.pdb  # Trp-cage, 20 res
curl -sL https://files.rcsb.org/download/2I9M.pdb -o assets/2I9M.pdb  # Villin, 35 res

# Medium proteins
curl -sL https://files.rcsb.org/download/1EMA.pdb -o assets/1EMA.pdb  # GFP, 238 res
curl -sL https://files.rcsb.org/download/4INS.pdb -o assets/4INS.pdb  # Insulin, 51 res

# Large proteins (boss levels)
curl -sL https://files.rcsb.org/download/1HHO.pdb -o assets/1HHO.pdb  # Hemoglobin, 574 res

# Generate all levels
for f in assets/*.pdb; do
  name=$(basename $f .pdb)
  python3 scripts/pdb_to_level.py $f --output levels/$name.json
done
```

### Level Difficulty Curve
| Level | Protein | Residues | Difficulty | Tutorial Focus |
|-------|---------|----------|------------|----------------|
| 1 | 1L2Y (Trp-cage) | 20 | Easy | Basic jumping |
| 2 | 2I9M (Villin) | 35 | Easy | Amino acid types |
| 3 | 4INS (Insulin) | 51 | Medium | Multi-chain |
| 4 | 1MBN (Myoglobin) | 153 | Medium | Helix climbing |
| 5 | 1EMA (GFP) | 238 | Hard | Beta barrels |
| 6 | 1HHO (Hemoglobin) | 574 | Hard | Quaternary structure |

## Atomica Integration

### Path 1: Pygame → Web (Three.js)
- Port protein_climber.py to JavaScript + Three.js
- Run in browser (shareable, no install)
- Host on doi.bio
- Use 3D protein rendering as background

### Path 2: Pygame → UE5 (Atomica)
- Port mechanics to Atomica's existing UE5 codebase
- Use Atomica's 3D protein surface rendering
- Add platformer physics layer
- Steam release as "Atomica: Proof Runner" mode

### Path 3: Keep Pygame (simplest)
- Polish the current prototype
- Good enough for video capture
- Fast iteration
- Cross-platform

**Recommendation:** Path 3 for now (video capture), Path 1 later (web sharing).

## Game-Math Integration

### Math Pickups (future feature)
```
Floating equations appear during gameplay:
- Grab "D(ℤ/nℤ) = n" → n safe jumps (Davenport shield)
- Grab "|A+B| ≥ |A|+|B|-1" → reveal platforms above
- Grab "2^{n/2}" → split-screen showing two routes
- Grab "∏(1+x^a)" → show all achievable heights
```

### Score as Mathematical Quantity
```
Current score: HEIGHT in Angstroms
Future options per episode:
- |Σ(A)| (number of distinct achievable sums from collected items)
- D(G) - k (how far from Davenport constant)
- density d = n/log₂M (dynamic density of collected set)
```

## Video Capture

### Record Gameplay for Shorts
```bash
# Screen record with ffmpeg (framebuffer capture)
ffmpeg -video_size 540x960 -framerate 30 \
  -f x11grab -i :0.0+100,100 \
  -t 15 captures/gameplay_1MBN.mp4

# Or use OBS:
# Scene 1: protein_climber.py window (540×960)
# Record to captures/ directory
```

### Director Mode (future)
Add to protein_climber.py:
```python
# F5: Start scripted 15-second sequence
# - Player follows predefined path
# - Camera angle optimized for video
# - Actions timed to match math slide transitions
# - Exports to captures/ep{N}-s{M}-gameplay.mp4
```
