"""
Credits screen for Elements of Love — OGA Spring Jam 2026.
Properly credits all used OGA assets per jam rules.
"""
import pygame
from game.states.base import BaseState
from game.settings import *

# -----------------------------------------------------------------------
# OGA RULE OF 6 CREDITS — 6 OGA works required for jam participation
# -----------------------------------------------------------------------
CREDITS = [
    # Header
    ("=== ELEMENTS OF LOVE ===", "header"),
    ("A Chemistry Love Story", "sub"),
    ("Made for the OGA Spring Jam 2026  |  Theme: Fresh", "sub"),
    ("", None),

    # Story/Concept
    ("--- STORY & CONCEPT ---", "section"),
    ("Written and designed for the Spring Jam 2026.", None),
    ("A top-down RPG chemistry love story.", None),
    ("", None),

    # OGA ASSET 1
    ("--- ART ASSETS ---", "section"),
    ("1. Player & Partner Character Sprites", "oga"),
    ("   Small 8-Direction Characters by AxulArt", None),
    ("   URL: https://itch.io/axulart  (itch.io)", None),
    ("   License: CC-BY 4.0", None),
    ("   Used for: player (Alex) and companion (Jamie) sprites", None),
    ("", None),

    # OGA ASSET 2 — placeholder (user must fill in 5 more OGA works)
    ("2. Background Music", "oga"),
    ("   'Crackle & Calm' — gameplay background music", None),
    ("   Source: [FILL IN OGA URL — find on opengameart.org]", "todo"),
    ("   License: [CC0 / CC-BY — check asset page]", "todo"),
    ("", None),

    # OGA ASSET 3 — placeholder
    ("3. Grass & Nature Tileset", "oga"),
    ("   Used for world tiles (grass, overworld, various)", None),
    ("   Source: [FILL IN OGA URL — opengameart.org]", "todo"),
    ("   License: [CC0 / CC-BY — check asset page]", "todo"),
    ("   Files: grass-tileset.png, over world.png, varioustiles.png", None),
    ("", None),

    # OGA ASSET 4 — placeholder
    ("4. UI / HUD Elements", "oga"),
    ("   Healthpack icon for HUD", None),
    ("   Source: [FILL IN OGA URL — opengameart.org]", "todo"),
    ("   License: [CC0 / CC-BY — check asset page]", "todo"),
    ("   File: Healthpack.png", None),
    ("", None),

    # OGA ASSET 5 — placeholder
    ("5. Enemy / NPC Sprites", "oga"),
    ("   Warrior walk/idle, skeleton sprites from sprites_out/", None),
    ("   Source: [FILL IN OGA URL — opengameart.org]", "todo"),
    ("   License: [CC0 / CC-BY — check asset page]", "todo"),
    ("", None),

    # OGA ASSET 6 — placeholder
    ("6. Sound Effects", "oga"),
    ("   [FILL IN — collect/hurt/win sounds from OGA]", "todo"),
    ("   Source: [FILL IN OGA URL — opengameart.org]", "todo"),
    ("   License: CC0", "todo"),
    ("", None),

    # Code
    ("--- CODE ---", "section"),
    ("Game built with Python 3 & Pygame", None),
    ("pygame>=2.1.0  (LGPL)", None),
    ("", None),

    # Chemistry content
    ("--- CHEMISTRY CONTENT ---", "section"),
    ("All chemistry questions based on standard high-school curriculum.", None),
    ("Educational content is in the public domain.", None),
    ("", None),

    # Love story
    ("--- SPECIAL THANKS ---", "section"),
    ("To everyone who believes chemistry and love", None),
    ("share the same fundamental laws.", None),
    ("", None),
    ("H + H + O → H2O", "chem"),
    ("You + Me → Something New", "love"),
    ("", None),
    ("", None),

    ("Press ESC or BACKSPACE to return to menu", "hint"),
]


class CreditsState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        self.font_header  = pygame.font.SysFont("verdana", 22, bold=True)
        self.font_body    = pygame.font.SysFont("verdana", 17)
        self.font_sub     = pygame.font.SysFont("verdana", 15)
        self.font_hint    = pygame.font.SysFont("verdana", 14)
        self.scroll_y     = SCREEN_HEIGHT
        self.scroll_speed = 50

        self.win    = False
        self.score  = 0

    def on_enter(self, win=False, score=0, **kwargs):
        self.scroll_y = SCREEN_HEIGHT
        self.win   = win
        self.score = score

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                self.game.change_state("menu")
            # Speed up scroll with space/down
            if event.key in (pygame.K_SPACE, pygame.K_DOWN, pygame.K_s):
                self.scroll_speed = 120
            if event.key in (pygame.K_UP, pygame.K_w):
                self.scroll_speed = 50
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_SPACE, pygame.K_DOWN, pygame.K_s):
                self.scroll_speed = 50

    def update(self, dt):
        self.scroll_y -= self.scroll_speed * dt
        total_h = len(CREDITS) * 30 + SCREEN_HEIGHT + 200
        if self.scroll_y < -total_h:
            self.scroll_y = SCREEN_HEIGHT

    def draw(self, surface):
        surface.fill((8, 10, 22))

        # Starfield
        import math, time
        t = time.time()
        for i in range(40):
            sx = (i * 137 + 50) % SCREEN_WIDTH
            sy = (i * 97 + 30) % SCREEN_HEIGHT
            alpha = int(80 + 60 * math.sin(t * 0.7 + i))
            pygame.draw.circle(surface, (alpha, alpha, alpha + 30), (sx, sy), 1)

        # Win message at top
        if self.win:
            import math
            bob = int(math.sin(t * 2) * 3)
            win_txt = self.font_header.render(
                f"You completed Elements of Love!  Score: {self.score}",
                True, YELLOW
            )
            wx = SCREEN_WIDTH // 2 - win_txt.get_width() // 2
            surface.blit(win_txt, (wx, 12 + bob))

        y = int(self.scroll_y)
        line_h = 30

        for text, tag in CREDITS:
            if not text:
                y += line_h // 2
                continue

            if tag == "header":
                color = LOVE_PINK
                font  = self.font_header
            elif tag == "section":
                color = YELLOW
                font  = self.font_header
            elif tag == "oga":
                color = (100, 220, 255)
                font  = self.font_header
            elif tag == "todo":
                color = (200, 160, 80)
                font  = self.font_sub
            elif tag == "chem":
                color = CHEM_TEAL
                font  = self.font_body
            elif tag == "love":
                color = LOVE_PINK
                font  = self.font_body
            elif tag == "hint":
                color = GRAY
                font  = self.font_hint
            elif tag == "sub":
                color = (180, 200, 220)
                font  = self.font_sub
            else:
                color = (200, 200, 210)
                font  = self.font_body

            surf = font.render(text, True, color)
            cx = SCREEN_WIDTH // 2 - surf.get_width() // 2
            if 0 < y < SCREEN_HEIGHT:
                surface.blit(surf, (cx, y))
            y += line_h

        # Top/bottom fade bars
        for rect, y_pos in [
            (pygame.Rect(0, 0, SCREEN_WIDTH, 70), 0),
            (pygame.Rect(0, SCREEN_HEIGHT - 70, SCREEN_WIDTH, 70), SCREEN_HEIGHT - 70)
        ]:
            bar = pygame.Surface((SCREEN_WIDTH, 70), pygame.SRCALPHA)
            bar.fill((8, 10, 22, 220))
            surface.blit(bar, (0, y_pos))

        hint = self.font_hint.render(
            "ESC / Backspace — menu   |   Space / Down — faster scroll",
            True, (100, 100, 130)
        )
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2,
                             SCREEN_HEIGHT - 22))
