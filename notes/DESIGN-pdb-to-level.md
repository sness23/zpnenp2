# PDB → Platformer Level: Technical Design

## Overview

Convert any protein structure from the PDB into a playable climbing level.

```
INPUT:  1MBN.pdb (or any PDB ID)
OUTPUT: A platformer level with:
        - Platforms at each amino acid position
        - Platform properties based on amino acid type
        - Secondary structure zones (helix/sheet/loop)
        - Binding pockets marked as checkpoints/goals
        - Ribbon rendering as visual background
```

## Step 1: Parse PDB

### Extract Cα Atoms

```python
from Bio.PDB import PDBParser, DSSP
import numpy as np

def parse_protein(pdb_path):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_path)
    model = structure[0]

    residues = []
    for chain in model:
        for residue in chain:
            if residue.get_id()[0] == ' ':  # skip HETATMs
                if 'CA' in residue:
                    ca = residue['CA']
                    residues.append({
                        'chain': chain.get_id(),
                        'resname': residue.get_resname(),
                        'resid': residue.get_id()[1],
                        'pos': ca.get_vector().get_array().tolist(),
                    })
    return residues
```

### Extract Secondary Structure (DSSP)

```python
def get_secondary_structure(pdb_path):
    """Run DSSP to get secondary structure assignment."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('p', pdb_path)
    model = structure[0]
    dssp = DSSP(model, pdb_path, dssp='mkdssp')

    ss_map = {}
    for key in dssp.keys():
        chain, resid = key
        ss = dssp[key][2]  # H=helix, E=sheet, other=loop
        ss_map[(chain, resid[1])] = ss
    return ss_map
```

### DSSP Codes → Platform Categories

```
H = α-helix        → HELIX platform (spiral staircase)
G = 3₁₀-helix      → HELIX platform (tighter spiral)
I = π-helix         → HELIX platform (wider spiral)
E = β-strand        → SHEET platform (flat highway)
B = β-bridge        → SHEET platform (small bridge)
T = turn            → LOOP platform (sharp corner)
S = bend            → LOOP platform (gentle curve)
- = coil/loop       → LOOP platform (unpredictable)
```

## Step 2: Orient Vertically

### PCA Alignment

```python
def orient_vertical(residues):
    """Align the longest axis of the protein with the vertical (Y-up)."""
    coords = np.array([r['pos'] for r in residues])

    # Center at origin
    center = coords.mean(axis=0)
    coords -= center

    # PCA: find principal axes
    cov = np.cov(coords.T)
    eigenvalues, eigenvectors = np.linalg.eigh(cov)

    # Sort by eigenvalue (largest = longest axis)
    order = np.argsort(-eigenvalues)
    eigenvectors = eigenvectors[:, order]

    # Rotate: longest axis → Y (up), second → X, third → Z
    coords_rotated = coords @ eigenvectors

    # Ensure N-terminus is at bottom (Y increases along backbone)
    if coords_rotated[-1, 1] < coords_rotated[0, 1]:
        coords_rotated[:, 1] *= -1  # flip if C-terminus is below N-terminus

    # Update residue positions
    for i, r in enumerate(residues):
        r['pos'] = coords_rotated[i].tolist()

    return residues
```

### Alternative: Sequence-Based Height

Instead of PCA, assign height based on **sequence position**:

```python
def height_by_sequence(residues):
    """Height = cumulative Cα distance along backbone."""
    coords = np.array([r['pos'] for r in residues])
    heights = [0.0]
    for i in range(1, len(coords)):
        d = np.linalg.norm(coords[i] - coords[i-1])
        heights.append(heights[-1] + d)

    # Now map: X, Z from actual position, Y from cumulative height
    for i, r in enumerate(residues):
        r['game_pos'] = {
            'x': r['pos'][0],
            'y': heights[i],
            'z': r['pos'][2],
        }
    return residues
```

This ensures the player always goes UP along the backbone, even when
the 3D structure doubles back on itself.

## Step 3: Generate Platforms

### Platform Properties by Amino Acid

```python
AA_PROPERTIES = {
    # Nonpolar / Hydrophobic
    'GLY': {'size': 0.3, 'type': 'tiny',     'color': '#CCCCCC', 'bounce': 0.0, 'friction': 0.8},
    'ALA': {'size': 0.5, 'type': 'small',    'color': '#999999', 'bounce': 0.0, 'friction': 0.9},
    'VAL': {'size': 0.7, 'type': 'medium',   'color': '#888888', 'bounce': 0.0, 'friction': 0.7},
    'LEU': {'size': 0.8, 'type': 'large',    'color': '#777777', 'bounce': 0.0, 'friction': 0.5},
    'ILE': {'size': 0.8, 'type': 'large',    'color': '#777777', 'bounce': 0.0, 'friction': 0.6},
    'PRO': {'size': 0.6, 'type': 'rigid',    'color': '#FFCC00', 'bounce': 0.0, 'friction': 1.0},
    'PHE': {'size': 0.9, 'type': 'ring',     'color': '#FF6600', 'bounce': 0.1, 'friction': 0.7},
    'TRP': {'size': 1.0, 'type': 'ring',     'color': '#FF3300', 'bounce': 0.1, 'friction': 0.7},
    'MET': {'size': 0.7, 'type': 'bouncy',   'color': '#FFFF00', 'bounce': 0.5, 'friction': 0.8},

    # Polar
    'SER': {'size': 0.5, 'type': 'sticky',   'color': '#00CC66', 'bounce': 0.0, 'friction': 1.5},
    'THR': {'size': 0.6, 'type': 'sticky',   'color': '#00CC66', 'bounce': 0.0, 'friction': 1.5},
    'CYS': {'size': 0.5, 'type': 'bridge',   'color': '#FFD700', 'bounce': 0.0, 'friction': 0.9},
    'TYR': {'size': 0.9, 'type': 'ring',     'color': '#00CC66', 'bounce': 0.1, 'friction': 1.2},
    'ASN': {'size': 0.6, 'type': 'glass',    'color': '#66CCFF', 'bounce': 0.0, 'friction': 0.8},
    'GLN': {'size': 0.7, 'type': 'glass',    'color': '#66CCFF', 'bounce': 0.0, 'friction': 0.8},

    # Positively charged — BOUNCE PADS
    'LYS': {'size': 0.7, 'type': 'bounce',   'color': '#FF0044', 'bounce': 1.0, 'friction': 0.8},
    'ARG': {'size': 0.8, 'type': 'bounce',   'color': '#FF0066', 'bounce': 1.2, 'friction': 0.7},
    'HIS': {'size': 0.6, 'type': 'switch',   'color': '#CC00FF', 'bounce': 0.3, 'friction': 0.8},

    # Negatively charged — MAGNETS
    'ASP': {'size': 0.5, 'type': 'magnet',   'color': '#0044FF', 'bounce': 0.0, 'friction': 1.0},
    'GLU': {'size': 0.6, 'type': 'magnet',   'color': '#0066FF', 'bounce': 0.0, 'friction': 1.0},
}

def get_platform(residue, ss_type):
    """Generate platform data for a single residue."""
    aa = residue['resname']
    props = AA_PROPERTIES.get(aa, AA_PROPERTIES['ALA'])

    return {
        'position': residue.get('game_pos', {
            'x': residue['pos'][0],
            'y': residue['pos'][1],
            'z': residue['pos'][2],
        }),
        'amino_acid': aa,
        'residue_id': residue['resid'],
        'chain': residue['chain'],
        'secondary_structure': ss_type,
        'size': props['size'],
        'platform_type': props['type'],
        'color': props['color'],
        'bounce': props['bounce'],
        'friction': props['friction'],
        'is_checkpoint': ss_type == 'H',  # helices are checkpoints
    }
```

## Step 4: Detect Spatial Neighbors

### Find "Shortcut" Jumps

Residues that are far apart in sequence but close in 3D space:

```python
def find_shortcuts(residues, max_distance=8.0, min_seq_distance=10):
    """Find pairs of residues that are spatially close but sequentially distant."""
    coords = np.array([r['pos'] for r in residues])
    shortcuts = []

    for i in range(len(residues)):
        for j in range(i + min_seq_distance, len(residues)):
            d = np.linalg.norm(coords[i] - coords[j])
            if d < max_distance:
                shortcuts.append({
                    'from': residues[i]['resid'],
                    'to': residues[j]['resid'],
                    'distance': float(d),
                    'seq_distance': j - i,
                })

    return shortcuts
```

### Find Disulfide Bridges

```python
def find_disulfides(residues, max_distance=2.5):
    """Find CYS-CYS pairs forming disulfide bridges."""
    cys_residues = [(i, r) for i, r in enumerate(residues) if r['resname'] == 'CYS']
    bridges = []

    for i, (idx_a, res_a) in enumerate(cys_residues):
        for idx_b, res_b in cys_residues[i+1:]:
            d = np.linalg.norm(
                np.array(res_a['pos']) - np.array(res_b['pos'])
            )
            if d < max_distance:
                bridges.append({
                    'from': res_a['resid'],
                    'to': res_b['resid'],
                    'chains': (res_a['chain'], res_b['chain']),
                    'distance': float(d),
                })

    return bridges
```

## Step 5: Detect Binding Pockets

### Simple Pocket Detection (Concavity)

```python
def find_pockets(residues, probe_radius=1.4):
    """Find concave regions that could be binding pockets."""
    coords = np.array([r['pos'] for r in residues])
    center = coords.mean(axis=0)

    # Simple heuristic: residues further from center than neighbors
    # are on the surface; clusters of inward-pointing residues = pockets
    pockets = []
    for i in range(5, len(residues) - 5):
        local = coords[i-5:i+5]
        local_center = local.mean(axis=0)
        # If local center is further from global center than the residue itself
        # → this residue is in a concavity
        d_residue = np.linalg.norm(coords[i] - center)
        d_local = np.linalg.norm(local_center - center)
        if d_local > d_residue + probe_radius:
            pockets.append(residues[i]['resid'])

    return pockets
```

## Step 6: Export Level

### JSON Level Format

```python
def generate_level(pdb_path, output_path):
    """Full pipeline: PDB → platformer level JSON."""
    residues = parse_protein(pdb_path)
    residues = orient_vertical(residues)
    ss_map = get_secondary_structure(pdb_path)
    shortcuts = find_shortcuts(residues)
    bridges = find_disulfides(residues)
    pockets = find_pockets(residues)

    platforms = []
    for r in residues:
        ss = ss_map.get((r['chain'], r['resid']), '-')
        p = get_platform(r, ss)
        p['is_pocket'] = r['resid'] in pockets
        platforms.append(p)

    level = {
        'protein_id': pdb_path.split('/')[-1].replace('.pdb', ''),
        'num_residues': len(residues),
        'platforms': platforms,
        'shortcuts': shortcuts,
        'disulfide_bridges': bridges,
        'pockets': pockets,
        'spawn': platforms[0]['position'],  # N-terminus
        'goal': platforms[-1]['position'],   # C-terminus
    }

    with open(output_path, 'w') as f:
        json.dump(level, f, indent=2)

    print(f"Level generated: {len(platforms)} platforms, "
          f"{len(shortcuts)} shortcuts, {len(bridges)} bridges, "
          f"{len(pockets)} pocket residues")

    return level
```

### Level JSON Schema

```json
{
  "protein_id": "1MBN",
  "num_residues": 154,
  "platforms": [
    {
      "position": {"x": 12.3, "y": 0.0, "z": -4.5},
      "amino_acid": "VAL",
      "residue_id": 1,
      "chain": "A",
      "secondary_structure": "H",
      "size": 0.7,
      "platform_type": "medium",
      "color": "#888888",
      "bounce": 0.0,
      "friction": 0.7,
      "is_checkpoint": true,
      "is_pocket": false
    }
  ],
  "shortcuts": [
    {"from": 12, "to": 89, "distance": 6.2, "seq_distance": 77}
  ],
  "disulfide_bridges": [
    {"from": 30, "to": 115, "chains": ["A", "A"], "distance": 2.1}
  ],
  "pockets": [45, 46, 47, 48, 64, 65, 67, 89, 93],
  "spawn": {"x": 12.3, "y": 0.0, "z": -4.5},
  "goal": {"x": -5.1, "y": 87.2, "z": 3.4}
}
```

## Step 7: Render Background Ribbon

### Using py3Dmol (for screenshots)

```python
import py3Dmol

def render_ribbon(pdb_path, output_path, width=1080, height=1920):
    """Render protein ribbon as a background image."""
    with open(pdb_path) as f:
        pdb_data = f.read()

    view = py3Dmol.view(width=width, height=height)
    view.addModel(pdb_data, 'pdb')
    view.setStyle({'cartoon': {
        'color': 'spectrum',
        'opacity': 0.6,
    }})
    view.setBackgroundColor('#0a0a0f')
    view.zoomTo()

    # Rotate to match game orientation (longest axis vertical)
    view.rotate(90, 'x')

    # Save as PNG
    view.png(output_path)
```

## Prototype Targets

### Minimum Viable Prototype

```
1. Parse 1MBN.pdb (myoglobin, 154 residues)
2. Orient vertically
3. Place colored circles at each Cα
4. Simple 2D side-view
5. Player = small circle with gravity
6. Arrow keys: left/right movement, spacebar: jump
7. Camera follows player upward
8. Score = height (Y position)
9. Fall below screen = game over

Implement in: Pygame (fastest) or Three.js (web, shareable)
Time to prototype: 1-2 hours
```
