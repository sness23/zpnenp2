# Visual Style Guide

## Color Palette

```
BACKGROUND:     #0a0a0f  (near black, slight blue)
TEXT_PRIMARY:    #ffffff  (white)
TEXT_SECONDARY:  #888888  (grey, captions)
ACCENT_CYAN:    #00d4ff  (variables, highlights)
ACCENT_GOLD:    #ffd700  (results, key equations)
ACCENT_RED:     #ff3366  (warnings, barriers)
ACCENT_GREEN:   #00ff88  (proofs complete, success)
DIVIDER_GLOW:   #00d4ff  (border between panels, subtle)
```

## Layout (1080×1920 vertical)

```
┌─────────────────────────────┐  ↑
│         20px padding         │  │
│  ┌───────────────────────┐  │  │
│  │                       │  │  │
│  │    MATH PANEL         │  │  930px
│  │    (equations +       │  │  │
│  │     captions)         │  │  │
│  │                       │  │  │
│  └───────────────────────┘  │  ↓
│  ════════ divider ═════════  │  ← 2px cyan glow
│  ┌───────────────────────┐  │  ↑
│  │                       │  │  │
│  │    GAME PANEL         │  │  930px
│  │    (Atomica gameplay  │  │  │
│  │     or placeholder)   │  │  │
│  │                       │  │  │
│  └───────────────────────┘  │  ↓
│  ┌───────────────────────┐  │
│  │  EP.01 │ doi.bio      │  │  40px footer
│  └───────────────────────┘  │
└─────────────────────────────┘
        1080px wide
```

## Typography

```
EQUATION:     matplotlib mathtext, 72pt, white
TITLE:        Inter Bold, 48pt, white
CAPTION:      Inter SemiBold, 32pt, #888888
EPISODE TAG:  JetBrains Mono, 24pt, cyan
WATERMARK:    Inter Light, 20pt, white @ 50% opacity
```

## Animation Timing (15-second short)

```
0.0s  - Title card fade in (0.3s)
0.5s  - Slide 1 equation appears (typewriter, 0.5s)
1.0s  - Slide 1 caption fades in
5.0s  - Slide 1 fades out (0.3s)
5.3s  - Slide 2 equation appears
5.8s  - Slide 2 caption fades in
10.0s - Slide 2 fades out
10.3s - Slide 3 equation appears (GOLD for conclusion)
10.8s - Slide 3 caption fades in
14.5s - Everything fades to black
15.0s - End
```

## Game Panel Styles

```
OPTION A: Actual Atomica gameplay capture
  - Protein surface, 3D rendering
  - Player character visible
  - Score HUD in top-left

OPTION B: Animated protein visualization
  - Mol* or py3Dmol rotating structure
  - Colored by secondary structure
  - Slow rotation during equations

OPTION C: Abstract math animation
  - Dots representing set elements
  - Sumset growing animation
  - Lattice points appearing
  - Can be generated programmatically

OPTION D: Solid color placeholder
  - Dark gradient matching top panel
  - "ATOMICA" logo centered
  - Use for initial production, swap later
```
