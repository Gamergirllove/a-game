"""
NPC and Jamie companion sprites for Elements of Love.
Spritesheet rows: 0=down, 1=left, 2=right, 3=up (player), 4-7 same for Jamie.
Frame size: 32x36 (128px wide / 4 cols, 288px tall / 8 rows).
"""
import pygame
import math
from game.settings import (
    TILE_SIZE, WHITE, YELLOW, PINK, TEAL, GRAY, DARK_GRAY,
    FONT_SIZE_TINY
)
from game import asset_loader as al

FRAME_W = 32
FRAME_H = 36
ANIM_SPEED = 0.14
SIZE = (TILE_SIZE, TILE_SIZE)

# Direction row mappings for spritesheet
DIR_DOWN, DIR_LEFT, DIR_RIGHT, DIR_UP = 0, 1, 2, 3

JAMIE_ROW_OFFSET = 4   # Jamie starts at row 4 in the spritesheet


def _make_fallback_npc(color, letter="N"):
    surf = pygame.Surface(SIZE, pygame.SRCALPHA)
    pygame.draw.circle(surf, color, (SIZE[0] // 2, SIZE[1] // 2 - 2), 13)
    pygame.draw.rect(surf, color, pygame.Rect(6, 18, 20, 14), border_radius=4)
    # Letter identifier
    try:
        fnt = pygame.font.SysFont("verdana", 11, bold=True)
        lbl = fnt.render(letter, True, WHITE)
        surf.blit(lbl, (SIZE[0] // 2 - lbl.get_width() // 2,
                        SIZE[1] // 2 - lbl.get_height() // 2 - 2))
    except Exception:
        pass
    return surf


def _load_sprite_row(row, fallback_color, fallback_letter):
    """Load 4 frames from spritesheet row, or build fallback frames."""
    frames = al.load_spritesheet(
        "player/spritesheet.png",
        frame_w=FRAME_W, frame_h=FRAME_H,
        row=row, cols=4
    )
    if frames and any(f is not None for f in frames):
        # Scale to TILE_SIZE
        scaled = []
        for f in frames:
            s = pygame.transform.scale(f, SIZE)
            scaled.append(s)
        return scaled
    # Fallback
    fb = _make_fallback_npc(fallback_color, fallback_letter)
    return [fb] * 4


class Jamie(pygame.sprite.Sprite):
    """
    Jamie companion — follows player at a small offset.
    Shows hint bubble during quiz.
    """
    FOLLOW_DIST  = 44     # target distance from player
    FOLLOW_SPEED = 200    # px/sec

    def __init__(self, x, y):
        super().__init__()
        self._load_frames()

        self.direction  = DIR_DOWN
        self.anim_timer = 0.0
        self.anim_frame = 0
        self.moving     = False

        self.pos_x = float(x)
        self.pos_y = float(y)
        self.image = self._get_frame()
        self.rect  = self.image.get_rect(topleft=(x, y))
        self.hitbox = self.rect.inflate(-6, -6)

        self.hint_text  = ""
        self.hint_timer = 0.0

    def _load_frames(self):
        self.frames = {}
        dir_rows = [
            (DIR_DOWN,  JAMIE_ROW_OFFSET + 0),
            (DIR_LEFT,  JAMIE_ROW_OFFSET + 1),
            (DIR_RIGHT, JAMIE_ROW_OFFSET + 2),
            (DIR_UP,    JAMIE_ROW_OFFSET + 3),
        ]
        for dir_id, row in dir_rows:
            loaded = al.load_spritesheet(
                "player/spritesheet.png",
                frame_w=FRAME_W, frame_h=FRAME_H,
                row=row, cols=4
            )
            if loaded:
                self.frames[dir_id] = [pygame.transform.scale(f, SIZE) for f in loaded]
            else:
                fb = _make_fallback_npc((255, 140, 190), "J")
                self.frames[dir_id] = [fb] * 4

    def _get_frame(self):
        frames = self.frames[self.direction]
        return frames[self.anim_frame % len(frames)]

    def show_hint(self, text, duration=3.0):
        self.hint_text  = text
        self.hint_timer = duration

    def update(self, dt, player, tilemap=None):
        """Follow the player."""
        target_x = float(player.hitbox.centerx) - TILE_SIZE // 2
        target_y = float(player.hitbox.centery) - TILE_SIZE // 2

        dx = target_x - self.pos_x
        dy = target_y - self.pos_y
        dist = math.hypot(dx, dy)

        if dist > self.FOLLOW_DIST:
            speed = self.FOLLOW_SPEED
            if dist > 200:
                speed = self.FOLLOW_SPEED * 2   # catch up fast
            move = min(dist - self.FOLLOW_DIST, speed * dt)
            nx = self.pos_x + (dx / dist) * move
            ny = self.pos_y + (dy / dist) * move

            # Simple tilemap check
            test_rect = pygame.Rect(int(nx), int(ny), SIZE[0] - 6, SIZE[1] - 6)
            can_move = True
            if tilemap and not tilemap.rect_walkable(test_rect):
                can_move = False

            if can_move:
                self.pos_x = nx
                self.pos_y = ny
                self.moving = True

                # Face direction of movement
                if abs(dx) > abs(dy):
                    self.direction = DIR_RIGHT if dx > 0 else DIR_LEFT
                else:
                    self.direction = DIR_DOWN if dy > 0 else DIR_UP
            else:
                self.moving = False
        else:
            self.moving = False

        # Sync rects
        self.rect.topleft = (int(self.pos_x), int(self.pos_y))
        self.hitbox.center = self.rect.center

        # Animation
        if self.moving:
            self.anim_timer += dt
            if self.anim_timer >= ANIM_SPEED:
                self.anim_timer -= ANIM_SPEED
                self.anim_frame += 1
        else:
            self.anim_frame = 0

        self.image = self._get_frame()

        # Hint timer
        if self.hint_timer > 0:
            self.hint_timer -= dt
            if self.hint_timer <= 0:
                self.hint_text = ""

    def draw(self, surface, camera):
        surface.blit(self.image, camera.apply(self.rect))

        # Hint bubble
        if self.hint_text:
            self._draw_hint(surface, camera)

    def _draw_hint(self, surface, camera):
        try:
            fnt = pygame.font.SysFont("verdana", 12)
        except Exception:
            return

        words = self.hint_text.split()
        lines = []
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if fnt.size(test)[0] < 200:
                cur = test
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)

        lh = fnt.get_height() + 2
        bw = max(fnt.size(l)[0] for l in lines) + 12
        bh = len(lines) * lh + 8

        dr = camera.apply(self.rect)
        bx = dr.centerx - bw // 2
        by = dr.top - bh - 8

        # Bubble
        bubble_bg = pygame.Surface((bw, bh), pygame.SRCALPHA)
        bubble_bg.fill((255, 250, 220, 220))
        pygame.draw.rect(bubble_bg, (200, 160, 100), pygame.Rect(0, 0, bw, bh), 1)
        surface.blit(bubble_bg, (bx, by))

        for i, line in enumerate(lines):
            ls = fnt.render(line, True, (50, 30, 10))
            surface.blit(ls, (bx + 6, by + 4 + i * lh))


class NPC(pygame.sprite.Sprite):
    """
    Generic NPC with dialogue.
    npc_type: 'teacher' | 'student' | 'generic'
    """
    COLORS = {
        "teacher": (180, 255, 180),
        "student": (200, 200, 255),
        "generic": (200, 180, 140),
    }
    LETTERS = {
        "teacher": "T",
        "student": "S",
        "generic": "?",
    }

    def __init__(self, x, y, npc_type="generic", dialogue_key=None):
        super().__init__()
        self.npc_type     = npc_type
        self.dialogue_key = dialogue_key
        self.time         = 0.0

        color  = self.COLORS.get(npc_type, (200, 200, 200))
        letter = self.LETTERS.get(npc_type, "?")
        self.image  = _make_fallback_npc(color, letter)
        self.rect   = self.image.get_rect(topleft=(x, y))
        self.hitbox = self.rect.inflate(-4, -4)

        self.interact_radius = TILE_SIZE * 1.5
        self.talking = False

    def update(self, dt, *args):
        self.time += dt
        # Gentle bob
        bob = int(math.sin(self.time * 2.5) * 2)
        self.rect.y = self.rect.y  # no drift, just visual

    def can_interact(self, player_hitbox):
        """Returns True if player is close enough to talk."""
        px = player_hitbox.centerx
        py = player_hitbox.centery
        nx = self.hitbox.centerx
        ny = self.hitbox.centery
        return math.hypot(px - nx, py - ny) < self.interact_radius * 1.5

    def draw(self, surface, camera):
        dr = camera.apply(self.rect)
        # Bob effect
        dr.y += int(math.sin(self.time * 2.5) * 2)
        surface.blit(self.image, dr)

        # "!" indicator if interactable (just always show it near NPCs)
        try:
            fnt = pygame.font.SysFont("verdana", 14, bold=True)
            lbl = fnt.render("!", True, YELLOW)
            surface.blit(lbl, (dr.centerx - lbl.get_width() // 2, dr.top - 18))
        except Exception:
            pass
