import pygame
import math
from game.settings import TILE_SIZE, COLLECT_SCORE, FRESH_HERB_SCORE
from game import asset_loader as al

SIZE = (TILE_SIZE - 8, TILE_SIZE - 8)
ANIM_SPEED = 0.15


def _make_fallback(ctype):
    surf = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    configs = {
        "flower":  {"color": (255, 100, 180), "shape": "circle"},
        "herb":    {"color": (80,  200,  80),  "shape": "diamond"},
        "fruit":   {"color": (255, 160,  40),  "shape": "circle"},
        "mushroom":{"color": (200,  80, 200),  "shape": "circle"},
    }
    cfg = configs.get(ctype, configs["flower"])
    cx, cy = TILE_SIZE // 2, TILE_SIZE // 2
    if cfg["shape"] == "circle":
        pygame.draw.circle(surf, cfg["color"], (cx, cy), 10)
        pygame.draw.circle(surf, (255, 255, 255), (cx - 3, cy - 3), 3)
    else:
        pts = [(cx, cy - 11), (cx + 11, cy), (cx, cy + 11), (cx - 11, cy)]
        pygame.draw.polygon(surf, cfg["color"], pts)
    return surf


class Collectible(pygame.sprite.Sprite):
    """
    A collectible item (flower, herb, fruit, mushroom).
    Bobs up and down gently.
    """
    CONFIGS = {
        "flower":   {"score": COLLECT_SCORE,      "image": "items/flower.png"},
        "herb":     {"score": FRESH_HERB_SCORE,   "image": "items/herb.png"},
        "fruit":    {"score": COLLECT_SCORE * 2,  "image": "items/fruit.png"},
        "mushroom": {"score": COLLECT_SCORE,      "image": "items/mushroom.png"},
    }

    def __init__(self, x, y, item_type="flower"):
        super().__init__()
        cfg = self.CONFIGS.get(item_type, self.CONFIGS["flower"])
        self.item_type = item_type
        self.score_value = cfg["score"]

        img = al.load_image(cfg["image"], size=(TILE_SIZE, TILE_SIZE),
                            fallback_color=(200, 200, 200))
        # Check if we got a fallback (solid color)
        if img:
            self.image = img
        else:
            self.image = _make_fallback(item_type)

        self.base_image = self.image.copy()
        self.rect = self.image.get_rect(center=(x + TILE_SIZE // 2, y + TILE_SIZE // 2))
        self.base_y = float(self.rect.y)
        self.time = 0.0
        self.collected = False

    def update(self, dt, *args):
        self.time += dt
        # Bob animation
        offset = math.sin(self.time * 3.0) * 4
        self.rect.y = int(self.base_y + offset)

    def collect(self):
        self.collected = True
        self.kill()
        return self.score_value

    def draw(self, surface, camera):
        surface.blit(self.image, camera.apply(self.rect))


class ExitPortal(pygame.sprite.Sprite):
    """The level exit — only active when all required collectibles gathered."""

    def __init__(self, x, y):
        super().__init__()
        self.locked = True
        self.time = 0.0

        self.locked_surf   = al.load_image("items/portal_locked.png",
                                           size=(TILE_SIZE, TILE_SIZE),
                                           fallback_color=(120, 60, 160))
        self.unlocked_surf = al.load_image("items/portal_open.png",
                                           size=(TILE_SIZE, TILE_SIZE),
                                           fallback_color=(200, 100, 255))
        self.image = self.locked_surf
        self.rect  = self.image.get_rect(topleft=(x, y))

    def unlock(self):
        self.locked = False

    def update(self, dt, *args):
        self.time += dt
        if not self.locked:
            # Pulse glow using alpha
            alpha = int(180 + 75 * math.sin(self.time * 4))
            self.image = self.unlocked_surf.copy()
            self.image.set_alpha(alpha)

    def draw(self, surface, camera):
        surface.blit(self.image, camera.apply(self.rect))
