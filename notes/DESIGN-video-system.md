# Video Production System: Technical Design

## Architecture Overview

```
┌──────────────────────────────────────────────────────┐
│                   PIPELINE                            │
│                                                      │
│  notes/*.md → script generator → teleprompter        │
│       ↓              ↓               ↓               │
│  LaTeX render   voice synth    presenter.py          │
│       ↓              ↓               ↓               │
│  equation PNGs   audio.wav     OBS scene ctrl        │
│       ↓              ↓               ↓               │
│  ┌─────────────────────────────┐                     │
│  │     FFmpeg compositor       │                     │
│  │  ┌───────────────────────┐  │                     │
│  │  │   MATH (top 50%)      │  │                     │
│  │  │   equations + text    │  │                     │
│  │  ├───────────────────────┤  │                     │
│  │  │   ATOMICA (bot 50%)   │  │                     │
│  │  │   gameplay capture    │  │                     │
│  │  └───────────────────────┘  │                     │
│  └─────────────────────────────┘                     │
│       ↓                                              │
│  final_short.mp4 (1080x1920, 15-60s)                │
│       ↓                                              │
│  upload to TikTok / YouTube Shorts                   │
└──────────────────────────────────────────────────────┘
```

## Component Details

### 1. Script Generator (`scripts/generate_script.py`)

Input: a notes/*.md file
Output: a structured script JSON

```json
{
  "episode": 2,
  "short": 1,
  "title": "Sumsets grow",
  "duration_s": 15,
  "math_slides": [
    {
      "time": 0.0,
      "latex": "A + B = \\{a + b : a \\in A, b \\in B\\}",
      "caption": "The sumset of A and B",
      "duration": 5.0
    },
    {
      "time": 5.0,
      "latex": "|A + B| \\geq |A| + |B| - 1",
      "caption": "Cauchy-Davenport: sumsets always grow",
      "duration": 5.0
    },
    {
      "time": 10.0,
      "latex": "|A| > p/2 \\implies A + A = \\mathbb{Z}/p\\mathbb{Z}",
      "caption": "Past half? Everything is reachable.",
      "duration": 5.0
    }
  ],
  "voiceover_text": "When you add two sets together, the result is ALWAYS bigger. Cauchy-Davenport says the sumset has at least |A| plus |B| minus 1 elements. And once your set is bigger than half the group? Every single element is reachable. The adversary has nowhere to hide.",
  "gameplay_tags": ["protein_surface", "collecting_atoms", "expansion"],
  "protein_pdb": "1ERM"
}
```

### 2. LaTeX Renderer (`scripts/render_latex.py`)

Renders equations as transparent PNGs with animation keyframes.

```python
# Uses matplotlib + latex backend
# Output: sequence of PNGs with alpha channel
# Style: dark background, cyan/gold/white text
# Animation: equations appear term-by-term (typewriter effect)

STYLE = {
    "background": "#0a0a0a",
    "text_color": "#ffffff",
    "variable_color": "#00d4ff",  # cyan for variables
    "operator_color": "#ffffff",   # white for operators
    "result_color": "#ffd700",     # gold for key results
    "font_size": 48,
    "font": "Computer Modern",
}
```

### 3. Voice Synthesis

Options (ranked by quality):
1. **ElevenLabs** — best quality, API cost ~$0.01/short
2. **Bark** (local) — free, good quality, runs on GPU
3. **Edge TTS** — free, Microsoft voices, decent
4. **Your own voice** via presenter.py — most authentic

Target voice style: fast, excited, like a speedrun commentary.

### 4. Atomica Gameplay Capture

**Option A: Pre-recorded library**
- Record 10-minute sessions of Atomica gameplay
- Tag segments: "jumping", "collecting", "falling", "exploring"
- Auto-select matching segments based on `gameplay_tags`

**Option B: Live composite**
- Use OBS virtual camera output from Atomica
- presenter.py controls OBS scenes
- Record math + gameplay simultaneously

**Option C: Replay system (ideal)**
- Atomica records player position/actions as JSON
- Replay at any time, camera angle controlled programmatically
- Perfect synchronization with math content

### 5. FFmpeg Compositor (`scripts/compose.sh`)

```bash
#!/bin/bash
# Compose split-screen vertical video

MATH_VIDEO="$1"    # 1080x960 math explainer
GAME_VIDEO="$2"    # 1080x960 Atomica gameplay
AUDIO="$3"         # voiceover audio
OUTPUT="$4"

ffmpeg -i "$MATH_VIDEO" -i "$GAME_VIDEO" -i "$AUDIO" \
  -filter_complex "
    [0:v]scale=1080:960[top];
    [1:v]scale=1080:960[bot];
    [top][bot]vstack=inputs=2[v];
    [v]drawtext=text='doi.bio':fontsize=24:fontcolor=white@0.5:
      x=w-tw-20:y=h-th-20[vout]
  " \
  -map "[vout]" -map "2:a" \
  -c:v libx264 -preset fast -crf 18 \
  -c:a aac -b:a 128k \
  -t 15 \
  -s 1080x1920 \
  "$OUTPUT"
```

### 6. Integration with presenter.py

Extend the existing folding vault's presenter.py:

```python
# New commands for math shorts
COMMANDS = {
    'n': 'next_equation',      # advance to next LaTeX slide
    'g': 'switch_to_game',     # OBS: switch to Atomica scene
    'm': 'switch_to_math',     # OBS: switch to math scene
    'r': 'record_short',       # start 15s recording
    's': 'stop_recording',     # stop and save
    'p': 'play_voiceover',     # play TTS audio
}
```

## Atomica Platformer Mode

### New Game Mode: "Proof Runner"

A special Atomica game mode designed for these videos:

```
PROOF RUNNER MODE
─────────────────
Platform: Protein surface (PDB structure)
Goal: Collect all "proof tokens" before time runs out
Tokens: Floating LaTeX symbols (Σ, ∀, ∃, ∈, ≤)
Obstacles: "Counterexample" blocks (red cubes)
Powerups: "Lemma" pickups (green orbs) — clear obstacles
Score: Current mathematical quantity being discussed
Timer: Matches video duration (15s / 30s / 60s)

Level Generation:
- Parse PDB file → extract surface mesh
- Place platforms on alpha-carbon positions
- Spacing based on amino acid sequence distance
- Binding pockets become "boss areas"
- Secondary structure (helix/sheet) determines platform type:
  - Alpha helix: spiral staircase
  - Beta sheet: flat platforms
  - Loop: wobbly moving platforms
```

### Protein-Math Mappings

| Math Concept | Protein Analog | Gameplay |
|-------------|---------------|----------|
| Subset Sum | Binding energy | Collect atoms to hit target energy |
| Sumset $A+B$ | Domain fusion | Two protein domains merge |
| Freiman structure | Repeated motifs | Symmetric level layout |
| Phase transition | Folding/unfolding | Protein collapses at threshold |
| Fourier transform | Crystallography | X-ray diffraction overlay |
| Lattice | Crystal packing | Grid-based level |
| Zero-sum | Charge neutrality | Balance +/- charges |
| NP-completeness | Protein folding | "This level is NP-hard" badge |
| Eigenvalues | Vibrational modes | Platform oscillation frequencies |
| Entropy | Conformational freedom | Platform randomness |

### Score Display

The score in the game dynamically shows the mathematical quantity:

```
┌────────────────────┐
│ SCORE: |A+A| = 47  │  ← changes as you collect
│ TARGET: 2|A|-1 = 49│  ← Cauchy-Davenport bound
│ COMBO: x3          │  ← proof step multiplier
│ ⏱ 00:12            │
└────────────────────┘
```

## Visual Style Guide

### Math Panel (Top Half)

```
Background: #0a0a0a (near black)
Accent glow: #00d4ff (cyan) behind key terms
Equations: White, Computer Modern, 48pt
Animation: Equations build left-to-right
Transitions: Fade + slight upward drift
Caption: Bottom of math panel, 24pt, #888888
Border: 2px #00d4ff glow between panels
```

### Game Panel (Bottom Half)

```
Atomica default rendering (UE5)
Protein: CPK or surface coloring
HUD: Minimal, top-left corner
Camera: Third-person, slightly above player
Motion: Always moving (no standing still)
Particle effects: On collecting proof tokens
```

### Typography

```
Title card: Burbank (Atomica's font), bold
Math: Computer Modern (LaTeX default)
HUD: Monospace (JetBrains Mono)
Captions: Inter, semi-bold
```

## Production Pipeline

### Batch Production (72 videos)

```
for episode in 01..24:
    for short in 1..3:
        1. generate_script(notes/{episode}-*.md, short)
        2. render_latex(script.math_slides)
        3. synthesize_voice(script.voiceover_text)
        4. select_gameplay(script.gameplay_tags)
        5. compose(math_video, game_video, audio)
        6. add_metadata(title, tags, description)
        7. output → shorts/{episode}-{short}.mp4
```

### Estimated Production Time

| Step | Per Video | Total (72) |
|------|----------|------------|
| Script generation | 2 min (automated) | 2.5 hours |
| LaTeX rendering | 1 min (automated) | 1.2 hours |
| Voice synthesis | 30 sec (automated) | 36 min |
| Gameplay selection | 5 min (semi-auto) | 6 hours |
| Composition | 1 min (automated) | 1.2 hours |
| QA review | 3 min (manual) | 3.6 hours |
| **Total** | **~12 min** | **~15 hours** |

### Automation Level

- **Fully automated:** script gen, LaTeX, voice, composition
- **Semi-automated:** gameplay selection (tag-based), QA
- **Manual:** gameplay recording sessions (but reusable)

## Distribution Strategy

### Platforms
1. **TikTok** — primary, algorithm favors short educational content
2. **YouTube Shorts** — secondary, long-tail discoverability
3. **Instagram Reels** — tertiary, cross-post
4. **X/Twitter** — clips as engagement posts

### Posting Schedule
- 3 shorts/day for 24 days = complete series in ~1 month
- Or 1/day for ~2.5 months (more sustainable)

### Hashtags
```
#math #subsetsum #NPcomplete #protein #biology #science
#learnmath #complexity #proofassistant #lean4 #atomica
#proteinfolding #compsci #numbertheory #algebra
```

### Series Branding
- **Series name:** "Protein Proofs" or "NP-Hard Speedrun"
- **Catchphrase:** "15 seconds. One theorem. One protein."
- **Recurring elements:** same intro sound, same border style, episode counter
