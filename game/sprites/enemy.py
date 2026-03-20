import pygame
import math
import random
from game.settings import TILE_SIZE, ENEMY_SPEED, ENEMY_PATROL_DIST
from game import asset_loader as al

SIZE = (TILE_SIZE, TILE_SIZE)
ANIM_SPEED = 0.18


def _make_fallback(color):
    surf = pygame.Surface(SIZE, pygame.SRCALPHA)
    pygame.draw.circle(surf, color, (SIZE[0] // 2, SIZE[1] // 2), SIZE[0] // 2 - 2)
    # Eyes
    pygame.draw.circle(surf, (255, 255, 255), (10, 12), 4)
    pygame.draw.circle(surf, (255, 255, 255), (22, 12), 4)
    pygame.draw.circle(surf, (0, 0, 0), (11, 12), 2)
    pygame.draw.circle(surf, (0, 0, 0), (23, 12), 2)
    return surf


class Enemy(pygame.sprite.Sprite):
    """
    Simple patrol enemy. Walks back and forth on a fixed axis.
    type: 'slime' | 'bee' | 'bug'
    """
    CONFIGS = {
        "slime": {"color": (80, 200, 80),  "speed": ENEMY_SPEED,       "hp": 2, "damage": 1, "score": 20},
        "bee":   {"color": (240, 200, 40), "speed": ENEMY_SPEED * 1.5, "hp": 1, "damage": 1, "score": 15},
        "bug":   {"color": (180, 80, 40),  "speed": ENEMY_SPEED * 0.8, "hp": 3, "damage": 1, "score": 30},
    }

    def __init__(self, x, y, enemy_type="slime"):
        super().__init__()
        cfg = self.CONFIGS.get(enemy_type, self.CONFIGS["slime"])
        self.enemy_type = enemy_type
        self.speed = cfg["speed"]
        self.hp = cfg["hp"]
        self.damage = cfg["damage"]
        self.score_value = cfg["score"]

        self.frames = self._load_frames(enemy_type, cfg["color"])
        self.anim_frame = 0
        self.anim_timer = 0.0

        self.image = self.frames[0]
        self.rect = self.image.get_rect(topleft=(x, y))
        self.hitbox = self.rect.inflate(-6, -6)

        # Patrol
        self.origin_x = float(x)
        self.origin_y = float(y)
        self.patrol_dist = ENEMY_PATROL_DIST
        self.dir_x = random.choice([-1, 1])
        self.dir_y = 0
        # Randomly pick patrol axis
        if random.random() < 0.5:
            self.dir_x, self.dir_y = 0, random.choice([-1, 1])

        self.pos_x = float(x)
        self.pos_y = float(y)

        self.alive = True

    def _load_frames(self, etype, color):
        frames = al.load_spritesheet(
            f"enemies/{etype}.png",
            frame_w=TILE_SIZE, frame_h=TILE_SIZE,
            cols=4
        )
        if frames:
            return frames
        # Fallback: two-frame animation
        f1 = _make_fallback(color)
        f2 = _make_fallback(tuple(max(0, c - 30) for c in color))
        return [f1, f2, f1, f2]

    def update(self, dt, tilemap):
        # Patrol movement
        self.pos_x += self.dir_x * self.speed * dt
        self.pos_y += self.dir_y * self.speed * dt

        dist_x = self.pos_x - self.origin_x
        dist_y = self.pos_y - self.origin_y
        dist = math.hypot(dist_x, dist_y)

        if dist >= self.patrol_dist:
            self.dir_x = -self.dir_x
            self.dir_y = -self.dir_y

        new_rect = self.rect.move(
            int(self.pos_x) - self.rect.x,
            int(self.pos_y) - self.rect.y
        )
        if tilemap.rect_walkable(new_rect.inflate(-4, -4)):
            self.rect.topleft = (int(self.pos_x), int(self.pos_y))
        else:
            # Reverse on wall collision
            self.dir_x = -self.dir_x
            self.dir_y = -self.dir_y

        self.hitbox.center = self.rect.center

        # Animation
        self.anim_timer += dt
        if self.anim_timer >= ANIM_SPEED:
            self.anim_timer -= ANIM_SPEED
            self.anim_frame = (self.anim_frame + 1) % len(self.frames)
        self.image = self.frames[self.anim_frame]

    def take_damage(self, amount=1):
        self.hp -= amount
        if self.hp <= 0:
            self.alive = False
            self.kill()

    def draw(self, surface, camera):
        surface.blit(self.image, camera.apply(self.rect))
