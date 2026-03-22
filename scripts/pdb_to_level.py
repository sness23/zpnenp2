#!/usr/bin/env python3
"""
Convert a PDB protein structure into a platformer level JSON.

Usage:
    python pdb_to_level.py assets/1MBN.pdb
    python pdb_to_level.py assets/1MBN.pdb --output levels/1MBN.json
"""

import json
import argparse
import numpy as np
from pathlib import Path

# Amino acid platform properties
AA_PROPS = {
    # Hydrophobic (grey tones, slippery)
    'GLY': {'size': 0.3, 'type': 'tiny',   'color': '#AAAAAA', 'bounce': 0.0, 'slip': 0.4, 'label': 'G'},
    'ALA': {'size': 0.5, 'type': 'small',  'color': '#999999', 'bounce': 0.0, 'slip': 0.2, 'label': 'A'},
    'VAL': {'size': 0.7, 'type': 'medium', 'color': '#888888', 'bounce': 0.0, 'slip': 0.3, 'label': 'V'},
    'LEU': {'size': 0.8, 'type': 'large',  'color': '#777777', 'bounce': 0.0, 'slip': 0.5, 'label': 'L'},
    'ILE': {'size': 0.8, 'type': 'large',  'color': '#777777', 'bounce': 0.0, 'slip': 0.4, 'label': 'I'},
    'PRO': {'size': 0.6, 'type': 'rigid',  'color': '#CCAA00', 'bounce': 0.0, 'slip': 0.0, 'label': 'P'},
    'PHE': {'size': 0.9, 'type': 'ring',   'color': '#DD6600', 'bounce': 0.1, 'slip': 0.3, 'label': 'F'},
    'TRP': {'size': 1.0, 'type': 'ring',   'color': '#CC3300', 'bounce': 0.1, 'slip': 0.3, 'label': 'W'},
    'MET': {'size': 0.7, 'type': 'bouncy', 'color': '#CCCC00', 'bounce': 0.5, 'slip': 0.2, 'label': 'M'},
    # Polar (green/blue tones, sticky)
    'SER': {'size': 0.5, 'type': 'sticky', 'color': '#00BB66', 'bounce': 0.0, 'slip': -0.3, 'label': 'S'},
    'THR': {'size': 0.6, 'type': 'sticky', 'color': '#00AA55', 'bounce': 0.0, 'slip': -0.3, 'label': 'T'},
    'CYS': {'size': 0.5, 'type': 'bridge', 'color': '#FFD700', 'bounce': 0.0, 'slip': 0.1, 'label': 'C'},
    'TYR': {'size': 0.9, 'type': 'ring',   'color': '#00AA66', 'bounce': 0.1, 'slip': -0.1, 'label': 'Y'},
    'ASN': {'size': 0.6, 'type': 'glass',  'color': '#55BBFF', 'bounce': 0.0, 'slip': 0.1, 'label': 'N'},
    'GLN': {'size': 0.7, 'type': 'glass',  'color': '#55AAFF', 'bounce': 0.0, 'slip': 0.1, 'label': 'Q'},
    # Positive charge (red tones, BOUNCE)
    'LYS': {'size': 0.7, 'type': 'bounce', 'color': '#FF2255', 'bounce': 1.0, 'slip': 0.1, 'label': 'K'},
    'ARG': {'size': 0.8, 'type': 'bounce', 'color': '#FF3366', 'bounce': 1.2, 'slip': 0.1, 'label': 'R'},
    'HIS': {'size': 0.6, 'type': 'switch', 'color': '#BB00FF', 'bounce': 0.3, 'slip': 0.1, 'label': 'H'},
    # Negative charge (blue tones, MAGNET)
    'ASP': {'size': 0.5, 'type': 'magnet', 'color': '#2244FF', 'bounce': 0.0, 'slip': 0.0, 'label': 'D'},
    'GLU': {'size': 0.6, 'type': 'magnet', 'color': '#3366FF', 'bounce': 0.0, 'slip': 0.0, 'label': 'E'},
}

# Secondary structure → color for ribbon
SS_COLORS = {
    'H': '#FF4444',  # helix = red
    'G': '#FF6666',  # 310-helix
    'I': '#FF8888',  # pi-helix
    'E': '#FFCC44',  # sheet = yellow
    'B': '#FFDD66',  # beta-bridge
    'T': '#44DDDD',  # turn = cyan
    'S': '#44BB88',  # bend = teal
    '-': '#888888',  # coil = grey
    ' ': '#888888',
}


def parse_pdb_atoms(pdb_path):
    """Parse Cα atoms directly from PDB file (no BioPython dependency needed)."""
    residues = []
    seen = set()

    with open(pdb_path) as f:
        for line in f:
            if line.startswith('ATOM') and line[12:16].strip() == 'CA':
                chain = line[21]
                resid = int(line[22:26].strip())
                resname = line[17:20].strip()
                x = float(line[30:38])
                y = float(line[38:46])
                z = float(line[46:54])

                key = (chain, resid)
                if key not in seen:
                    seen.add(key)
                    residues.append({
                        'chain': chain,
                        'resname': resname,
                        'resid': resid,
                        'pos': [x, y, z],
                    })

    return residues


def assign_secondary_structure(residues):
    """Simple secondary structure assignment based on Cα geometry.
    Real DSSP is better but this works without external tools."""
    coords = np.array([r['pos'] for r in residues])
    n = len(coords)
    ss = ['-'] * n

    for i in range(1, n - 2):
        # Approximate: check Cα-Cα distance patterns
        # Helix: ~5.5Å between i and i+3
        if i + 3 < n:
            d13 = np.linalg.norm(coords[i] - coords[i+3])
            if 4.5 < d13 < 6.5:
                ss[i] = 'H'
                ss[i+1] = 'H'
                ss[i+2] = 'H'
                ss[i+3] = 'H'

    # Sheet: check for extended conformation (Cα-Cα ~6.5Å between i and i+2)
    for i in range(n - 2):
        if ss[i] != 'H':
            d12 = np.linalg.norm(coords[i] - coords[i+2])
            if 6.0 < d12 < 7.5:
                ss[i] = 'E'
                ss[i+1] = 'E'

    for i, r in enumerate(residues):
        r['ss'] = ss[i]

    return residues


def orient_vertical(residues):
    """Orient protein so longest axis is vertical (Y-up)."""
    coords = np.array([r['pos'] for r in residues])
    center = coords.mean(axis=0)
    coords -= center

    # PCA
    cov = np.cov(coords.T)
    eigenvalues, eigenvectors = np.linalg.eigh(cov)
    order = np.argsort(-eigenvalues)
    eigenvectors = eigenvectors[:, order]
    coords_rotated = coords @ eigenvectors

    # Ensure N-term at bottom
    if coords_rotated[-1, 0] < coords_rotated[0, 0]:
        coords_rotated[:, 0] *= -1

    for i, r in enumerate(residues):
        r['pos'] = coords_rotated[i].tolist()
        # For game: X = horizontal position, Y = height (use principal axis)
        r['game_x'] = float(coords_rotated[i, 1])  # second component = horizontal
        r['game_y'] = float(coords_rotated[i, 0])  # first component = vertical (height)

    return residues


def find_shortcuts(residues, max_dist=8.0, min_seq=10):
    """Find spatially close but sequentially distant residue pairs."""
    coords = np.array([r['pos'] for r in residues])
    shortcuts = []
    for i in range(len(residues)):
        for j in range(i + min_seq, len(residues)):
            d = np.linalg.norm(coords[i] - coords[j])
            if d < max_dist:
                shortcuts.append({
                    'from_idx': i, 'to_idx': j,
                    'from_resid': residues[i]['resid'],
                    'to_resid': residues[j]['resid'],
                    'distance': round(float(d), 1),
                })
    return shortcuts


def generate_level(pdb_path, output_path=None):
    """Full pipeline: PDB → level JSON."""
    pdb_path = Path(pdb_path)
    if output_path is None:
        output_path = pdb_path.with_suffix('.json')
    output_path = Path(output_path)

    print(f'Parsing {pdb_path}...')
    residues = parse_pdb_atoms(str(pdb_path))
    print(f'  {len(residues)} residues')

    residues = assign_secondary_structure(residues)
    residues = orient_vertical(residues)
    shortcuts = find_shortcuts(residues)
    print(f'  {len(shortcuts)} spatial shortcuts')

    # Count secondary structure
    ss_counts = {}
    for r in residues:
        ss_counts[r['ss']] = ss_counts.get(r['ss'], 0) + 1
    print(f'  SS: {ss_counts}')

    # Build platforms
    platforms = []
    for i, r in enumerate(residues):
        aa = r['resname']
        props = AA_PROPS.get(aa, AA_PROPS['ALA'])
        platforms.append({
            'index': i,
            'x': round(r['game_x'], 1),
            'y': round(r['game_y'], 1),
            'residue_id': r['resid'],
            'chain': r['chain'],
            'amino_acid': aa,
            'label': props['label'],
            'ss': r['ss'],
            'size': props['size'],
            'type': props['type'],
            'color': props['color'],
            'ss_color': SS_COLORS.get(r['ss'], '#888888'),
            'bounce': props['bounce'],
            'slip': props['slip'],
        })

    # Compute bounds
    xs = [p['x'] for p in platforms]
    ys = [p['y'] for p in platforms]

    level = {
        'protein_id': pdb_path.stem,
        'num_residues': len(platforms),
        'bounds': {
            'x_min': round(min(xs), 1), 'x_max': round(max(xs), 1),
            'y_min': round(min(ys), 1), 'y_max': round(max(ys), 1),
        },
        'platforms': platforms,
        'shortcuts': shortcuts,
        'spawn': {'x': platforms[0]['x'], 'y': platforms[0]['y']},
        'goal': {'x': platforms[-1]['x'], 'y': platforms[-1]['y']},
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(level, f, indent=2)

    print(f'Level saved: {output_path}')
    print(f'  Height range: {level["bounds"]["y_min"]:.0f} to {level["bounds"]["y_max"]:.0f} Å')
    print(f'  Width range: {level["bounds"]["x_min"]:.0f} to {level["bounds"]["x_max"]:.0f} Å')

    return level


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert PDB to platformer level')
    parser.add_argument('pdb', help='Path to PDB file')
    parser.add_argument('--output', '-o', help='Output JSON path')
    args = parser.parse_args()
    generate_level(args.pdb, args.output)
