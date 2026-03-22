#!/usr/bin/env python3
"""
Render math slides as PNG images for video compositing.

Usage:
    python render_slides.py --episode 1 --short 1
    python render_slides.py --all
    python render_slides.py --equation "E = mc^2" --output test.png
"""

import os
import json
import argparse
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams

# Style
BG_COLOR = '#0a0a0f'
TEXT_COLOR = '#ffffff'
CAPTION_COLOR = '#888888'
ACCENT_CYAN = '#00d4ff'
ACCENT_GOLD = '#ffd700'
WIDTH = 1080
HEIGHT = 930  # top half of 1920

# Configure matplotlib
rcParams['mathtext.fontset'] = 'cm'  # Computer Modern
rcParams['font.family'] = 'sans-serif'
rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']

BASE_DIR = Path(__file__).parent.parent
RENDERS_DIR = BASE_DIR / 'renders'


# ── All episode scripts ──────────────────────────────────────────────

EPISODES = {
    (1, 1): {
        "title": "What IS Subset Sum?",
        "slides": [
            {"eq": r"$S = \{a_1, a_2, \ldots, a_n\} \subset \mathbb{Z}$",
             "cap": "You have n integers..."},
            {"eq": r"$\exists\, I \subseteq \{1,\ldots,n\} : \sum_{i \in I} a_i = t$",
             "cap": "Can you pick some that add to t?"},
            {"eq": r"$2^n$ possible subsets",
             "cap": "NP-COMPLETE", "gold": True},
        ],
        "voiceover": "You have n numbers. Can you pick a subset that adds up to exactly t? Sounds simple. But there are 2-to-the-n possible subsets to check. This problem is NP-complete. Nobody knows a fast algorithm.",
    },
    (1, 2): {
        "title": "Meet in the Middle",
        "slides": [
            {"eq": r"$S = S_1 \cup S_2,\quad |S_1| = |S_2| = n/2$",
             "cap": "Split the set in half"},
            {"eq": r"$\forall\, \sigma \in \Sigma(S_2):\; \mathrm{check}\; t - \sigma \in \Sigma(S_1)$",
             "cap": "Hash one side, search the other"},
            {"eq": r"$O(2^{n/2})$ instead of $O(2^n)$",
             "cap": "Square root speedup!", "gold": True},
        ],
        "voiceover": "Split your numbers into two halves. Compute all subset sums of one half, store them in a hash table. For each sum from the other half, check if the complement exists. 2-to-the-n-over-2 instead of 2-to-the-n.",
    },
    (1, 3): {
        "title": "Three Barriers to P≠NP",
        "slides": [
            {"eq": r"$\exists\, A:\; P^A = NP^A$",
             "cap": "RELATIVIZATION (Baker-Gill-Solovay 1975)", "color": "#ff3366"},
            {"eq": r"$\mathrm{OWF} \Longrightarrow \mathrm{no\ natural\ proof}$",
             "cap": "NATURAL PROOFS (Razborov-Rudich 1997)", "color": "#ff3366"},
            {"eq": r"$\mathrm{Algebrization\ barrier}$",
             "cap": "ALGEBRIZATION (Aaronson-Wigderson 2009)", "color": "#ff3366"},
        ],
        "voiceover": "Three barriers block every known approach to proving P not equal NP. Relativization: oracles can go either way. Natural proofs: generic methods can't work. Algebrization: algebraic tricks aren't enough. Any proof must dodge all three.",
    },
    (2, 1): {
        "title": "Sumsets Always Grow",
        "slides": [
            {"eq": r"$A + B = \{a + b : a \in A,\, b \in B\}$",
             "cap": "Add every pair"},
            {"eq": r"$|A + B| \geq |A| + |B| - 1$",
             "cap": "Cauchy-Davenport theorem"},
            {"eq": r"$|A| > p/2 \;\Longrightarrow\; A + A = \mathbb{Z}/p\mathbb{Z}$",
             "cap": "Past half? Everything reachable.", "gold": True},
        ],
        "voiceover": "When you add two sets in Z mod p, the sumset is always bigger. At least A plus B minus 1 elements. And once a set is bigger than half the prime? The sumset is everything. No hiding.",
    },
    (2, 2): {
        "title": "Freiman's Theorem",
        "slides": [
            {"eq": r"$|A + A| \leq K|A|$",
             "cap": "If the sumset is small..."},
            {"eq": r"$A \subseteq P(a_0;\, v_1, \ldots, v_d;\, L_1, \ldots, L_d)$",
             "cap": "...A lives in an arithmetic progression"},
            {"eq": r"$\mathrm{Small\ doubling} = \mathrm{hidden\ structure}$",
             "cap": "STRUCTURE DETECTED", "gold": True},
        ],
        "voiceover": "If adding a set to itself doesn't make it much bigger, that's suspicious. Freiman's theorem says the set must be trapped inside a generalized arithmetic progression. Small doubling means hidden structure.",
    },
    (2, 3): {
        "title": "Sum-Product: Can't Hide",
        "slides": [
            {"eq": r"$\max(|A+A|,\, |A \cdot A|) \geq c\,|A|^{1+\varepsilon}$",
             "cap": "Erdos-Szemeredi 1983"},
            {"eq": r"$\mathrm{Small\ sums} \Longrightarrow \mathrm{large\ products}$",
             "cap": "Can't have both small"},
            {"eq": r"$\mathrm{The\ adversary\ is\ TRAPPED}$",
             "cap": "No escape from structure", "gold": True},
        ],
        "voiceover": "Erdos and Szemeredi proved something stunning. Either the sumset grows, or the product set grows. You cannot have both stay small. The adversary constructing hard instances is trapped.",
    },
    (3, 1): {
        "title": "EGZ: 2n-1 Always Works",
        "slides": [
            {"eq": r"$|S| = 2n - 1,\quad S \subset \mathbb{Z}$",
             "cap": "Take 2n-1 integers..."},
            {"eq": r"$\exists\, T \subseteq S,\; |T| = n:\; \sum_{t \in T} t \equiv 0\ (\mathrm{mod}\ n)$",
             "cap": "n of them MUST sum to 0 mod n"},
            {"eq": r"$\mathrm{EGZ\ Theorem\ (1961)}$",
             "cap": "Guaranteed. No exceptions.", "gold": True},
        ],
        "voiceover": "Among any 2n minus 1 integers, you can always find n that sum to zero mod n. Always. This is the Erdos-Ginzburg-Ziv theorem. The backbone of zero-sum theory.",
    },
    (3, 2): {
        "title": "The Generating Function",
        "slides": [
            {"eq": r"$F_A(x) = \prod_{i=1}^{n} (1 + x^{a_i})$",
             "cap": "One polynomial encodes everything"},
            {"eq": r"$[x^t]\, F_A(x) = \#\,\mathrm{solutions}$",
             "cap": "Coefficient = solution count"},
            {"eq": r"$\mathrm{Polynomial\ mult} = \mathrm{DP}$",
             "cap": "Algebra solves combinatorics", "gold": True},
        ],
        "voiceover": "This single polynomial encodes every subset sum. Each factor: include or don't. The coefficient of x to the t counts exactly how many subsets hit the target. Polynomial multiplication IS dynamic programming.",
    },
    (4, 1): {
        "title": "Davenport Constant = n",
        "slides": [
            {"eq": r"$D(\mathbb{Z}/n\mathbb{Z}) = n$",
             "cap": "n elements guarantee a zero-sum"},
            {"eq": r"$\sigma_1, \sigma_2, \ldots, \sigma_n \in \mathbb{Z}/n\mathbb{Z}$",
             "cap": "Pigeonhole on prefix sums"},
            {"eq": r"$\sigma_j = \sigma_i \;\Longrightarrow\; \sum_{k=i+1}^{j} a_k = 0$",
             "cap": "Collision = zero-sum!", "gold": True},
        ],
        "voiceover": "In Z mod n, any n elements must contain a nonempty zero-sum subset. Why? Prefix sums. There are n of them, only n values. Pigeonhole: two collide. Their difference is zero-sum.",
    },
    (4, 2): {
        "title": "Inverse Davenport",
        "slides": [
            {"eq": r"$|S| = n - 1,\quad \mathrm{zero\!-\!sum\ free}$",
             "cap": "What does a MAXIMAL zero-sum free set look like?"},
            {"eq": r"$S = (g, g, g, \ldots, g),\quad \gcd(g, n) = 1$",
             "cap": "All copies of one generator!"},
            {"eq": r"$\mathrm{Maximally\ RIGID}$",
             "cap": "The hardest instance is maximally ordered", "gold": True},
        ],
        "voiceover": "The inverse Davenport theorem: a maximal zero-sum free sequence must be all copies of a single generator. Incredibly rigid. The hardest instances aren't random. They're maximally structured.",
    },
    (5, 1): {
        "title": "Subset Sum IS a Lattice Problem",
        "slides": [
            {"eq": r"$\mathcal{L} = \mathbb{Z}\mathbf{b}_1 + \cdots + \mathbb{Z}\mathbf{b}_n$",
             "cap": "Build a lattice from the instance"},
            {"eq": r"$\mathbf{v} = (x_1, \ldots, x_n, 0),\quad \|\mathbf{v}\| \leq \sqrt{n}$",
             "cap": "Solutions are SHORT vectors"},
            {"eq": r"$\mathrm{SVP} \;\longrightarrow\; \mathrm{Subset\ Sum}$",
             "cap": "Geometry to the rescue?", "gold": True},
        ],
        "voiceover": "Build a lattice from your Subset Sum instance. Every solution becomes a short vector. Finding short vectors is a different problem — and sometimes it's easier. Lattice algorithms crack low-density instances.",
    },
    (5, 2): {
        "title": "LLL Broke Crypto",
        "slides": [
            {"eq": r"$\mathrm{LLL}:\; O(n^5 d \log^3 B)$",
             "cap": "Polynomial time lattice reduction"},
            {"eq": r"$\|\mathbf{b}_1'\| \leq 2^{(n-1)/2}\, \lambda_1(\mathcal{L})$",
             "cap": "Approximately shortest vector"},
            {"eq": r"$\mathrm{Merkle\!-\!Hellman\ BROKEN\ (1984)}$",
             "cap": "First public-key crypto, destroyed", "gold": True},
        ],
        "voiceover": "LLL reduces a lattice basis in polynomial time. Finds a vector within 2-to-the-n-over-2 of the shortest. That's enough to break Merkle-Hellman — the first ever public-key cryptosystem. One algorithm, one broken dream.",
    },
}


def render_slide(eq: str, caption: str, title: str, slide_num: int,
                 total_slides: int, episode: int, short: int,
                 output_path: Path, gold: bool = False, color: str = None):
    """Render a single slide as a PNG."""
    fig, ax = plt.subplots(1, 1, figsize=(1080/100, 930/100), dpi=100)
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Episode tag (top-left)
    ax.text(0.05, 0.92, f'EP.{episode:02d}  SHORT {short}',
            fontsize=16, color=ACCENT_CYAN, fontfamily='monospace',
            transform=ax.transAxes, va='top')

    # Title (top-center)
    ax.text(0.5, 0.92, title.upper(),
            fontsize=20, color=TEXT_COLOR, fontweight='bold',
            transform=ax.transAxes, ha='center', va='top')

    # Main equation (center)
    eq_color = ACCENT_GOLD if gold else (color if color else TEXT_COLOR)
    try:
        ax.text(0.5, 0.52, eq,
                fontsize=36, color=eq_color,
                transform=ax.transAxes, ha='center', va='center',
                math_fontfamily='cm')
    except Exception:
        # Fallback: render as plain text if mathtext fails
        clean = eq.replace('$', '')
        ax.text(0.5, 0.52, clean,
                fontsize=28, color=eq_color,
                transform=ax.transAxes, ha='center', va='center')

    # Caption (below equation)
    ax.text(0.5, 0.25, caption,
            fontsize=18, color=CAPTION_COLOR,
            transform=ax.transAxes, ha='center', va='center',
            style='italic')

    # Slide indicator (bottom-center)
    dots = ''
    for i in range(total_slides):
        dots += '● ' if i == slide_num else '○ '
    ax.text(0.5, 0.08, dots.strip(),
            fontsize=14, color=ACCENT_CYAN,
            transform=ax.transAxes, ha='center')

    # Bottom divider line (cyan glow effect)
    ax.axhline(y=0.02, xmin=0.05, xmax=0.95, color=ACCENT_CYAN,
               linewidth=2, alpha=0.6)

    # Save
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(output_path), dpi=100, bbox_inches='tight',
                pad_inches=0, facecolor=BG_COLOR)
    plt.close(fig)
    print(f'  Rendered: {output_path}')


def render_title_card(title: str, episode: int, short: int, output_path: Path):
    """Render an intro title card."""
    fig, ax = plt.subplots(1, 1, figsize=(1080/100, 930/100), dpi=100)
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Episode number
    ax.text(0.5, 0.7, f'EP.{episode:02d} — SHORT {short}',
            fontsize=20, color=ACCENT_CYAN, fontfamily='monospace',
            transform=ax.transAxes, ha='center', va='center')

    # Title
    ax.text(0.5, 0.5, title.upper(),
            fontsize=32, color=TEXT_COLOR, fontweight='bold',
            transform=ax.transAxes, ha='center', va='center')

    # Series name
    ax.text(0.5, 0.3, 'PROTEIN PROOFS',
            fontsize=16, color=ACCENT_GOLD,
            transform=ax.transAxes, ha='center', va='center')

    # Divider
    ax.axhline(y=0.02, xmin=0.05, xmax=0.95, color=ACCENT_CYAN,
               linewidth=2, alpha=0.6)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(output_path), dpi=100, bbox_inches='tight',
                pad_inches=0, facecolor=BG_COLOR)
    plt.close(fig)
    print(f'  Rendered: {output_path}')


def render_episode(episode: int, short: int):
    """Render all slides for one short."""
    key = (episode, short)
    if key not in EPISODES:
        print(f'No script for episode {episode} short {short}')
        return None

    data = EPISODES[key]
    ep_dir = RENDERS_DIR / f'ep{episode:02d}-s{short}'

    print(f'\n=== Episode {episode}, Short {short}: {data["title"]} ===')

    # Title card
    render_title_card(data['title'], episode, short, ep_dir / 'slide_00.png')

    # Equation slides
    for i, slide in enumerate(data['slides']):
        render_slide(
            eq=slide['eq'],
            caption=slide['cap'],
            title=data['title'],
            slide_num=i,
            total_slides=len(data['slides']),
            episode=episode,
            short=short,
            output_path=ep_dir / f'slide_{i+1:02d}.png',
            gold=slide.get('gold', False),
            color=slide.get('color', None),
        )

    # Save script metadata
    meta = {
        'episode': episode,
        'short': short,
        'title': data['title'],
        'voiceover': data['voiceover'],
        'num_slides': len(data['slides']) + 1,  # +1 for title
        'slide_duration': 15.0 / (len(data['slides']) + 1),
        'total_duration': 15.0,
    }
    meta_path = ep_dir / 'meta.json'
    with open(meta_path, 'w') as f:
        json.dump(meta, f, indent=2)
    print(f'  Metadata: {meta_path}')

    return ep_dir


def render_all():
    """Render all available episodes."""
    for key in sorted(EPISODES.keys()):
        render_episode(key[0], key[1])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Render math slides for shorts')
    parser.add_argument('--episode', '-e', type=int, help='Episode number')
    parser.add_argument('--short', '-s', type=int, help='Short number')
    parser.add_argument('--all', action='store_true', help='Render all episodes')
    args = parser.parse_args()

    if args.all:
        render_all()
    elif args.episode and args.short:
        render_episode(args.episode, args.short)
    else:
        # Default: render everything
        render_all()
