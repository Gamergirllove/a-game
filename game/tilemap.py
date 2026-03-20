"""
Tile map renderer and collision system.
Tile codes:
  0 = grass       (walkable, green)
  1 = tree        (solid, dark green)
  2 = water       (solid, blue)
  3 = dirt path   (walkable, brown)
  4 = flower spot (walkable, marks collectible spawn)
  5 = enemy spawn (walkable, marks enemy spawn)
  6 = exit portal (walkable, locked until collectibles gathered)
  7 = stone wall  (solid, gray)
  8 = tall grass  (walkable, light green — slows player slightly)
"""
import pygame
from game.settings import TILE_SIZE
from game import asset_loader as al

WALKABLE = {0, 3, 4, 5, 6, 8, 9}

# Fallback colors per tile type
TILE_COLORS = {
    0: (86, 170, 73),    # grass
    1: (34, 85, 34),     # tree
    2: (60, 120, 200),   # water
    3: (139, 90, 43),    # dirt
    4: (86, 170, 73),    # flower spot (drawn like grass, collectible on top)
    5: (86, 170, 73),    # enemy spawn (grass)
    6: (180, 100, 220),  # exit portal
    7: (120, 120, 120),  # stone wall
    8: (110, 190, 80),   # tall grass
    9: (86, 170, 73),    # NPC spawn (drawn as grass)
}

TILE_IMAGES = {
    0: "tiles/grass.png",
    1: "tiles/tree.png",
    2: "tiles/water.png",
    3: "tiles/dirt.png",
    6: "tiles/exit.png",
    7: "tiles/stone.png",
    8: "tiles/tall_grass.png",
}

_tile_surf_cache = {}


def _get_tile_surf(tile_id):
    if tile_id in _tile_surf_cache:
        return _tile_surf_cache[tile_id]

    path = TILE_IMAGES.get(tile_id)
    color = TILE_COLORS.get(tile_id, (0, 0, 0))
    size = (TILE_SIZE, TILE_SIZE)

    if path:
        surf = al.load_image(path, size=size, fallback_color=color, alpha=False)
    else:
        surf = pygame.Surface(size)
        surf.fill(color)

    _tile_surf_cache[tile_id] = surf
    return surf


class TileMap:
    def __init__(self, grid):
        """
        grid: 2D list of tile ids.
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows else 0
        self.pixel_width  = self.cols * TILE_SIZE
        self.pixel_height = self.rows * TILE_SIZE

    def is_walkable(self, tile_x, tile_y):
        if tile_x < 0 or tile_y < 0 or tile_x >= self.cols or tile_y >= self.rows:
            return False
        return self.grid[tile_y][tile_x] in WALKABLE

    def rect_walkable(self, rect):
        """Check if an axis-aligned rect (in world px) overlaps any solid tile."""
        left   = rect.left  // TILE_SIZE
        right  = (rect.right  - 1) // TILE_SIZE
        top    = rect.top    // TILE_SIZE
        bottom = (rect.bottom - 1) // TILE_SIZE
        for ty in range(top, bottom + 1):
            for tx in range(left, right + 1):
                if not self.is_walkable(tx, ty):
                    return False
        return True

    def get_tile(self, tile_x, tile_y):
        if 0 <= tile_x < self.cols and 0 <= tile_y < self.rows:
            return self.grid[tile_y][tile_x]
        return -1

    def draw(self, surface, camera):
        # Only draw visible tiles
        cam_rect = camera.rect
        start_x = max(0, cam_rect.left  // TILE_SIZE)
        start_y = max(0, cam_rect.top   // TILE_SIZE)
        end_x   = min(self.cols, cam_rect.right  // TILE_SIZE + 2)
        end_y   = min(self.rows, cam_rect.bottom // TILE_SIZE + 2)

        for ty in range(start_y, end_y):
            for tx in range(start_x, end_x):
                tile_id = self.grid[ty][tx]
                surf = _get_tile_surf(tile_id)
                draw_x = tx * TILE_SIZE - cam_rect.left
                draw_y = ty * TILE_SIZE - cam_rect.top
                surface.blit(surf, (draw_x, draw_y))


class Camera:
    def __init__(self, map_w, map_h, view_w, view_h):
        self.map_w  = map_w
        self.map_h  = map_h
        self.view_w = view_w
        self.view_h = view_h
        self.rect = pygame.Rect(0, 0, view_w, view_h)

    def center_on(self, target_rect):
        cx = target_rect.centerx - self.view_w // 2
        cy = target_rect.centery - self.view_h // 2
        cx = max(0, min(cx, self.map_w - self.view_w))
        cy = max(0, min(cy, self.map_h - self.view_h))
        self.rect.topleft = (cx, cy)

    def apply(self, rect):
        """Return the rect shifted by camera offset for drawing."""
        return rect.move(-self.rect.left, -self.rect.top)
