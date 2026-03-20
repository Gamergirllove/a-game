"""
Full RPG gameplay state for Elements of Love.
Handles: tilemap, player, Jamie companion, NPCs, enemies (quiz combat),
collectible elements, dialogue, chapter progression, HUD.
"""
import pygame
import math
import random
from game.states.base import BaseState
from game.settings import *
from game.tilemap import TileMap, Camera, WALKABLE
from game.sprites.player import Player
from game.sprites.enemy import Enemy
from game.sprites.collectible import Collectible, ExitPortal
from game.sprites.npc import NPC, Jamie
from game.dialogue import DialogueBox
from game.quiz import QuizPanel
from game import asset_loader as al
from maps.levels import LEVELS
from data.chemistry_questions import CHAPTER_QUESTIONS
from data.story_script import STORY

# Tile spawn codes
TILE_ELEMENT = 4    # collectible element spawn
TILE_ENEMY   = 5    # enemy spawn
TILE_EXIT    = 6    # exit portal
TILE_NPC     = 9    # NPC spawn

HUD_Y = SCREEN_HEIGHT - HUD_HEIGHT

# Element names for collection (cycles through)
ELEMENT_NAMES = [
    "Hydrogen", "Helium", "Carbon", "Oxygen", "Nitrogen",
    "Sodium", "Chlorine", "Iron", "Gold", "Calcium",
    "Magnesium", "Potassium", "Phosphorus", "Sulfur", "Argon",
    "Copper", "Zinc", "Silicon", "Neon", "Fluorine",
]
ELEMENT_SYMBOLS = [
    "H", "He", "C", "O", "N",
    "Na", "Cl", "Fe", "Au", "Ca",
    "Mg", "K", "P", "S", "Ar",
    "Cu", "Zn", "Si", "Ne", "F",
]


class ElementCollectible(Collectible):
    """A periodic-table element collectible with symbol label."""

    def __init__(self, x, y, element_index=0):
        super().__init__(x, y, item_type="flower")
        self.element_name   = ELEMENT_NAMES[element_index % len(ELEMENT_NAMES)]
        self.element_symbol = ELEMENT_SYMBOLS[element_index % len(ELEMENT_SYMBOLS)]
        self.score_value    = ELEMENT_SCORE
        # Override image to colored circle with symbol
        self._rebuild_image()

    def _rebuild_image(self):
        colors = [
            (100, 200, 255), (180, 255, 180), (255, 200, 100),
            (255, 140, 200), (140, 200, 255), (200, 255, 140),
        ]
        color = colors[hash(self.element_symbol) % len(colors)]
        surf = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(surf, color, (TILE_SIZE // 2, TILE_SIZE // 2), 13)
        pygame.draw.circle(surf, (255, 255, 255), (TILE_SIZE // 2, TILE_SIZE // 2), 13, 2)
        try:
            fnt = pygame.font.SysFont("verdana", 11, bold=True)
            lbl = fnt.render(self.element_symbol, True, (20, 20, 40))
            surf.blit(lbl, (TILE_SIZE // 2 - lbl.get_width() // 2,
                            TILE_SIZE // 2 - lbl.get_height() // 2))
        except Exception:
            pass
        self.image = surf
        self.base_image = surf.copy()
        self.base_y = float(self.rect.y)


class ChemEnemy(Enemy):
    """Enemy that triggers quiz combat on contact."""

    def __init__(self, x, y, enemy_type="slime", chapter=1):
        super().__init__(x, y, enemy_type)
        self.chapter      = chapter
        self.quiz_active  = False
        self.defeated     = False
        # Chapter-themed colors
        chapter_colors = {
            1: (80, 200, 80),   # green matter slime
            2: (100, 150, 255), # blue atom
            3: (200, 150, 50),  # gold periodic
            4: (180, 80, 220),  # purple bond
            5: (255, 100, 50),  # orange reaction
            6: (200, 40, 40),   # red acid
        }
        self._chapter_color = chapter_colors.get(chapter, (150, 150, 150))


class GameplayState(BaseState):

    def __init__(self, game):
        super().__init__(game)
        # Fonts
        self.font_hud    = pygame.font.SysFont("verdana", FONT_SIZE_SMALL, bold=True)
        self.font_msg    = pygame.font.SysFont("verdana", FONT_SIZE_MEDIUM, bold=True)
        self.font_level  = pygame.font.SysFont("verdana", FONT_SIZE_SMALL)
        self.font_tiny   = pygame.font.SysFont("verdana", FONT_SIZE_TINY)
        self.font_elem   = pygame.font.SysFont("verdana", FONT_SIZE_TINY, bold=True)

        # HUD icons
        self.heart_full  = al.load_image("ui/heart_full.png",
                                         size=(HEART_SIZE, HEART_SIZE),
                                         fallback_color=(220, 50, 50))
        self.heart_empty = al.load_image("ui/heart_empty.png",
                                         size=(HEART_SIZE, HEART_SIZE),
                                         fallback_color=(70, 30, 30))
        self.elem_icon   = al.load_image("ui/healthpack.png",
                                         size=(22, 22),
                                         fallback_color=(100, 200, 255))

        # Systems
        self.dialogue = DialogueBox()
        self.quiz     = QuizPanel()

        self.level_index = 0
        self.total_score = 0
        self.collected_elements = []   # names of collected elements
        self._load_level(0)

        # Sounds
        self.snd_collect = (al.load_sound("collect.ogg") or
                            al.load_sound("collect.wav"))
        self.snd_hurt    = (al.load_sound("hurt.ogg") or
                            al.load_sound("hurt.wav"))
        self.snd_win     = (al.load_sound("win.ogg") or
                            al.load_sound("win.wav"))

    # ==================================================================
    def _load_level(self, idx):
        self.level_index = idx
        data = LEVELS[idx]
        self.level_name = data["name"]
        self.chapter    = data["chapter"]
        self.required   = data["required_items"]

        # Parse grid
        raw = data["grid"]
        rows = len(raw)
        cols = len(raw[0]) if rows else 0

        clean_grid    = []
        spawn_elems   = []
        spawn_enemies = []
        spawn_npcs    = []
        exit_pos      = None

        elem_counter = (idx * 5)  # offset element names per chapter

        for ty in range(rows):
            row = []
            for tx in range(cols):
                t = raw[ty][tx]
                if t == TILE_ELEMENT:
                    spawn_elems.append((tx, ty))
                    row.append(0)
                elif t == TILE_ENEMY:
                    spawn_enemies.append((tx, ty))
                    row.append(0)
                elif t == TILE_EXIT:
                    exit_pos = (tx, ty)
                    row.append(6)
                elif t == TILE_NPC:
                    spawn_npcs.append((tx, ty))
                    row.append(0)
                else:
                    row.append(t)
            clean_grid.append(row)

        self.tilemap = TileMap(clean_grid)
        view_h = SCREEN_HEIGHT - HUD_HEIGHT
        self.camera = Camera(
            self.tilemap.pixel_width, self.tilemap.pixel_height,
            SCREEN_WIDTH, view_h
        )

        # Player
        sx, sy = data["player_start"]
        self.player = Player(sx * TILE_SIZE, sy * TILE_SIZE)
        self.player.health = PLAYER_HEALTH
        self.player.max_health = PLAYER_HEALTH

        # Jamie companion (starts slightly behind player)
        self.jamie = Jamie((sx - 1) * TILE_SIZE, sy * TILE_SIZE)

        # Collectibles
        self.collectibles = pygame.sprite.Group()
        for i, (tx, ty) in enumerate(spawn_elems):
            c = ElementCollectible(tx * TILE_SIZE, ty * TILE_SIZE,
                                   element_index=elem_counter + i)
            self.collectibles.add(c)

        # Enemies
        self.enemies = []
        etype_map = data.get("enemy_types", {})
        for tx, ty in spawn_enemies:
            etype = etype_map.get((tx, ty), "slime")
            e = ChemEnemy(tx * TILE_SIZE, ty * TILE_SIZE,
                          enemy_type=etype, chapter=self.chapter)
            self.enemies.append(e)

        # NPCs
        self.npcs = []
        npc_defs = data.get("npc_positions", [])
        for (tx, ty), (nx, ny, ntype, dkey) in zip(
                spawn_npcs, [(0, 0, nd[2], nd[3]) for nd in npc_defs]):
            npc = NPC(tx * TILE_SIZE, ty * TILE_SIZE,
                      npc_type=ntype, dialogue_key=dkey)
            self.npcs.append(npc)
        # Also place from npc_defs directly if they exist
        if npc_defs and not spawn_npcs:
            for nd in npc_defs:
                nx, ny, ntype, dkey = nd
                npc = NPC(nx * TILE_SIZE, ny * TILE_SIZE,
                          npc_type=ntype, dialogue_key=dkey)
                self.npcs.append(npc)

        # Exit portal
        if exit_pos:
            ex, ey = exit_pos
            self.exit_portal = ExitPortal(ex * TILE_SIZE, ey * TILE_SIZE)
        else:
            self.exit_portal = None

        # State tracking
        self.collected_count  = 0
        self.total_items      = len(spawn_elems)
        self.hud_msg          = f"{CHAPTER_NAMES[idx]}"
        self.hud_msg_timer    = 3.5
        self.transitioning    = False
        self.transition_timer = 0.0

        # Quiz state
        self.quiz_enemy       = None   # enemy currently being quizzed
        self.quiz_questions   = list(CHAPTER_QUESTIONS.get(self.chapter, []))
        self._used_questions  = []
        self.quiz_cooldown    = 0.0   # prevent instant re-trigger

        # NPC interaction
        self.nearby_npc       = None

        # Phase: 'intro' → 'play' → 'exit_scene' → 'transition'
        self.phase = "intro"

        # Show intro dialogue
        intro_scene = data.get("intro_scene")
        if intro_scene and intro_scene in STORY:
            self.dialogue.start(STORY[intro_scene],
                                on_done=self._on_intro_done)
        else:
            self.phase = "play"

        # Music
        music_files = [
            f"level{idx+1}.ogg", f"level{idx+1}.mp3",
            "gameplay.ogg", "gameplay.mp3"
        ]
        for mf in music_files:
            if al.load_music(mf):
                pygame.mixer.music.set_volume(0.45)
                pygame.mixer.music.play(-1)
                break

    def _on_intro_done(self):
        self.phase = "play"

    # ==================================================================
    def on_enter(self, level=0, carry_score=0, **kwargs):
        self._load_level(level)
        self.total_score = carry_score

    # ==================================================================
    def handle_event(self, event):
        # Quiz takes priority
        if self.quiz.active:
            self.quiz.handle_event(event)
            return

        # Dialogue takes priority
        if self.dialogue.active:
            self.dialogue.handle_event(event)
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.change_state("menu")

            # Talk to nearby NPC
            if event.key == pygame.K_SPACE and self.nearby_npc:
                dkey = self.nearby_npc.dialogue_key
                if dkey and dkey in STORY:
                    self.dialogue.start(STORY[dkey])

    # ==================================================================
    def update(self, dt):
        # Transition
        if self.transitioning:
            self.transition_timer -= dt
            if self.transition_timer <= 0:
                self._do_transition()
            return

        # Quiz resolution
        if self.quiz.done:
            self.quiz.done = False
            if self.quiz.correct:
                # Deal damage to enemy
                if self.quiz_enemy:
                    self.quiz_enemy.take_damage(1)
                    if not self.quiz_enemy.alive:
                        self.total_score += self.quiz_enemy.score_value
                        self.enemies = [e for e in self.enemies if e.alive]
                    self.jamie.show_hint("Correct! Great work!", 2.0)
            else:
                # Player takes damage
                self.player.take_damage(QUIZ_WRONG_DAMAGE)
                if self.snd_hurt:
                    self.snd_hurt.play()
                self.jamie.show_hint("Don't worry, try again!", 2.0)
            self.quiz_enemy  = None
            self.quiz_cooldown = 1.8

        # Pause logic during dialogue/quiz
        if self.dialogue.active or self.quiz.active:
            self.dialogue.update(dt)
            self.quiz.update(dt)
            return

        # Quiz cooldown
        if self.quiz_cooldown > 0:
            self.quiz_cooldown -= dt

        # ---- Game play phase ----
        if self.phase == "intro":
            self.dialogue.update(dt)
            return

        # Update player
        self.player.update(dt, self.tilemap)

        # Update Jamie
        self.jamie.update(dt, self.player, self.tilemap)

        # Update collectibles
        for c in list(self.collectibles):
            c.update(dt)
            if self.player.hitbox.colliderect(c.rect):
                pts = c.collect()
                self.total_score += pts
                self.collected_count += 1
                elem_name = getattr(c, "element_name", "Element")
                self.collected_elements.append(elem_name)
                self.hud_msg = f"Collected: {elem_name}!"
                self.hud_msg_timer = 2.0
                if self.snd_collect:
                    self.snd_collect.play()
                jamie_hints = [
                    f"{elem_name} — now in your collection!",
                    f"Great find! {getattr(c, 'element_symbol', '?')} secured!",
                    f"You found {elem_name}! Keep going!",
                ]
                self.jamie.show_hint(random.choice(jamie_hints), 2.5)

        # Unlock exit
        if self.exit_portal and self.collected_count >= self.required:
            self.exit_portal.unlock()

        # Player reaches exit
        if (self.exit_portal and not self.exit_portal.locked and
                self.player.hitbox.colliderect(self.exit_portal.rect)):
            self._trigger_exit()

        # Update enemies and quiz collision
        for e in list(self.enemies):
            if not e.alive:
                continue
            e.update(dt, self.tilemap)
            # Quiz trigger on contact
            if (self.quiz_cooldown <= 0
                    and self.quiz_enemy is None
                    and not self.quiz.active
                    and self.player.hitbox.colliderect(e.hitbox)):
                self._start_quiz(e)

        # Update exit portal
        if self.exit_portal:
            self.exit_portal.update(dt)

        # Camera
        self.camera.center_on(self.player.hitbox)

        # HUD message timer
        if self.hud_msg_timer > 0:
            self.hud_msg_timer -= dt

        # Player death
        if not self.player.alive:
            self.game.change_state("game_over", win=False, score=self.total_score)

        # NPC proximity
        self.nearby_npc = None
        for npc in self.npcs:
            npc.update(dt)
            if npc.can_interact(self.player.hitbox):
                self.nearby_npc = npc
                break

        # Update dialogue (may be active for NPC lines)
        self.dialogue.update(dt)

    # ------------------------------------------------------------------
    def _start_quiz(self, enemy):
        """Pick a random unused question and start the quiz."""
        if not self.quiz_questions:
            # Refill
            self.quiz_questions = list(CHAPTER_QUESTIONS.get(self.chapter, []))
            self._used_questions = []

        if not self.quiz_questions:
            return  # No questions available

        q = random.choice(self.quiz_questions)
        self.quiz_questions.remove(q)
        self._used_questions.append(q)

        self.quiz_enemy = enemy
        self.quiz.start(q, chapter=self.chapter)

    # ------------------------------------------------------------------
    def _trigger_exit(self):
        """Show exit dialogue then transition."""
        if self.phase == "play":
            self.phase = "exit_scene"
            exit_scene = LEVELS[self.level_index].get("exit_scene")
            # Chapter 6 uses boss_defeated key
            if self.chapter == 6:
                exit_scene = (6, "boss_defeated")
            if exit_scene and exit_scene in STORY:
                self.dialogue.start(STORY[exit_scene],
                                    on_done=self._start_transition)
            else:
                self._start_transition()

    def _start_transition(self):
        self.transitioning    = True
        self.transition_timer = 1.5
        if self.snd_win:
            self.snd_win.play()

    def _do_transition(self):
        next_level = self.level_index + 1
        if next_level >= len(LEVELS):
            self.game.change_state("credits", win=True, score=self.total_score)
        else:
            self.game.change_state("gameplay",
                                   level=next_level,
                                   carry_score=self.total_score)

    # ==================================================================
    def draw(self, surface):
        # Game world area (above HUD)
        game_h = SCREEN_HEIGHT - HUD_HEIGHT
        game_surf = surface.subsurface(pygame.Rect(0, 0, SCREEN_WIDTH, game_h))

        # Tiles
        self.tilemap.draw(game_surf, self.camera)

        # Collectibles
        for c in self.collectibles:
            c.draw(game_surf, self.camera)

        # Exit portal
        if self.exit_portal:
            self.exit_portal.draw(game_surf, self.camera)

        # NPCs
        for npc in self.npcs:
            npc.draw(game_surf, self.camera)

        # Nearby NPC interaction hint
        if self.nearby_npc and not self.dialogue.active:
            hint = self.font_tiny.render("[SPACE] Talk", True, YELLOW)
            nx = SCREEN_WIDTH // 2 - hint.get_width() // 2
            game_surf.blit(hint, (nx, game_h - 30))

        # Enemies
        for e in self.enemies:
            if e.alive:
                e.draw(game_surf, self.camera)

        # Jamie
        self.jamie.draw(game_surf, self.camera)

        # Player
        self.player.draw(game_surf, self.camera)

        # Transition fade
        if self.transitioning:
            alpha = int(255 * (1 - self.transition_timer / 1.5))
            fade = pygame.Surface((SCREEN_WIDTH, game_h), pygame.SRCALPHA)
            fade.fill((200, 255, 220, min(255, alpha)))
            game_surf.blit(fade, (0, 0))

        # HUD
        self._draw_hud(surface)

        # Floating level/chapter message
        if self.hud_msg_timer > 0:
            alpha = min(255, int(self.hud_msg_timer * 180))
            msg = self.font_msg.render(self.hud_msg, True, YELLOW)
            msg.set_alpha(alpha)
            surface.blit(msg, (SCREEN_WIDTH // 2 - msg.get_width() // 2, 75))

        # Dialogue box (drawn over game world, below HUD)
        self.dialogue.draw(surface)

        # Quiz panel (full overlay)
        self.quiz.draw(surface)

        # Lock message on exit portal
        if (self.exit_portal and self.exit_portal.locked
                and self.collected_count > 0):
            need = self.required - self.collected_count
            if need > 0:
                lock_msg = self.font_tiny.render(
                    f"Collect {need} more element(s) to unlock the exit!",
                    True, (255, 220, 100)
                )
                surface.blit(lock_msg,
                             (SCREEN_WIDTH // 2 - lock_msg.get_width() // 2, 50))

    # ------------------------------------------------------------------
    def _draw_hud(self, surface):
        hud_rect = pygame.Rect(0, HUD_Y, SCREEN_WIDTH, HUD_HEIGHT)
        pygame.draw.rect(surface, (12, 18, 35), hud_rect)
        pygame.draw.line(surface, (60, 100, 160), (0, HUD_Y), (SCREEN_WIDTH, HUD_Y), 2)

        pad = 10
        cy  = HUD_Y + HUD_HEIGHT // 2

        # Hearts
        for i in range(self.player.max_health):
            hsurf = self.heart_full if i < self.player.health else self.heart_empty
            hy = cy - HEART_SIZE // 2
            surface.blit(hsurf, (pad + i * (HEART_SIZE + 3), hy))

        # Chapter name (center)
        chap = self.font_tiny.render(CHAPTER_NAMES[self.level_index], True, (180, 220, 255))
        surface.blit(chap, (SCREEN_WIDTH // 2 - chap.get_width() // 2,
                             HUD_Y + 4))

        # Score
        score_txt = self.font_hud.render(f"Score: {self.total_score}", True, YELLOW)
        surface.blit(score_txt, (SCREEN_WIDTH // 2 - score_txt.get_width() // 2,
                                  HUD_Y + 22))

        # Element counter (right side)
        icon_x = SCREEN_WIDTH - 200
        surface.blit(self.elem_icon, (icon_x, cy - 11))
        ctr_txt = self.font_hud.render(
            f"{self.collected_count}/{self.total_items} elements",
            True, (100, 220, 255)
        )
        surface.blit(ctr_txt, (icon_x + 26, cy - ctr_txt.get_height() // 2))

        # Total collected elements badge (far right)
        total_lbl = self.font_tiny.render(
            f"Total: {len(self.collected_elements)}",
            True, (160, 200, 160)
        )
        surface.blit(total_lbl, (SCREEN_WIDTH - total_lbl.get_width() - 6,
                                  HUD_Y + HUD_HEIGHT - total_lbl.get_height() - 3))
