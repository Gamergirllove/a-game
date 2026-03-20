"""
Dialogue box system for Elements of Love.
Shows speaker name + scrolling text at the bottom of the screen.
Advance with SPACE. Close when all lines done.
"""
import pygame
from game.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, DIALOGUE_BOX_HEIGHT, DIALOGUE_SPEED,
    WHITE, BLACK, YELLOW, GRAY, DARK_GRAY, PINK, TEAL, FONT_SIZE_SMALL,
    FONT_SIZE_TINY
)

# Speaker name colors
SPEAKER_COLORS = {
    "ALEX":    (120, 200, 255),
    "JAMIE":   (255, 160, 200),
    "TEACHER": (180, 255, 180),
    "STUDENT": (220, 200, 150),
    "NARRATOR":(200, 200, 220),
}


def _wrap_text(text, font, max_width):
    """Wrap text into lines that fit within max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        if font.size(test)[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


class DialogueBox:
    """
    Manages a sequence of (speaker, text) dialogue lines.
    Call start(lines) to begin, handle_event for SPACE advances,
    update(dt) for typewriter, draw(surface) to render.
    """
    BOX_MARGIN   = 12
    BOX_PAD      = 14
    BOX_Y_OFFSET = 8    # gap from bottom

    def __init__(self):
        self.font_body    = pygame.font.SysFont("verdana", FONT_SIZE_SMALL)
        self.font_speaker = pygame.font.SysFont("verdana", FONT_SIZE_SMALL, bold=True)
        self.font_hint    = pygame.font.SysFont("verdana", FONT_SIZE_TINY)

        self.active   = False
        self.lines    = []      # list of (speaker, text)
        self.index    = 0       # current line index
        self.revealed = 0.0    # characters revealed so far (float)
        self.done     = False   # all lines finished
        self._on_done = None    # optional callback when dialogue ends

        # Pre-build box rect
        bx = self.BOX_MARGIN
        bw = SCREEN_WIDTH - self.BOX_MARGIN * 2
        bh = DIALOGUE_BOX_HEIGHT
        by = SCREEN_HEIGHT - bh - self.BOX_Y_OFFSET
        self.box_rect = pygame.Rect(bx, by, bw, bh)

        # Surface for semi-transparent background
        self._bg = pygame.Surface((bw, bh), pygame.SRCALPHA)

    # ------------------------------------------------------------------
    def start(self, lines, on_done=None):
        """
        lines: list of (speaker_str, text_str)
        on_done: optional callable invoked when all lines are dismissed
        """
        self.lines    = list(lines)
        self.index    = 0
        self.revealed = 0.0
        self.active   = True
        self.done     = False
        self._on_done = on_done
        self._current_wrapped = []
        self._rebuild_wrap()

    def _rebuild_wrap(self):
        if self.index < len(self.lines):
            _, text = self.lines[self.index]
            max_w = self.box_rect.width - self.BOX_PAD * 2
            self._current_wrapped = _wrap_text(text, self.font_body, max_w)
            self._total_chars = sum(len(l) for l in self._current_wrapped)
        else:
            self._current_wrapped = []
            self._total_chars = 0

    # ------------------------------------------------------------------
    def handle_event(self, event):
        """Call with pygame events. Returns True if event was consumed."""
        if not self.active:
            return False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if self.revealed < self._total_chars:
                # Instantly reveal all
                self.revealed = float(self._total_chars)
            else:
                self._advance()
            return True
        return False

    def _advance(self):
        self.index += 1
        if self.index >= len(self.lines):
            self.active = False
            self.done   = True
            if self._on_done:
                self._on_done()
        else:
            self.revealed = 0.0
            self._rebuild_wrap()

    # ------------------------------------------------------------------
    def update(self, dt):
        if not self.active:
            return
        if self.revealed < self._total_chars:
            self.revealed += dt / DIALOGUE_SPEED
            if self.revealed > self._total_chars:
                self.revealed = float(self._total_chars)

    # ------------------------------------------------------------------
    def draw(self, surface):
        if not self.active:
            return

        bx, by = self.box_rect.x, self.box_rect.y
        bw, bh = self.box_rect.width, self.box_rect.height

        # Semi-transparent background
        self._bg.fill((10, 15, 30, 210))
        pygame.draw.rect(self._bg, (60, 90, 140, 255),
                         pygame.Rect(0, 0, bw, bh), 2)
        surface.blit(self._bg, (bx, by))

        if self.index >= len(self.lines):
            return

        speaker, _ = self.lines[self.index]
        sp_color = SPEAKER_COLORS.get(speaker.upper(), WHITE)

        # Speaker name bar
        sp_surf = self.font_speaker.render(speaker, True, sp_color)
        name_y = by - sp_surf.get_height() - 4
        name_bg = pygame.Surface((sp_surf.get_width() + 12, sp_surf.get_height() + 4),
                                  pygame.SRCALPHA)
        name_bg.fill((10, 15, 30, 210))
        pygame.draw.rect(name_bg, (60, 90, 140, 255),
                         pygame.Rect(0, 0, name_bg.get_width(), name_bg.get_height()), 1)
        surface.blit(name_bg, (bx, name_y))
        surface.blit(sp_surf, (bx + 6, name_y + 2))

        # Render wrapped lines with typewriter reveal
        text_x = bx + self.BOX_PAD
        text_y = by + self.BOX_PAD
        chars_left = int(self.revealed)
        line_h = self.font_body.get_height() + 4

        for line in self._current_wrapped:
            if chars_left <= 0:
                break
            visible = line[:chars_left]
            chars_left -= len(line)
            rendered = self.font_body.render(visible, True, WHITE)
            surface.blit(rendered, (text_x, text_y))
            text_y += line_h

        # Advance prompt blink
        if self.revealed >= self._total_chars:
            import math, time
            if int(time.time() * 3) % 2 == 0:
                prompt = self.font_hint.render("[ SPACE to continue ]", True, (160, 200, 255))
                px = bx + bw - prompt.get_width() - self.BOX_PAD
                py = by + bh - prompt.get_height() - 6
                surface.blit(prompt, (px, py))
