# Tech Stack & Dependencies

## Available (confirmed)

| Tool | Version | Use |
|------|---------|-----|
| Python 3 | 3.11.6 | Scripts, rendering |
| matplotlib | 3.10.8 | LaTeX equation rendering |
| Pillow | 12.0.0 | Image compositing |
| ffmpeg | 8.0.1 | Video compositing |
| pydub | 0.25.1 | Audio processing |
| elevenlabs | 2.39.0 | Voice synthesis (API) |
| piper-tts | 1.4.1 | Voice synthesis (local, free) |

## Pipeline

```
notes/*.md                    # source content (DONE)
    ↓
plans/01-episode-scripts.md   # structured scripts (DONE)
    ↓
scripts/render_slides.py      # → renders/epXX-sX/*.png
    ↓
scripts/make_voiceover.py     # → audio/epXX-sX.wav
    ↓
scripts/compose_short.py      # → output/epXX-sX.mp4
    ↓
Upload to TikTok/YouTube
```

## No LaTeX installed — using matplotlib mathtext

matplotlib's built-in math renderer handles most LaTeX:
- Greek letters: $\Sigma, \alpha, \omega$
- Fractions: $\frac{a}{b}$
- Subscripts/superscripts: $a_i^2$
- Sets: $\{0,1\}^n$
- Operators: $\leq, \geq, \in, \subseteq$

Limitations vs full LaTeX:
- No `\text{}` — use separate text calls
- Some spacing differences
- No custom packages

This is fine for our 15-second shorts.
