"""
Quiz combat panel for Elements of Love.
Shows 4-choice multiple choice when player touches an enemy.
Keys 1-4 to answer. Correct = enemy takes damage, Wrong = player takes damage.
"""
import pygame
import random
from game.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK, YELLOW, RED, GREEN,
    GRAY, DARK_GRAY, PINK, TEAL, FONT_SIZE_MEDIUM, FONT_SIZE_SMALL,
    FONT_SIZE_TINY, QUIZ_WRONG_DAMAGE
)
from data.story_script import QUIZ_HINTS

# Colors for quiz panel
PANEL_BG    = (10, 15, 35, 235)
BORDER_CLR  = (80, 130, 200)
OPT_BG      = (25, 35, 60)
OPT_HOV     = (50, 80, 130)
OPT_CORRECT = (30, 160, 80)
OPT_WRONG   = (180, 40, 40)
JAMIE_HINT  = (255, 180, 220)


def _wrap_text(text, font, max_width):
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


class QuizPanel:
    """
    Full-screen dimmed quiz overlay.
    Usage:
        panel.start(question_data, enemy, player, chapter)
        panel.handle_event(event)
        panel.update(dt)
        panel.draw(surface)
        if panel.done: ...
    """
    RESULT_DISPLAY_TIME = 1.6  # seconds to show correct/wrong flash

    def __init__(self):
        self.font_q     = pygame.font.SysFont("verdana", FONT_SIZE_SMALL, bold=True)
        self.font_opt   = pygame.font.SysFont("verdana", FONT_SIZE_SMALL)
        self.font_label = pygame.font.SysFont("verdana", FONT_SIZE_MEDIUM, bold=True)
        self.font_hint  = pygame.font.SysFont("verdana", FONT_SIZE_TINY)
        self.font_jamie = pygame.font.SysFont("verdana", FONT_SIZE_TINY, bold=True)

        self.active        = False
        self.done          = False
        self.correct       = False   # was the answer correct?
        self.selected      = -1
        self.result_timer  = 0.0
        self.showing_result= False

        self._question     = ""
        self._options      = []
        self._correct_idx  = 0
        self._chapter      = 1
        self._jamie_hint   = ""

        # Dim overlay
        self._dim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self._dim.fill((0, 0, 0, 170))

        # Panel rect (centered)
        pw, ph = 640, 380
        self._panel_rect = pygame.Rect(
            (SCREEN_WIDTH - pw) // 2,
            (SCREEN_HEIGHT - ph) // 2,
            pw, ph
        )

        # Option rects (4 options, stacked)
        self._opt_rects = []
        ox = self._panel_rect.x + 20
        ow = pw - 40
        oh = 44
        oy_start = self._panel_rect.y + 140
        for i in range(4):
            self._opt_rects.append(pygame.Rect(ox, oy_start + i * (oh + 8), ow, oh))

        # Panel bg surface
        self._panel_bg = pygame.Surface((pw, ph), pygame.SRCALPHA)

    # ------------------------------------------------------------------
    def start(self, question_data, chapter=1):
        """
        question_data: (question_str, [opt0,opt1,opt2,opt3], correct_idx)
        """
        self._question, self._options, self._correct_idx = question_data
        # Shuffle so correct answer isn't always index 0
        combined = list(zip(self._options, range(4)))
        random.shuffle(combined)
        opts_shuffled, old_indices = zip(*combined)
        self._options = list(opts_shuffled)
        # Find new position of the original correct answer
        orig_correct = question_data[2]
        self._correct_idx = old_indices.index(orig_correct)

        self._chapter   = chapter
        hints = QUIZ_HINTS.get(chapter, ["Think carefully!"])
        self._jamie_hint = random.choice(hints)

        self.active        = True
        self.done          = False
        self.correct       = False
        self.selected      = -1
        self.showing_result= False
        self.result_timer  = 0.0

    # ------------------------------------------------------------------
    def handle_event(self, event):
        if not self.active or self.showing_result:
            return False
        if event.type == pygame.KEYDOWN:
            key_map = {
                pygame.K_1: 0, pygame.K_KP1: 0,
                pygame.K_2: 1, pygame.K_KP2: 1,
                pygame.K_3: 2, pygame.K_KP3: 2,
                pygame.K_4: 3, pygame.K_KP4: 3,
            }
            if event.key in key_map:
                self._answer(key_map[event.key])
                return True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, r in enumerate(self._opt_rects):
                if r.collidepoint(event.pos):
                    self._answer(i)
                    return True
        return False

    def _answer(self, idx):
        self.selected       = idx
        self.correct        = (idx == self._correct_idx)
        self.showing_result = True
        self.result_timer   = self.RESULT_DISPLAY_TIME

    # ------------------------------------------------------------------
    def update(self, dt):
        if not self.active:
            return
        if self.showing_result:
            self.result_timer -= dt
            if self.result_timer <= 0:
                self.active = False
                self.done   = True

    # ------------------------------------------------------------------
    def draw(self, surface):
        if not self.active:
            return

        # Dim the background
        surface.blit(self._dim, (0, 0))

        px, py = self._panel_rect.x, self._panel_rect.y
        pw, ph = self._panel_rect.width, self._panel_rect.height

        # Panel background
        self._panel_bg.fill((10, 15, 35, 235))
        pygame.draw.rect(self._panel_bg, BORDER_CLR,
                         pygame.Rect(0, 0, pw, ph), 3)
        surface.blit(self._panel_bg, (px, py))

        # Header strip
        header_rect = pygame.Rect(px, py, pw, 40)
        pygame.draw.rect(surface, (20, 40, 80), header_rect)
        header_lbl = self.font_hint.render(
            f"  CHEMISTRY QUIZ — Chapter {self._chapter}  |  Keys 1-4 to answer",
            True, (150, 190, 255)
        )
        surface.blit(header_lbl, (px + 10, py + 12))

        # Jamie hint bubble (top-right of panel)
        hint_lines = _wrap_text("Jamie: " + self._jamie_hint,
                                 self.font_hint, pw - 30)
        hy = py + 46
        for hl in hint_lines:
            hs = self.font_hint.render(hl, True, JAMIE_HINT)
            surface.blit(hs, (px + pw - hs.get_width() - 12, hy))
            hy += self.font_hint.get_height() + 2

        # Question
        q_lines = _wrap_text(self._question, self.font_q, pw - 30)
        qy = py + 50
        for ql in q_lines:
            qs = self.font_q.render(ql, True, WHITE)
            surface.blit(qs, (px + 15, qy))
            qy += self.font_q.get_height() + 3

        # Options
        for i, (opt_rect, opt_text) in enumerate(zip(self._opt_rects, self._options)):
            if self.showing_result:
                if i == self._correct_idx:
                    bg = OPT_CORRECT
                elif i == self.selected and not self.correct:
                    bg = OPT_WRONG
                else:
                    bg = OPT_BG
            else:
                bg = OPT_BG

            pygame.draw.rect(surface, bg, opt_rect, border_radius=6)
            pygame.draw.rect(surface, BORDER_CLR, opt_rect, 1, border_radius=6)

            key_label = self.font_opt.render(f"{i+1}.", True, YELLOW)
            surface.blit(key_label, (opt_rect.x + 10, opt_rect.y + 10))

            opt_lines = _wrap_text(opt_text, self.font_opt, opt_rect.width - 50)
            oty = opt_rect.y + 10
            for ol in opt_lines[:2]:  # max 2 lines per option
                os = self.font_opt.render(ol, True, WHITE)
                surface.blit(os, (opt_rect.x + 38, oty))
                oty += self.font_opt.get_height() + 1

        # Result flash
        if self.showing_result:
            flash_alpha = min(255, int(self.result_timer / self.RESULT_DISPLAY_TIME * 255))
            if self.correct:
                result_text = "CORRECT!"
                result_color = (80, 255, 120)
            else:
                result_text = "WRONG!"
                result_color = (255, 80, 80)
            rs = self.font_label.render(result_text, True, result_color)
            rs.set_alpha(flash_alpha)
            rx = px + pw // 2 - rs.get_width() // 2
            ry = py + ph // 2 - rs.get_height() // 2 - 20
            surface.blit(rs, (rx, ry))

            # Show correct answer text
            if not self.correct:
                correct_ans = self._options[self._correct_idx]
                ca_txt = self.font_hint.render(
                    f"Correct: {correct_ans}", True, (180, 255, 180)
                )
                ca_txt.set_alpha(flash_alpha)
                surface.blit(ca_txt, (px + pw // 2 - ca_txt.get_width() // 2, ry + 40))
