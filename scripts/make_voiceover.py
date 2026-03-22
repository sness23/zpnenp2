#!/usr/bin/env python3
"""
Generate voiceover audio for shorts using piper-tts (local, free).

Usage:
    python make_voiceover.py --episode 1 --short 1
    python make_voiceover.py --all
    python make_voiceover.py --text "Hello world" --output test.wav
"""

import os
import json
import subprocess
import argparse
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
RENDERS_DIR = BASE_DIR / 'renders'
AUDIO_DIR = BASE_DIR / 'audio'


def synthesize(text: str, output_path: Path, speed: float = 1.0):
    """Synthesize voiceover using best available TTS."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wav_path = str(output_path)
    if not wav_path.endswith('.wav'):
        wav_path += '.wav'

    # Save text for manual recording option
    txt_path = output_path.with_suffix('.txt')
    with open(txt_path, 'w') as f:
        f.write(text)

    # Try espeak-ng (available on this system)
    for cmd_name in ['espeak-ng', 'espeak']:
        try:
            subprocess.run(
                [cmd_name, '-w', wav_path, '-s', str(int(170 * speed)),
                 '-p', '40', '-v', 'en-us', text],
                check=True, capture_output=True
            )
            print(f'  Audio ({cmd_name}): {wav_path}')
            print(f'  Script: {txt_path}')
            return wav_path
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue

    # Fallback: generate silence
    subprocess.run([
        'ffmpeg', '-y', '-f', 'lavfi', '-i',
        'anullsrc=r=44100:cl=mono', '-t', '15',
        '-q:a', '9', wav_path
    ], check=True, capture_output=True)
    print(f'  Audio (silence): {wav_path}')
    print(f'  Script: {txt_path}')
    return wav_path


def generate_voiceover(episode: int, short: int):
    """Generate voiceover for one short from its meta.json."""
    meta_path = RENDERS_DIR / f'ep{episode:02d}-s{short}' / 'meta.json'

    if not meta_path.exists():
        print(f'No metadata for ep{episode:02d}-s{short}. Run render_slides.py first.')
        return None

    with open(meta_path) as f:
        meta = json.load(f)

    text = meta['voiceover']
    output = AUDIO_DIR / f'ep{episode:02d}-s{short}.wav'

    print(f'\n=== Voiceover: {meta["title"]} ===')
    return synthesize(text, output, speed=1.1)


def generate_all():
    """Generate voiceovers for all rendered episodes."""
    for ep_dir in sorted(RENDERS_DIR.iterdir()):
        if ep_dir.is_dir() and ep_dir.name.startswith('ep'):
            parts = ep_dir.name.replace('ep', '').split('-s')
            if len(parts) == 2:
                episode, short = int(parts[0]), int(parts[1])
                generate_voiceover(episode, short)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate voiceover audio')
    parser.add_argument('--episode', '-e', type=int)
    parser.add_argument('--short', '-s', type=int)
    parser.add_argument('--all', action='store_true')
    parser.add_argument('--text', type=str, help='Custom text to synthesize')
    parser.add_argument('--output', '-o', type=str, default='test.wav')
    args = parser.parse_args()

    if args.text:
        synthesize(args.text, Path(args.output))
    elif args.all:
        generate_all()
    elif args.episode and args.short:
        generate_voiceover(args.episode, args.short)
    else:
        generate_all()
