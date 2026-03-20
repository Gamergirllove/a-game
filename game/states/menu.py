"""
Title screen for Elements of Love — OGA Spring Jam 2026.
"""
import pygame
import math
import random
from game.states.base import BaseState
from game.settings import *
from game import asset_loader as al


class MenuState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        self.options  = ["Play", "Credits", "Quit"]
        self.selected = 0
        self.timer    = 0.0

        # Fonts
        self.font_title  = pygame.font.SysFont("verdana", FONT_SIZE_LARGE, bold=True)
        self.font_sub    = pygame.font.SysFont("verdana", FONT_SIZE_SMALL)
        self.font_option = pygame.font.SysFont("verdana", FONT_SIZE_MEDIUM)
        self.font_hint   = pygame.font.SysFont("verdana", FONT_SIZE_TINY)

        # Background
        self.bg = al.load_image("ui/menu_bg.png",
                                size=(SCREEN_WIDTH, SCREEN_HEIGHT),
                                fallback_color=(15, 25, 45), alpha=False)

        # Music
        if al.load_music("menu.mp3") or al.load_music("menu.ogg") or al.load_music("gameplay.mp3"):
            pygame.mixer.music.set_volume(0.45)
            pygame.mixer.music.play(-1)

        # Floating particles (molecules / atoms)
        self.particles = []
        for _ in range(30):
            self.particles.append({
                "x":      random.uniform(0, SCREEN_WIDTH),
                "y":      random.uniform(0, SCREEN_HEIGHT),
                "r":      random.randint(3, 9),
                "color":  random.choice([PINK, YELLOW, WHITE, TEAL, (140, 220, 255), LOVE_PINK]),
                "speed":  random.uniform(12, 35),
                "wobble": random.uniform(0, 6.28),
                "wfreq":  random.uniform(1.0, 3.0),
            })

        # Element symbols floating in background
        self.elements = ["H", "He", "C", "O", "N", "Na", "Fe", "Au", "Ca", "Cl",
                         "K", "Mg", "P", "S", "Ar", "Ne", "Li", "F", "Zn", "Cu"]
        self.elem_particles = []
        for i in range(15):
            self.elem_particles.append({
                "sym":   random.choice(self.elements),
                "x":     random.uniform(0, SCREEN_WIDTH),
                "y":     random.uniform(0, SCREEN_HEIGHT),
                "speed": random.uniform(8, 22),
                "alpha": random.randint(40, 100),
                "size":  random.randint(14, 26),
            })

        self.fnt_elem = pygame.font.SysFont("verdana", 18, bold=True)

    def on_enter(self, **kwargs):
        self.selected = 0
        self.timer = 0.0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._select()

    def _select(self):
        choice = self.options[self.selected]
        if choice == "Play":
            self.game.change_state("gameplay", level=0)
        elif choice == "Credits":
            self.game.change_state("credits")
        elif choice == "Quit":
            self.game.running = False

    def update(self, dt):
        self.timer += dt

        for p in self.particles:
            p["y"] -= p["speed"] * dt
            p["wobble"] += dt * p["wfreq"]
            p["x"] += math.sin(p["wobble"]) * 0.6
            if p["y"] < -20:
                p["y"] = SCREEN_HEIGHT + 10
                p["x"] = random.uniform(0, SCREEN_WIDTH)

        for ep in self.elem_particles:
            ep["y"] -= ep["speed"] * dt
            if ep["y"] < -30:
                ep["y"] = SCREEN_HEIGHT + 10
                ep["x"] = random.uniform(0, SCREEN_WIDTH)
                ep["sym"] = random.choice(self.elements)

    def draw(self, surface):
        surface.blit(self.bg, (0, 0))

        # Dark gradient overlay for readability
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((5, 10, 25, 160))
        surface.blit(overlay, (0, 0))

        # Floating element symbols
        for ep in self.elem_particles:
            try:
                fnt = pygame.font.SysFont("verdana", ep["size"], bold=True)
                s = fnt.render(ep["sym"], True, CHEM_TEAL)
                s.set_alpha(ep["alpha"])
                surface.blit(s, (int(ep["x"]), int(ep["y"])))
            except Exception:
                pass

        # Floating particles
        for p in self.particles:
            pygame.draw.circle(surface, p["color"],
                               (int(p["x"]), int(p["y"])), p["r"])

        # ---- Title ----
        bob = math.sin(self.timer * 1.8) * 6
        title_y = int(110 + bob)

        # "Elements of" line
        line1 = self.font_sub.render("~ Elements of ~", True, (180, 220, 255))
        l1x = SCREEN_WIDTH // 2 - line1.get_width() // 2
        surface.blit(line1, (l1x, title_y))

        # "LOVE" big
        love_surf = self.font_title.render("LOVE", True, LOVE_PINK)
        love_shad = self.font_title.render("LOVE", True, (100, 20, 60))
        lx = SCREEN_WIDTH // 2 - love_surf.get_width() // 2
        ly = title_y + 30
        surface.blit(love_shad, (lx + 3, ly + 3))
        surface.blit(love_surf, (lx, ly))

        # Heart + atom motif
        heart_y = ly + love_surf.get_height() + 4
        heart_txt = self.font_sub.render("A Chemistry Love Story", True, (220, 190, 255))
        surface.blit(heart_txt, (SCREEN_WIDTH // 2 - heart_txt.get_width() // 2, heart_y))

        # Jam label
        jam_txt = self.font_hint.render("OGA Spring Jam 2026  |  Theme: Fresh", True, (140, 190, 140))
        surface.blit(jam_txt, (SCREEN_WIDTH // 2 - jam_txt.get_width() // 2, heart_y + 26))

        # ---- Menu options ----
        menu_top = 310
        for i, opt in enumerate(self.options):
            pulse = math.sin(self.timer * 4) * 0.15 + 1.0 if i == self.selected else 1.0
            color = YELLOW if i == self.selected else (180, 180, 210)
            prefix = ">  " if i == self.selected else "   "
            txt = self.font_option.render(prefix + opt, True, color)

            if i == self.selected:
                # Glowing selection box
                box_rect = pygame.Rect(
                    SCREEN_WIDTH // 2 - 120,
                    menu_top + i * 62 - 4,
                    240, 46
                )
                glow = pygame.Surface((box_rect.width, box_rect.height), pygame.SRCALPHA)
                glow.fill((255, 220, 50, 40))
                pygame.draw.rect(glow, (255, 220, 50, 100),
                                 pygame.Rect(0, 0, box_rect.width, box_rect.height), 2)
                surface.blit(glow, box_rect.topleft)

            surface.blit(txt, (SCREEN_WIDTH // 2 - txt.get_width() // 2,
                                menu_top + i * 62))

        # ---- Controls hint ----
        hint = self.font_hint.render(
            "W/S or Arrow Keys — navigate   |   Space / Enter — select",
            True, GRAY
        )
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2,
                             SCREEN_HEIGHT - 30))
