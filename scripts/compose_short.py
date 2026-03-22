#!/usr/bin/env python3
"""
Compose a complete vertical short from rendered slides + audio.

Creates a 1080x1920 vertical video:
  - Top half: math slides with transitions
  - Bottom half: placeholder (dark gradient with logo) or gameplay
  - Audio: voiceover

Usage:
    python compose_short.py --episode 1 --short 1
    python compose_short.py --all
    python compose_short.py --episode 1 --short 1 --gameplay captures/gameplay.mp4
"""

import os
import json
import subprocess
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).parent.parent
RENDERS_DIR = BASE_DIR / 'renders'
AUDIO_DIR = BASE_DIR / 'audio'
OUTPUT_DIR = BASE_DIR / 'output'
CAPTURES_DIR = BASE_DIR / 'captures'

# Video settings
WIDTH = 1080
HEIGHT = 1920
FPS = 30
DURATION = 15.0


def create_bottom_panel(output_path: Path, title: str = "PROTEIN PROOFS"):
    """Create the bottom panel (placeholder until Atomica gameplay is ready)."""
    img = Image.new('RGB', (WIDTH, HEIGHT // 2), color=(10, 10, 20))
    draw = ImageDraw.Draw(img)

    # Gradient background
    for y in range(HEIGHT // 2):
        r = int(10 + (y / (HEIGHT // 2)) * 15)
        g = int(10 + (y / (HEIGHT // 2)) * 10)
        b = int(20 + (y / (HEIGHT // 2)) * 25)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # "ATOMICA" text
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
        font_tiny = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except (OSError, IOError):
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
        font_tiny = ImageFont.load_default()

    # Center text
    draw.text((WIDTH // 2, HEIGHT // 4 - 60), "ATOMICA",
              fill=(0, 212, 255), font=font_large, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT // 4 + 20), "Protein Platformer",
              fill=(136, 136, 136), font=font_small, anchor="mm")
    draw.text((WIDTH // 2, HEIGHT // 4 + 60), "gameplay coming soon",
              fill=(80, 80, 80), font=font_tiny, anchor="mm")

    # Decorative elements — simple protein backbone dots
    import random
    random.seed(42)
    for i in range(30):
        x = random.randint(50, WIDTH - 50)
        y = random.randint(HEIGHT // 4 + 100, HEIGHT // 2 - 50)
        r = random.randint(3, 8)
        alpha = random.randint(30, 80)
        color = (0, 212, 255, alpha) if i % 3 == 0 else (255, 215, 0, alpha)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=color[:3])
        if i > 0:
            px = random.randint(50, WIDTH - 50)
            py = random.randint(HEIGHT // 4 + 100, HEIGHT // 2 - 50)
            draw.line([(px, py), (x, y)], fill=(40, 40, 60), width=1)

    # doi.bio watermark
    draw.text((WIDTH - 20, HEIGHT // 2 - 20), "doi.bio",
              fill=(255, 255, 255, 128), font=font_tiny, anchor="rb")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output_path))
    return output_path


def compose_video(episode: int, short: int, gameplay_path: str = None):
    """Compose the final vertical short."""
    ep_dir = RENDERS_DIR / f'ep{episode:02d}-s{short}'
    meta_path = ep_dir / 'meta.json'

    if not meta_path.exists():
        print(f'No metadata for ep{episode:02d}-s{short}. Run render_slides.py first.')
        return None

    with open(meta_path) as f:
        meta = json.load(f)

    num_slides = meta['num_slides']
    slide_duration = DURATION / num_slides

    print(f'\n=== Composing: {meta["title"]} ===')

    # Create bottom panel
    bottom_path = ep_dir / 'bottom_panel.png'
    create_bottom_panel(bottom_path, meta['title'])

    # Build FFmpeg filter for slideshow with crossfade
    # First, create a concat file for the slides
    concat_path = ep_dir / 'slides.txt'
    with open(concat_path, 'w') as f:
        for i in range(num_slides):
            slide_path = ep_dir / f'slide_{i:02d}.png'
            if slide_path.exists():
                f.write(f"file '{slide_path}'\n")
                f.write(f"duration {slide_duration}\n")
        # Repeat last slide (ffmpeg concat demuxer quirk)
        last_slide = ep_dir / f'slide_{num_slides-1:02d}.png'
        if last_slide.exists():
            f.write(f"file '{last_slide}'\n")

    # Check for audio
    audio_path = AUDIO_DIR / f'ep{episode:02d}-s{short}.wav'
    has_audio = audio_path.exists()

    # Output path
    output_path = OUTPUT_DIR / f'ep{episode:02d}-s{short}.mp4'
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Build FFmpeg command
    cmd = ['ffmpeg', '-y']

    # Input: slideshow
    cmd.extend(['-f', 'concat', '-safe', '0', '-i', str(concat_path)])

    # Input: bottom panel (static image)
    cmd.extend(['-loop', '1', '-t', str(DURATION), '-i', str(bottom_path)])

    # Input: audio (if available)
    if has_audio:
        cmd.extend(['-i', str(audio_path)])

    # Filter: stack top and bottom, add fade transitions
    filter_complex = (
        f'[0:v]scale={WIDTH}:{HEIGHT//2},setsar=1[top];'
        f'[1:v]scale={WIDTH}:{HEIGHT//2},setsar=1[bot];'
        f'[top][bot]vstack=inputs=2[v]'
    )

    cmd.extend(['-filter_complex', filter_complex])
    cmd.extend(['-map', '[v]'])

    if has_audio:
        cmd.extend(['-map', '2:a', '-shortest'])

    cmd.extend([
        '-c:v', 'libx264',
        '-preset', 'fast',
        '-crf', '18',
        '-pix_fmt', 'yuv420p',
        '-r', str(FPS),
        '-t', str(DURATION),
    ])

    if has_audio:
        cmd.extend(['-c:a', 'aac', '-b:a', '128k'])

    cmd.append(str(output_path))

    print(f'  Running FFmpeg...')
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode == 0:
        size_mb = output_path.stat().st_size / (1024 * 1024)
        print(f'  Output: {output_path} ({size_mb:.1f} MB)')
        return output_path
    else:
        print(f'  FFmpeg error: {result.stderr[-500:]}')
        return None


def compose_all():
    """Compose all available episodes."""
    for ep_dir in sorted(RENDERS_DIR.iterdir()):
        if ep_dir.is_dir() and ep_dir.name.startswith('ep'):
            parts = ep_dir.name.replace('ep', '').split('-s')
            if len(parts) == 2:
                episode, short = int(parts[0]), int(parts[1])
                compose_video(episode, short)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Compose vertical short videos')
    parser.add_argument('--episode', '-e', type=int)
    parser.add_argument('--short', '-s', type=int)
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--gameplay', '-g', type=str, help='Path to gameplay video')
    args = parser.parse_args()

    if args.all:
        compose_all()
    elif args.episode and args.short:
        compose_video(args.episode, args.short, args.gameplay)
    else:
        compose_all()
