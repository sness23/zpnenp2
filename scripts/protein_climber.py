#!/usr/bin/env python3
"""
Protein Climber: A platformer on real protein structures.

You're a tiny molecule climbing a protein mountain.
Each amino acid is a platform. Helices are spiral staircases.
Loops are chaos. Can you reach the C-terminus?

Usage:
    python protein_climber.py                     # default: 1MBN
    python protein_climber.py levels/1MBN.json    # specific level

Controls:
    LEFT/RIGHT or A/D: Move
    SPACE: Jump (hold longer = higher)
    R: Restart
    ESC: Quit
"""

import json
import sys
import math
import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

# ── Constants ──────────────────────────────────────────────────

SCREEN_W = 540   # half of 1080 for performance
SCREEN_H = 960   # half of 1920
SCALE = 12.0     # Angstroms to pixels
FPS = 60

# Physics
GRAVITY = 0.4
JUMP_POWER = -8.0
JUMP_CHARGE_RATE = 0.15
MAX_JUMP_CHARGE = 1.5
MOVE_SPEED = 3.0
FRICTION = 0.85
PLAYER_SIZE = 4

# Colors
BG_COLOR = (10, 10, 20)
BG_GRADIENT_TOP = (5, 5, 30)
BG_GRADIENT_BOT = (15, 10, 10)
PLAYER_COLOR = (0, 255, 200)
PLAYER_GLOW = (0, 200, 255, 80)
TEXT_COLOR = (255, 255, 255)
DIM_TEXT = (100, 100, 120)
CYAN = (0, 212, 255)
GOLD = (255, 215, 0)
RED = (255, 60, 80)
HELIX_LINE = (80, 30, 30)
SHEET_LINE = (80, 80, 30)
LOOP_LINE = (40, 40, 50)


def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


class Platform:
    def __init__(self, data, index):
        self.x = data['x']
        self.y = data['y']
        self.aa = data['amino_acid']
        self.label = data['label']
        self.resid = data['residue_id']
        self.ss = data['ss']
        self.size = data['size']
        self.ptype = data['type']
        self.color = hex_to_rgb(data['color'])
        self.ss_color = hex_to_rgb(data['ss_color'])
        self.bounce = data['bounce']
        self.slip = data['slip']
        self.index = index
        self.visited = False

        # Platform pixel dimensions
        self.pw = max(int(self.size * SCALE * 1.5), 8)
        self.ph = max(int(self.size * SCALE * 0.4), 3)

    def screen_pos(self, camera_y):
        sx = int(self.x * SCALE + SCREEN_W / 2)
        sy = int(SCREEN_H - (self.y * SCALE - camera_y))
        return sx, sy

    def draw(self, surface, camera_y):
        sx, sy = self.screen_pos(camera_y)

        # Skip if off screen
        if sy < -50 or sy > SCREEN_H + 50:
            return

        # Draw backbone line to next platform (if exists)
        # (handled separately)

        # Platform shape depends on type
        rect = pygame.Rect(sx - self.pw // 2, sy - self.ph // 2, self.pw, self.ph)

        if self.ptype == 'ring':
            # Ring amino acids: draw with hole
            pygame.draw.ellipse(surface, self.color, rect)
            inner = pygame.Rect(sx - self.pw // 4, sy - self.ph // 4,
                              self.pw // 2, self.ph // 2)
            pygame.draw.ellipse(surface, BG_COLOR, inner)
        elif self.ptype == 'bounce':
            # Charged: triangle (trampoline)
            points = [(sx - self.pw // 2, sy + self.ph // 2),
                      (sx + self.pw // 2, sy + self.ph // 2),
                      (sx, sy - self.ph)]
            pygame.draw.polygon(surface, self.color, points)
        elif self.ptype == 'glass':
            # Transparent: draw outline only
            pygame.draw.rect(surface, (*self.color, 100), rect, 1)
        else:
            # Standard: filled rectangle
            pygame.draw.rect(surface, self.color, rect)

        # Secondary structure indicator (small dot above)
        ss_dot_color = self.ss_color
        pygame.draw.circle(surface, ss_dot_color, (sx, sy - self.ph // 2 - 4), 2)

        # Amino acid label (on visited platforms)
        if self.visited:
            font = pygame.font.SysFont('monospace', 10)
            label = font.render(self.label, True, (200, 200, 200))
            surface.blit(label, (sx - label.get_width() // 2, sy + self.ph // 2 + 2))

    def collide(self, px, py, pvx, pvy):
        """Check if player at (px, py) moving with velocity (pvx, pvy) lands on this platform."""
        sx = self.x * SCALE + SCREEN_W / 2
        sy_world = self.y * SCALE

        # Player feet position
        feet_y = py + PLAYER_SIZE

        # Platform top
        plat_top = sy_world + self.ph / 2

        # Horizontal check
        dx = abs(px - sx)
        if dx > self.pw / 2 + PLAYER_SIZE:
            return False

        # Vertical check: player falling onto platform from above
        dy = abs(feet_y - plat_top)
        if dy < PLAYER_SIZE + self.ph and pvy >= 0:
            # Check if player is above the platform
            if py < sy_world + self.ph:
                return True

        return False


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.on_ground = False
        self.jump_charge = 0.0
        self.charging = False
        self.highest_y = y
        self.current_platform = None
        self.trail = []

    def update(self, platforms, keys):
        # Horizontal movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx -= MOVE_SPEED * 0.3
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx += MOVE_SPEED * 0.3

        # Jump charging
        if keys[pygame.K_SPACE] and self.on_ground:
            self.charging = True
            self.jump_charge = min(self.jump_charge + JUMP_CHARGE_RATE, MAX_JUMP_CHARGE)
        elif self.charging and self.on_ground:
            # Release jump
            self.vy = JUMP_POWER * self.jump_charge
            self.on_ground = False
            self.charging = False
            self.jump_charge = 0.0

            # Add bounce from platform
            if self.current_platform and self.current_platform.bounce > 0:
                self.vy *= (1 + self.current_platform.bounce * 0.5)

        # Gravity
        if not self.on_ground:
            self.vy += GRAVITY

        # Friction
        self.vx *= FRICTION

        # Apply slip from current platform
        if self.on_ground and self.current_platform:
            slip = self.current_platform.slip
            if slip > 0:
                self.vx *= (1 + slip * 0.1)

        # Move
        self.x += self.vx
        self.y += self.vy

        # Collision with platforms
        self.on_ground = False
        for plat in platforms:
            plat_wx = plat.x * SCALE + SCREEN_W / 2
            plat_wy = plat.y * SCALE

            # Simple AABB collision
            dx = abs(self.x - plat_wx)
            if dx > plat.pw / 2 + PLAYER_SIZE:
                continue

            # Player bottom vs platform top
            player_bottom = self.y + PLAYER_SIZE
            plat_top = plat_wy - plat.ph / 2

            if (self.vy >= 0 and
                player_bottom >= plat_top and
                player_bottom <= plat_top + PLAYER_SIZE + self.vy + 2):
                self.y = plat_top - PLAYER_SIZE
                self.vy = 0
                self.on_ground = True
                self.current_platform = plat
                plat.visited = True
                break

        # Track highest point
        if self.y < self.highest_y:
            self.highest_y = self.y

        # Trail
        self.trail.append((int(self.x), int(self.y)))
        if len(self.trail) > 30:
            self.trail.pop(0)

    def draw(self, surface, camera_y):
        sx = int(self.x)
        sy = int(SCREEN_H - (self.y - camera_y))

        # Trail
        for i, (tx, ty) in enumerate(self.trail):
            tsy = int(SCREEN_H - (ty - camera_y))
            alpha = int(255 * i / len(self.trail) * 0.3)
            c = (0, 200 + alpha // 4, 200 + alpha // 4)
            pygame.draw.circle(surface, c, (int(tx), tsy), max(1, PLAYER_SIZE * i // len(self.trail)))

        # Jump charge indicator
        if self.charging:
            charge_h = int(self.jump_charge / MAX_JUMP_CHARGE * 20)
            pygame.draw.rect(surface, GOLD, (sx - 2, sy - PLAYER_SIZE - charge_h - 4, 4, charge_h))

        # Player
        pygame.draw.circle(surface, PLAYER_COLOR, (sx, sy), PLAYER_SIZE)
        # Glow
        glow_surf = pygame.Surface((PLAYER_SIZE * 6, PLAYER_SIZE * 6), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (0, 200, 255, 40),
                         (PLAYER_SIZE * 3, PLAYER_SIZE * 3), PLAYER_SIZE * 3)
        surface.blit(glow_surf, (sx - PLAYER_SIZE * 3, sy - PLAYER_SIZE * 3))


class Game:
    def __init__(self, level_path):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.display.set_caption('Protein Climber')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('monospace', 14)
        self.font_big = pygame.font.SysFont('monospace', 24, bold=True)
        self.font_small = pygame.font.SysFont('monospace', 10)

        # Load level
        with open(level_path) as f:
            self.level = json.load(f)

        self.platforms = [Platform(p, i) for i, p in enumerate(self.level['platforms'])]
        self.protein_id = self.level['protein_id']

        # Spawn player at first platform
        spawn = self.platforms[0]
        spawn_x = spawn.x * SCALE + SCREEN_W / 2
        spawn_y = spawn.y * SCALE - 10
        self.player = Player(spawn_x, spawn_y)

        self.camera_y = spawn_y - SCREEN_H * 0.7
        self.max_height = 0
        self.visited_count = 0
        self.running = True
        self.game_over = False
        self.summit = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self.restart()

    def restart(self):
        spawn = self.platforms[0]
        spawn_x = spawn.x * SCALE + SCREEN_W / 2
        spawn_y = spawn.y * SCALE - 10
        self.player = Player(spawn_x, spawn_y)
        self.camera_y = spawn_y - SCREEN_H * 0.7
        self.max_height = 0
        self.visited_count = 0
        self.game_over = False
        self.summit = False
        for p in self.platforms:
            p.visited = False

    def update(self):
        if self.game_over or self.summit:
            return

        keys = pygame.key.get_pressed()
        self.player.update(self.platforms, keys)

        # Camera follows player (smooth)
        target_cam = self.player.y - SCREEN_H * 0.65
        self.camera_y += (target_cam - self.camera_y) * 0.1

        # Track height (convert Y to height in Angstroms, inverted because lower Y = higher)
        current_height = -self.player.y / SCALE
        start_height = -self.platforms[0].y
        height_gained = current_height - start_height
        if height_gained > self.max_height:
            self.max_height = height_gained

        # Count visited
        self.visited_count = sum(1 for p in self.platforms if p.visited)

        # Check if fell too far below start
        start_y = self.platforms[0].y * SCALE
        if self.player.y > start_y + SCREEN_H:
            self.game_over = True

        # Check summit (reached last platform)
        if self.platforms[-1].visited:
            self.summit = True

    def draw_backbone(self):
        """Draw lines connecting sequential residues (the backbone)."""
        for i in range(len(self.platforms) - 1):
            p1 = self.platforms[i]
            p2 = self.platforms[i + 1]
            sx1, sy1 = p1.screen_pos(self.camera_y)
            sx2, sy2 = p2.screen_pos(self.camera_y)

            # Skip if both off screen
            if (sy1 < -100 and sy2 < -100) or (sy1 > SCREEN_H + 100 and sy2 > SCREEN_H + 100):
                continue

            # Color by secondary structure
            if p1.ss == 'H':
                color = HELIX_LINE
            elif p1.ss == 'E':
                color = SHEET_LINE
            else:
                color = LOOP_LINE

            pygame.draw.line(self.screen, color, (sx1, sy1), (sx2, sy2), 1)

    def draw_shortcuts(self):
        """Draw shortcut connections (spatially close, sequentially distant)."""
        for sc in self.level.get('shortcuts', [])[:20]:  # limit for performance
            p1 = self.platforms[sc['from_idx']]
            p2 = self.platforms[sc['to_idx']]

            if not (p1.visited or p2.visited):
                continue

            sx1, sy1 = p1.screen_pos(self.camera_y)
            sx2, sy2 = p2.screen_pos(self.camera_y)

            if (sy1 < -100 and sy2 < -100) or (sy1 > SCREEN_H + 100 and sy2 > SCREEN_H + 100):
                continue

            pygame.draw.line(self.screen, (40, 40, 80), (sx1, sy1), (sx2, sy2), 1)

    def draw_hud(self):
        """Draw heads-up display."""
        # Height
        height_text = f"HEIGHT: {self.max_height:.1f} A"
        self.screen.blit(self.font.render(height_text, True, CYAN), (10, 10))

        # Residues visited
        visit_text = f"RESIDUES: {self.visited_count}/{len(self.platforms)}"
        self.screen.blit(self.font.render(visit_text, True, TEXT_COLOR), (10, 28))

        # Current platform info
        if self.player.current_platform:
            p = self.player.current_platform
            aa_text = f"{p.label} ({p.aa}) #{p.resid}"
            ss_name = {'H': 'HELIX', 'E': 'SHEET', '-': 'LOOP', 'T': 'TURN',
                      'S': 'BEND', 'G': 'HELIX', 'I': 'HELIX', 'B': 'SHEET'}
            ss_text = ss_name.get(p.ss, 'COIL')
            info = f"{aa_text}  [{ss_text}]  {p.ptype}"
            color = p.color
            self.screen.blit(self.font.render(info, True, color), (10, 46))

        # Protein name
        self.screen.blit(self.font.render(f"PROTEIN: {self.protein_id}", True, DIM_TEXT),
                        (10, SCREEN_H - 20))

        # Controls hint
        self.screen.blit(self.font_small.render("ARROWS/WASD: move  SPACE: jump  R: restart", True, DIM_TEXT),
                        (10, SCREEN_H - 38))

        # Jump charge bar
        if self.player.charging:
            bar_w = int(self.player.jump_charge / MAX_JUMP_CHARGE * 100)
            pygame.draw.rect(self.screen, (50, 50, 50), (SCREEN_W // 2 - 52, SCREEN_H - 30, 104, 12))
            pygame.draw.rect(self.screen, GOLD, (SCREEN_W // 2 - 50, SCREEN_H - 28, bar_w, 8))

        # Game over / summit
        if self.game_over:
            text = self.font_big.render("FELL!", True, RED)
            self.screen.blit(text, (SCREEN_W // 2 - text.get_width() // 2, SCREEN_H // 2 - 20))
            text2 = self.font.render("Press R to restart", True, TEXT_COLOR)
            self.screen.blit(text2, (SCREEN_W // 2 - text2.get_width() // 2, SCREEN_H // 2 + 15))

        if self.summit:
            text = self.font_big.render("SUMMIT!", True, GOLD)
            self.screen.blit(text, (SCREEN_W // 2 - text.get_width() // 2, SCREEN_H // 2 - 20))
            text2 = self.font.render(f"Visited {self.visited_count}/{len(self.platforms)} residues", True, TEXT_COLOR)
            self.screen.blit(text2, (SCREEN_W // 2 - text2.get_width() // 2, SCREEN_H // 2 + 15))

    def draw(self):
        # Background gradient
        for y in range(SCREEN_H):
            t = y / SCREEN_H
            r = int(BG_GRADIENT_TOP[0] * (1 - t) + BG_GRADIENT_BOT[0] * t)
            g = int(BG_GRADIENT_TOP[1] * (1 - t) + BG_GRADIENT_BOT[1] * t)
            b = int(BG_GRADIENT_TOP[2] * (1 - t) + BG_GRADIENT_BOT[2] * t)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (SCREEN_W, y))

        # Backbone lines
        self.draw_backbone()
        self.draw_shortcuts()

        # Platforms
        for plat in self.platforms:
            plat.draw(self.screen, self.camera_y)

        # Player
        self.player.draw(self.screen, self.camera_y)

        # HUD
        self.draw_hud()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == '__main__':
    level_path = sys.argv[1] if len(sys.argv) > 1 else 'levels/1MBN.json'

    # Change to script's parent directory
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    if not os.path.exists(level_path):
        print(f"Level not found: {level_path}")
        print("Run: python scripts/pdb_to_level.py assets/1MBN.pdb --output levels/1MBN.json")
        sys.exit(1)

    game = Game(level_path)
    game.run()
