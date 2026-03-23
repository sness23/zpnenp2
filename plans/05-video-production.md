# Video Production Plan

## Current State

- 12 videos produced (episodes 1-5, 2-3 shorts each)
- Visual style: dark bg, cyan/gold/white, Computer Modern math
- Audio: espeak-ng (placeholder quality)
- Bottom panel: Atomica placeholder (static image with dots)
- Resolution: 1080×1920 (vertical), 15 seconds each

## Episodes Produced

| Episode | Topic | Shorts | Status |
|---------|-------|--------|--------|
| EP01 | Complexity Theory | 3 | ✅ Complete |
| EP02 | Additive Combinatorics | 3 | ✅ Complete |
| EP03 | Additive Number Theory | 2 | ✅ Complete |
| EP04 | Zero-Sum Theory | 2 | ✅ Complete |
| EP05 | Lattices | 2 | ✅ Complete |
| EP06-24 | Remaining 19 topics | 0 | Scripts written, not rendered |

## To Produce Next

### Batch 2: Episodes 6-12 (21 shorts)
Add to EPISODES dict in `render_slides.py`:
- EP06: Cryptography (3 shorts)
- EP07: Analytic Number Theory (3 shorts)
- EP08: Fourier Analysis (3 shorts)
- EP09: Probability (3 shorts)
- EP10: Algebra (3 shorts)
- EP11: Optimization (3 shorts)
- EP12: Logic & Proof Complexity (3 shorts)

### Batch 3: Episodes 13-24 (36 shorts)
- EP13-24: remaining 12 topics × 3 shorts each

## Audio Upgrade Path

### Option 1: Record own voice
- Read scripts from `audio/epXX-sX.txt`
- Record in quiet room, 15s per short
- Total: ~18 minutes of recording for all 72 shorts
- **Pros:** authentic, free, fast turnaround
- **Cons:** requires quiet space, consistent quality

### Option 2: ElevenLabs API
```python
from elevenlabs import generate, save
audio = generate(text=script, voice="Adam", model="eleven_turbo_v2")
save(audio, f"audio/ep{ep:02d}-s{short}.mp3")
```
- **Pros:** professional quality, consistent, API already installed
- **Cons:** cost (~$0.01/short = $0.72 total), requires API key

### Option 3: Better local TTS
- Download a piper model: `piper --model en_US-lessac-medium`
- Much better than espeak-ng, still free
- **Pros:** free, good quality, offline
- **Cons:** requires model download (~100MB)

## Bottom Panel Upgrade Path

### Phase 1: Protein rotation (easy)
- Use py3Dmol to render a slowly rotating protein
- Record as video, use as bottom panel
- Different protein per episode (matches topic)

### Phase 2: Protein climber gameplay (medium)
- Record gameplay sessions with `protein_climber.py`
- Use OBS or ffmpeg screen capture
- 15-second clips tagged to match episode content

### Phase 3: Full Atomica integration (hard)
- Implement "Director mode" in Atomica UE5
- Scripted gameplay sequences synced to math slides
- Automated capture pipeline

## Distribution Plan

### Platform Setup
1. Create TikTok account: @proteinproofs or @doi.bio
2. Create YouTube channel: "Protein Proofs"
3. Cross-post to Instagram Reels, X/Twitter

### Posting Schedule
- **Aggressive:** 3 shorts/day × 24 days = complete in ~1 month
- **Sustainable:** 1 short/day × 72 days = ~2.5 months
- **Recommended:** 2 shorts/day × 36 days = ~5 weeks

### Hashtags
```
#math #subsetsum #NPcomplete #protein #science
#learnmath #complexity #proofassistant #lean4
#proteinfolding #compsci #numbertheory #atomica
```

### Metadata Template
```
Title: "{topic}: {equation}" | Protein Proofs EP{N}
Description: "{one-line summary}. Part of the Protein Proofs series
exploring 24 areas of mathematics through the lens of the Subset Sum
problem. Formal proofs in Lean 4: github.com/sness23/zpnenp2"
Tags: math, computer science, protein, NP-complete, subset sum
```

## Commands to Produce

```bash
# Render all slides
python3 scripts/render_slides.py --all

# Generate all voiceovers
python3 scripts/make_voiceover.py --all

# Compose all videos
python3 scripts/compose_short.py --all

# View a specific video
mpv output/ep01-s1.mp4
```
