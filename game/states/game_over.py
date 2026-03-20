"""
Game Over / Victory screen for Elements of Love.
"""
import pygame
import math
from game.states.base import BaseState
from game.settings import *


class GameOverState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        self.font_big   = pygame.font.SysFont("verdana", FONT_SIZE_LARGE, bold=True)
        self.font_med   = pygame.font.SysFont("verdana", FONT_SIZE_MEDIUM)
        self.font_small = pygame.font.SysFont("verdana", FONT_SIZE_SMALL)
        self.font_tiny  = pygame.font.SysFont("verdana", FONT_SIZE_TINY)
        self.win   = False
        self.score = 0
        self.timer = 0.0

    def on_enter(self, win=False, score=0, **kwargs):
        self.win   = win
        self.score = score
        self.timer = 0.0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.win:
                    self.game.change_state("credits", win=True, score=self.score)
                else:
                    self.game.change_state("gameplay", level=0)
            elif event.key == pygame.K_ESCAPE:
                self.game.change_state("menu")

    def update(self, dt):
        self.timer += dt

    def draw(self, surface):
        surface.fill(BG_COLOR)

        # Background pulse
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        alpha = int(30 + 20 * math.sin(self.timer * 2.5))
        if self.win:
            overlay.fill((50, 200, 100, alpha))
        else:
            overlay.fill((160, 20, 20, alpha))
        surface.blit(overlay, (0, 0))

        bob = math.sin(self.timer * 2) * 6

        if self.win:
            title_text  = "Experiment Complete!"
            title_color = YELLOW
            lines = [
                "The Chaos Compound is neutralized.",
                "Periodic Academy is safe!",
                "",
                "Jamie: 'The best reaction I've ever been part of.'",
                "Alex: 'You + Me → Forever.'",
            ]
        else:
            title_text  = "Hypothesis Failed!"
            title_color = RED
            lines = [
                "The equations didn't balance...",
                "But every scientist fails before they succeed.",
                "",
                "Jamie: 'Try again, Alex. I believe in you.'",
            ]

        title = self.font_big.render(title_text, True, title_color)
        tx = SCREEN_WIDTH // 2 - title.get_width() // 2
        ty = int(120 + bob)
        # Shadow
        shad = self.font_big.render(title_text, True, (20, 20, 20))
        surface.blit(shad, (tx + 3, ty + 3))
        surface.blit(title, (tx, ty))

        # Sub-lines
        y = 210
        for line in lines:
            if line.startswith("Jamie:") or line.startswith("Alex:"):
                color = LOVE_PINK if line.startswith("Jamie") else LIGHT_BLUE
                fnt = self.font_small
            elif line == "":
                y += 10
                continue
            else:
                color = WHITE
                fnt = self.font_med
            s = fnt.render(line, True, color)
            surface.blit(s, (SCREEN_WIDTH // 2 - s.get_width() // 2, y))
            y += fnt.get_height() + 8

        # Score
        score_s = self.font_med.render(f"Final Score: {self.score}", True, YELLOW)
        surface.blit(score_s, (SCREEN_WIDTH // 2 - score_s.get_width() // 2, y + 10))

        # Prompt
        if self.win:
            prompt = "Press Enter / Space to view Credits"
        else:
            prompt = "Enter / Space — Try Again   |   ESC — Main Menu"
        hint = self.font_small.render(prompt, True, GRAY)
        surface.blit(hint,
                     (SCREEN_WIDTH // 2 - hint.get_width() // 2, SCREEN_HEIGHT - 55))

        # Small timer note
        time_note = self.font_tiny.render(
            f"Time played: {int(self.timer)}s", True, DARK_GRAY
        )
        surface.blit(time_note, (SCREEN_WIDTH - time_note.get_width() - 8,
                                  SCREEN_HEIGHT - 22))
