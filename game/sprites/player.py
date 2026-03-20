import pygame
import math
from game.settings import (TILE_SIZE, PLAYER_SPEED, PLAYER_HEALTH,
                            PLAYER_INVINCIBLE_TIME, GREEN, WHITE)
from game import asset_loader as al

# Animation frame timing (seconds per frame)
ANIM_SPEED = 0.12

# Directions: 0=down, 1=left, 2=right, 3=up
DIR_DOWN, DIR_LEFT, DIR_RIGHT, DIR_UP = 0, 1, 2, 3

SIZE = (TILE_SIZE, TILE_SIZE)


def _make_fallback(direction, frame):
    """Simple colored arrow placeholder."""
    surf = pygame.Surface(SIZE, pygame.SRCALPHA)
    surf.fill((80, 140, 220))
    # Draw a small arrow indicating direction
    cx, cy = SIZE[0] // 2, SIZE[1] // 2
    arrows = {
        DIR_DOWN:  [(cx, cy + 6), (cx - 5, cy - 4), (cx + 5, cy - 4)],
        DIR_UP:    [(cx, cy - 6), (cx - 5, cy + 4), (cx + 5, cy + 4)],
        DIR_LEFT:  [(cx - 6, cy), (cx + 4, cy - 5), (cx + 4, cy + 5)],
        DIR_RIGHT: [(cx + 6, cy), (cx - 4, cy - 5), (cx - 4, cy + 5)],
    }
    pygame.draw.polygon(surf, WHITE, arrows[direction])
    return surf


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.size = SIZE
        self._load_frames()

        self.direction = DIR_DOWN
        self.anim_timer = 0.0
        self.anim_frame = 0
        self.moving = False

        self.image = self._get_frame()
        self.rect = self.image.get_rect(topleft=(x, y))
        # Smaller hitbox for better feel
        self.hitbox = pygame.Rect(
            self.rect.x + 4, self.rect.y + 8,
            self.rect.width - 8, self.rect.height - 8
        )

        self.health = PLAYER_HEALTH
        self.max_health = PLAYER_HEALTH
        self.score = 0
        self.invincible_timer = 0.0

        self.speed = PLAYER_SPEED
        self.vel_x = 0.0
        self.vel_y = 0.0

        # Attack
        self.attacking = False
        self.attack_timer = 0.0
        self.attack_duration = 0.25
        self.attack_rect = None

        self.alive = True

    # ------------------------------------------------------------------
    def _load_frames(self):
        """Try to load spritesheet, fall back to programmatic frames."""
        # Expected spritesheet: player/spritesheet.png
        # Rows: 0=down, 1=left, 2=right, 3=up   Cols: walk frames
        sheet_frames = al.load_spritesheet(
            "player/spritesheet.png",
            frame_w=TILE_SIZE, frame_h=TILE_SIZE,
            cols=4
        )
        # If spritesheet not available, build fallback dict
        self.frames = {}
        for d, dir_id in [("down", DIR_DOWN), ("left", DIR_LEFT),
                           ("right", DIR_RIGHT), ("up", DIR_UP)]:
            loaded = al.load_spritesheet(
                f"player/walk_{d}.png",
                frame_w=TILE_SIZE, frame_h=TILE_SIZE,
                cols=4
            )
            if loaded:
                self.frames[dir_id] = loaded
            else:
                self.frames[dir_id] = [_make_fallback(dir_id, f) for f in range(4)]

    def _get_frame(self):
        frames = self.frames[self.direction]
        idx = self.anim_frame % len(frames)
        return frames[idx]

    # ------------------------------------------------------------------
    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vel_x = 0.0
        self.vel_y = 0.0

        if keys[pygame.K_LEFT]  or keys[pygame.K_a]:
            self.vel_x = -1
            self.direction = DIR_LEFT
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x =  1
            self.direction = DIR_RIGHT
        if keys[pygame.K_UP]    or keys[pygame.K_w]:
            self.vel_y = -1
            self.direction = DIR_UP
        if keys[pygame.K_DOWN]  or keys[pygame.K_s]:
            self.vel_y =  1
            self.direction = DIR_DOWN

        # Normalise diagonal movement
        length = math.hypot(self.vel_x, self.vel_y)
        if length:
            self.vel_x /= length
            self.vel_y /= length
        self.moving = bool(length)

    def try_attack(self):
        """Call when player presses attack key."""
        if not self.attacking:
            self.attacking = True
            self.attack_timer = self.attack_duration
            self._update_attack_rect()

    def _update_attack_rect(self):
        aw, ah = TILE_SIZE, TILE_SIZE // 2
        hb = self.hitbox
        if self.direction == DIR_DOWN:
            self.attack_rect = pygame.Rect(hb.centerx - aw // 2, hb.bottom, aw, ah)
        elif self.direction == DIR_UP:
            self.attack_rect = pygame.Rect(hb.centerx - aw // 2, hb.top - ah, aw, ah)
        elif self.direction == DIR_LEFT:
            self.attack_rect = pygame.Rect(hb.left - aw, hb.centery - ah // 2, aw, ah)
        else:
            self.attack_rect = pygame.Rect(hb.right, hb.centery - ah // 2, aw, ah)

    # ------------------------------------------------------------------
    def update(self, dt, tilemap):
        self.handle_input()

        # Move X
        if self.vel_x:
            new_x = self.hitbox.x + self.vel_x * self.speed * dt
            new_hb = self.hitbox.move(new_x - self.hitbox.x, 0)
            if tilemap.rect_walkable(new_hb):
                self.hitbox.x = int(new_x)

        # Move Y
        if self.vel_y:
            new_y = self.hitbox.y + self.vel_y * self.speed * dt
            new_hb = self.hitbox.move(0, new_y - self.hitbox.y)
            if tilemap.rect_walkable(new_hb):
                self.hitbox.y = int(new_y)

        # Sync sprite rect with hitbox
        self.rect.centerx = self.hitbox.centerx
        self.rect.centery  = self.hitbox.centery

        # Animation
        if self.moving:
            self.anim_timer += dt
            if self.anim_timer >= ANIM_SPEED:
                self.anim_timer -= ANIM_SPEED
                self.anim_frame += 1

        # Attack timer
        if self.attacking:
            self.attack_timer -= dt
            if self.attack_timer <= 0:
                self.attacking = False
                self.attack_rect = None

        # Invincibility
        if self.invincible_timer > 0:
            self.invincible_timer -= dt

        self.image = self._get_frame()

    def take_damage(self, amount=1):
        if self.invincible_timer > 0:
            return
        self.health -= amount
        self.invincible_timer = PLAYER_INVINCIBLE_TIME
        if self.health <= 0:
            self.alive = False

    def draw(self, surface, camera):
        draw_rect = camera.apply(self.rect)
        # Flash when invincible
        if self.invincible_timer > 0 and int(self.invincible_timer * 8) % 2 == 0:
            return
        surface.blit(self.image, draw_rect)

        # Draw attack indicator
        if self.attacking and self.attack_rect:
            ar = camera.apply(self.attack_rect)
            atk_surf = pygame.Surface(ar.size, pygame.SRCALPHA)
            atk_surf.fill((255, 255, 100, 120))
            surface.blit(atk_surf, ar)
