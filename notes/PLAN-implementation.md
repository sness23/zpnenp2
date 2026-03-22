# Implementation Plan: Protein Math Shorts + Atomica Platformer

## Phase 0: Proof of Concept (1 video, 1 day)

### Goal: Make ONE 15-second short, end-to-end

```
Pick: Episode 01, Short 1 — "What IS Subset Sum?"
Math: Render Σaᵢxᵢ = t equation with matplotlib
Game: Record 15s of existing Atomica exploration
Voice: Record yourself or use Edge TTS
Compose: FFmpeg split-screen vertical
Post: Upload to TikTok + YouTube Shorts
```

### Minimum tools needed:
- `matplotlib` + LaTeX for equation rendering
- `ffmpeg` for compositing
- Atomica (existing build) for gameplay
- OBS for screen capture
- A microphone (or TTS)

### Script for POC:

```
[0-3s]  TITLE: "SUBSET SUM in 15 seconds"
[3-8s]  EQUATION: Σᵢ aᵢxᵢ = t, xᵢ ∈ {0,1}
        VOICE: "Given n numbers, can you pick some that add to exactly t?"
[8-12s] EQUATION: 2ⁿ possible subsets
        VOICE: "There are 2-to-the-n possible subsets. That's a LOT."
[12-15s] TEXT: "This is NP-COMPLETE."
         VOICE: "And that's why this problem is NP-complete."
         GAME: Player falls into binding pocket
```

## Phase 1: Build the Pipeline (1 week)

### Directory Structure

```
~/github/sness23/zpnenp2/
├── notes/           ← DONE (24 math topics)
├── scripts/         ← automation scripts
│   ├── generate_script.py
│   ├── render_latex.py
│   ├── synthesize_voice.py
│   ├── select_gameplay.py
│   ├── compose.sh
│   └── batch_produce.py
├── templates/       ← visual templates
│   ├── math_slide.html
│   ├── title_card.html
│   └── end_card.html
├── assets/          ← shared assets
│   ├── fonts/
│   ├── sounds/
│   └── overlays/
├── captures/        ← Atomica gameplay recordings
├── renders/         ← LaTeX equation renders
├── audio/           ← voiceover files
├── output/          ← final composed videos
└── metadata/        ← upload metadata (titles, tags, descriptions)
```

### Key Scripts to Build

#### `render_latex.py`
```python
"""
Renders LaTeX equations as PNG sequences for video compositing.

Usage: python render_latex.py --input script.json --output renders/ep01-s01/
       python render_latex.py --equation "E = mc^2" --style dark --size 1080x960

Output: Numbered PNGs (001.png, 002.png, ...) for each slide
        Plus a timing file (timing.json) for FFmpeg sync
"""
```

#### `compose.sh`
```bash
#!/bin/bash
# Compose a single short from components
# Usage: ./compose.sh <episode> <short>
#
# Expects:
#   renders/ep{E}-s{S}/    — LaTeX PNGs + timing.json
#   captures/ep{E}-s{S}.mp4 — gameplay footage
#   audio/ep{E}-s{S}.wav   — voiceover
#
# Produces:
#   output/ep{E}-s{S}.mp4  — final 1080x1920 vertical video
```

#### `batch_produce.py`
```python
"""
Produce all 72 shorts in batch.

Usage: python batch_produce.py --episodes 1-24 --shorts 1-3
       python batch_produce.py --episode 2 --short 1  # single video
       python batch_produce.py --dry-run  # show what would be produced
"""
```

## Phase 2: Atomica Platformer Mode (2-3 weeks)

### Priority: Get SOMETHING playable on protein surfaces

#### Week 1: Surface Walking
- Load PDB → extract Cα coordinates
- Place simple cube platforms at each Cα
- Player character with basic jump/run
- Camera: third-person follow
- No tokens or scoring yet — just movement

#### Week 2: Collectibles + Scoring
- Add proof tokens (Σ, ∀, ∃ as floating sprites)
- Basic score counter
- Timer (15/30/60 second modes)
- Simple obstacle blocks

#### Week 3: Polish + Video Mode
- "Director mode" for automated capture
- Scripted paths for video sync
- HUD cleanup for compositing
- Multiple protein levels (at least 3)

### Alternative: 2D Protein Platformer

If UE5 is too heavy for quick iteration:

```
Simple 2D version using:
- Pygame or Godot
- Protein backbone as 2D side-scroller terrain
- Sprite-based player character
- Much faster to prototype
- Can still look great in split-screen video

Protein → 2D:
  Project Cα positions onto longest principal component axis
  Y-axis = second component (gives "height")
  Result: side-scrolling level that follows protein shape
```

### Alternative: Web-Based (Three.js)

```
Browser protein platformer:
- Three.js + cannon.js physics
- Load PDB via MMTF
- Render surface with THREE.MeshStandardMaterial
- Player = sphere with WASD controls
- Deploy on doi.bio for instant sharing
- Screen-record for video capture
```

## Phase 3: Content Production (2-4 weeks)

### Recording Sessions

```
Session 1 (Day 1-2): Record Atomica gameplay library
  - 10 min per protein × 8 proteins = 80 min raw footage
  - Tag segments by action type
  - Store in captures/ with metadata

Session 2 (Day 3-5): Generate all scripts
  - Run generate_script.py on all 24 notes
  - Review and edit scripts for accuracy + punchiness
  - Record voiceovers (batch: ~30 min total)

Session 3 (Day 6-7): Batch render and compose
  - Render all LaTeX slides
  - FFmpeg compose all 72 shorts
  - QA review each one

Session 4 (Day 8-10): Upload and schedule
  - Upload to TikTok, YouTube, Instagram
  - Schedule 3/day posting
  - Write descriptions and tags
```

## Phase 4: Iterate and Grow

### Metrics to Track
- Views per short (which topics resonate?)
- Watch-through rate (are 15 seconds enough?)
- Comments (what questions do people ask?)
- Followers gained per episode

### Expansion Ideas

1. **Longer "deep dive" videos** for popular topics (3-5 min)
2. **Interactive web version** — play the platformer while equations appear
3. **Community challenges** — "prove this theorem in Atomica" speedruns
4. **Lean code shorts** — show actual Lean proofs building alongside gameplay
5. **Collab with math/science TikTokers** — duets with protein gameplay
6. **Course version** — structured learning path through all 24 topics
7. **Live streams** — play Atomica while explaining theorems
8. **Merch** — "I proved Cauchy-Davenport on a protein" t-shirts

### Integration with doi.bio Ecosystem

```
doi.bio website
  ├── /shorts     — embedded video gallery
  ├── /atomica    — play the platformer (web version)
  ├── /proofs     — Lean code for each theorem
  ├── /notes      — full mathematical notes (these files!)
  └── /course     — structured learning path

Each short links to:
  → Full notes (the .md files we wrote)
  → Lean source code (zpnenp repo)
  → Playable protein level (Atomica web)
  → Research papers (doi.bio literature links)
```

## Tech Stack Summary

| Component | Tool | Status |
|-----------|------|--------|
| Math notes | Markdown + LaTeX | DONE (24 files) |
| Equation rendering | matplotlib / KaTeX | To build |
| Voice synthesis | ElevenLabs / Edge TTS | To configure |
| Gameplay capture | OBS + Atomica | Atomica EXISTS |
| Video compositing | FFmpeg | To script |
| Teleprompter | presenter.py | EXISTS (folding vault) |
| Protein platformer | UE5 (Atomica) or Three.js | To build |
| Upload automation | TikTok API / yt-dlp | To configure |
| Web gallery | doi.bio | EXISTS |
| Lean proofs | zpnenp repo | 149 theorems DONE |

## What to Build FIRST

```
TODAY:
  1. ✅ Math notes (DONE — 24 files with LaTeX)
  2. Write render_latex.py (simple matplotlib script)
  3. Record 5 min of Atomica gameplay
  4. FFmpeg compose ONE short
  5. Upload to TikTok

THIS WEEK:
  6. Build batch pipeline (scripts/)
  7. Record all voiceovers
  8. Produce first 12 shorts (episodes 1-4)
  9. Start posting daily

NEXT WEEK:
  10. Prototype platformer mode (2D or web)
  11. Produce remaining 60 shorts
  12. Set up doi.bio/shorts gallery
```
