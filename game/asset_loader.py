"""
Asset loader with graceful fallback to colored rectangles.
Drop OGA asset files into assets/ and they will be loaded automatically.
"""
import pygame
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

_image_cache = {}
_sound_cache = {}


def _asset_path(*parts):
    return os.path.join(ASSETS_DIR, *parts)


def load_image(path, size=None, fallback_color=(200, 50, 200), alpha=True):
    """
    Load an image from assets/images/<path>.
    If the file doesn't exist, returns a solid-color rectangle of `size`.
    path: relative to assets/images/, e.g. "player/walk_down.png"
    """
    key = (path, size)
    if key in _image_cache:
        return _image_cache[key]

    full = _asset_path("images", path)
    surf = None

    if os.path.isfile(full):
        try:
            surf = pygame.image.load(full)
            if alpha:
                surf = surf.convert_alpha()
            else:
                surf = surf.convert()
        except Exception:
            surf = None

    if surf is None:
        w, h = size if size else (32, 32)
        surf = pygame.Surface((w, h), pygame.SRCALPHA if alpha else 0)
        surf.fill(fallback_color)

    if size and surf.get_size() != size:
        surf = pygame.transform.scale(surf, size)

    _image_cache[key] = surf
    return surf


def load_spritesheet(path, frame_w, frame_h, row=0, cols=None):
    """
    Slice a spritesheet into a list of surfaces.
    row: which row to extract (0-indexed)
    cols: how many columns to extract (None = all that fit)
    """
    full = _asset_path("images", path)
    if not os.path.isfile(full):
        return None

    sheet = pygame.image.load(full).convert_alpha()
    sheet_w, sheet_h = sheet.get_size()
    if cols is None:
        cols = sheet_w // frame_w

    frames = []
    for col in range(cols):
        rect = pygame.Rect(col * frame_w, row * frame_h, frame_w, frame_h)
        frame = pygame.Surface((frame_w, frame_h), pygame.SRCALPHA)
        frame.blit(sheet, (0, 0), rect)
        frames.append(frame)
    return frames


def load_sound(path):
    """Load a sound from assets/sounds/<path>. Returns None if not found."""
    if path in _sound_cache:
        return _sound_cache[path]

    full = _asset_path("sounds", path)
    snd = None
    if os.path.isfile(full):
        try:
            snd = pygame.mixer.Sound(full)
        except Exception:
            snd = None
    _sound_cache[path] = snd
    return snd


def load_music(path):
    """Queue music from assets/music/<path>. Returns True if loaded."""
    full = _asset_path("music", path)
    if os.path.isfile(full):
        try:
            pygame.mixer.music.load(full)
            return True
        except Exception:
            pass
    return False


def placeholder(size, color, text="", font_size=14):
    """Create a labeled placeholder surface."""
    surf = pygame.Surface(size, pygame.SRCALPHA)
    surf.fill(color)
    if text:
        try:
            fnt = pygame.font.SysFont(None, font_size)
            lbl = fnt.render(text, True, (255, 255, 255))
            surf.blit(lbl, (2, size[1] // 2 - lbl.get_height() // 2))
        except Exception:
            pass
    return surf
