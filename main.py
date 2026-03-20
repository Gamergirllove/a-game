"""
Fresh Bloom — OGA Spring Jam 2026
A top-down adventure game made with Python & Pygame.

Controls:
  WASD / Arrow Keys — Move
  Space / Z / J     — Attack
  ESC               — Menu
"""
import pygame
import sys
import os

# Ensure imports work from project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game.settings import *


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        # Import states here (after pygame.init so fonts work)
        from game.states.menu      import MenuState
        from game.states.gameplay  import GameplayState
        from game.states.credits   import CreditsState
        from game.states.game_over import GameOverState

        self.states = {
            "menu":      MenuState(self),
            "gameplay":  GameplayState(self),
            "credits":   CreditsState(self),
            "game_over": GameOverState(self),
        }
        self.current_state = "menu"

    def change_state(self, name, **kwargs):
        self.states[name].on_enter(**kwargs)
        self.current_state = name

    def run(self):
        while self.running:
            dt = min(self.clock.tick(FPS) / 1000.0, 0.05)  # cap dt at 50ms

            state = self.states[self.current_state]

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                state.handle_event(event)

            state.update(dt)
            state.draw(self.screen)
            pygame.display.flip()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().run()
