"""
Level definitions for Elements of Love — 6 chemistry-themed chapters.

Tile codes:
  0 = grass         (walkable)
  1 = tree/wall     (solid)
  2 = water         (solid)
  3 = dirt path     (walkable)
  4 = element spawn (walkable — collectible item)
  5 = enemy spawn   (walkable)
  6 = exit portal   (walkable)
  7 = stone wall    (solid)
  8 = tall grass    (walkable — slows slightly)
  9 = NPC spawn     (walkable)
"""

T = 1   # tree/wall
W = 2   # water
D = 3   # dirt path
F = 4   # element/collectible spawn
E = 5   # enemy spawn
X = 6   # exit portal
S = 7   # stone wall
G = 8   # tall grass
N = 9   # NPC spawn

# -----------------------------------------------------------------------
# Chapter 1 — Matter Meadow
# States of matter, physical vs chemical changes
# -----------------------------------------------------------------------
LEVEL_1 = {
    "name": "Matter Meadow",
    "chapter": 1,
    "player_start": (2, 2),
    "required_items": 4,
    "enemy_types": {
        (13, 4): "slime", (8, 9): "slime", (18, 11): "slime",
        (5, 12): "slime",
    },
    "npc_positions": [
        (4, 1, "teacher", "teacher_roam"),
        (22, 2, "student", "student_npc_1"),
    ],
    "intro_scene": (1, "intro"),
    "exit_scene":  (1, "exit"),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,0,0,D,N,0,T,0,0,0,0,0,0,T,0,0,0,0,0,0,0,0,N,0,T],
        [T,0,0,D,D,0,T,0,F,0,0,F,0,T,0,0,0,F,0,0,0,0,0,0,T],
        [T,0,D,D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,G,G,G,0,0,T],
        [T,0,D,0,0,G,G,G,0,0,T,T,0,E,0,0,F,0,0,G,G,G,0,0,T],
        [T,0,D,0,G,G,0,0,0,0,T,T,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,T,T,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,0,0,T,T,T,0,0,0,0,0,0,0,0,0,0,W,W,W,0,0,T],
        [T,0,F,0,0,0,T,0,T,0,0,0,0,0,0,0,0,0,0,W,W,W,0,0,T],
        [T,0,0,0,0,0,T,0,T,0,0,0,0,0,F,0,0,0,0,W,0,W,0,0,T],
        [T,0,0,0,0,0,T,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,G,G,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,G,G,0,E,0,0,0,0,0,0,0,0,0,0,0,0,E,0,0,0,0,X,T],
        [T,0,0,0,0,0,0,0,0,0,0,S,S,S,S,0,0,0,0,0,0,0,0,0,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

# -----------------------------------------------------------------------
# Chapter 2 — Atomic Forest
# Atomic structure: protons, neutrons, electrons
# -----------------------------------------------------------------------
LEVEL_2 = {
    "name": "Atomic Forest",
    "chapter": 2,
    "player_start": (1, 1),
    "required_items": 5,
    "enemy_types": {
        (5, 3): "bee", (10, 5): "bee", (15, 3): "slime",
        (20, 8): "bug", (8, 11): "bee",
    },
    "npc_positions": [
        (12, 1, "teacher", "teacher_roam"),
        (22, 12, "student", "student_npc_2"),
    ],
    "intro_scene": (2, "intro"),
    "exit_scene":  (2, "exit"),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,N,0,0,0,0,0,0,0,0,F,0,0,T],
        [T,0,T,T,0,0,0,T,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,T,0,0,F,E,0,0,0,0,S,S,0,0,E,0,0,F,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,S,0,S,0,0,0,0,0,0,0,T,T,0,T],
        [T,0,0,G,G,G,0,0,0,0,E,0,0,0,0,0,0,0,0,0,0,T,0,0,T],
        [T,F,0,G,0,0,0,W,W,W,W,W,0,0,0,0,0,F,0,0,0,T,0,0,T],
        [T,0,0,0,0,0,0,W,0,0,0,W,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,W,0,0,0,W,0,0,0,0,0,0,0,0,E,0,0,0,T],
        [T,0,F,0,0,0,0,W,W,W,W,W,0,0,0,F,0,0,0,0,0,0,0,F,T],
        [T,0,0,0,T,T,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,T,0,0,0,E,0,0,0,0,0,0,0,0,0,0,0,F,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,G,G,G,G,0,0,0,0,0,0,N,X,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

# -----------------------------------------------------------------------
# Chapter 3 — Periodic Plains
# Periodic table, element groups, properties
# -----------------------------------------------------------------------
LEVEL_3 = {
    "name": "Periodic Plains",
    "chapter": 3,
    "player_start": (1, 1),
    "required_items": 6,
    "enemy_types": {
        (4, 3): "bug", (10, 2): "bee", (18, 4): "bug",
        (6, 7): "slime", (12, 7): "bug", (20, 7): "bee",
        (4, 10): "bug",
    },
    "npc_positions": [
        (2, 11, "teacher", "teacher_roam"),
    ],
    "intro_scene": (3, "intro"),
    "exit_scene":  (3, "exit"),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,0,0,F,0,T,0,0,0,0,0,0,F,0,0,0,0,0,F,0,0,0,0,0,T],
        [T,0,T,T,0,T,0,S,S,S,0,0,0,0,0,W,W,0,0,0,T,T,T,0,T],
        [T,0,0,0,E,0,0,S,0,0,0,F,0,0,0,W,W,0,0,F,0,0,0,0,T],
        [T,0,0,0,0,0,0,S,S,S,0,0,0,0,0,0,0,0,E,0,0,0,0,0,T],
        [T,F,0,0,T,0,0,0,0,0,0,0,0,G,G,G,G,0,0,0,0,0,F,0,T],
        [T,0,0,0,T,T,0,0,0,F,0,0,0,G,0,0,G,0,0,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,E,G,0,0,G,0,0,0,E,0,0,0,T],
        [T,0,0,0,0,0,W,W,W,0,0,0,0,G,G,G,G,0,0,0,0,0,0,0,T],
        [T,0,F,0,0,0,W,0,W,0,F,0,0,0,0,0,0,0,0,F,0,0,0,0,T],
        [T,0,0,0,E,0,W,W,W,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,N,0,0,0,0,0,0,0,0,0,0,F,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,F,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,X,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

# -----------------------------------------------------------------------
# Chapter 4 — Bond Bay
# Ionic and covalent bonds, valence electrons
# -----------------------------------------------------------------------
LEVEL_4 = {
    "name": "Bond Bay",
    "chapter": 4,
    "player_start": (2, 2),
    "required_items": 5,
    "enemy_types": {
        (8, 4):  "bee",
        (14, 6): "bug",
        (20, 4): "slime",
        (6, 10): "bug",
        (18, 10):"slime",
        (12, 12):"bee",
    },
    "npc_positions": [
        (22, 1, "teacher", "teacher_roam"),
    ],
    "intro_scene": (4, "intro"),
    "exit_scene":  (4, "exit"),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,N,0,T],
        [T,0,0,D,D,D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,D,D,0,0,F,0,0,0,T,T,0,0,0,F,0,0,T,T,0,0,F,0,T],
        [T,0,D,0,0,0,0,0,E,0,T,T,0,0,0,0,0,0,T,T,0,E,0,0,T],
        [T,0,0,0,0,F,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,T,T,0,0,0,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,0,0,0,0,0,T],
        [T,0,0,0,W,0,0,0,0,0,0,0,0,0,0,0,0,0,W,0,0,0,0,0,T],
        [T,0,F,0,W,0,0,0,0,0,F,0,0,0,0,0,F,0,W,0,F,0,0,0,T],
        [T,0,0,0,W,0,E,0,0,0,0,0,0,0,0,0,0,0,W,0,E,0,0,0,T],
        [T,0,0,0,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,0,0,0,X,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

# -----------------------------------------------------------------------
# Chapter 5 — Reaction Ruins
# Types of chemical reactions, balancing equations
# -----------------------------------------------------------------------
LEVEL_5 = {
    "name": "Reaction Ruins",
    "chapter": 5,
    "player_start": (1, 1),
    "required_items": 6,
    "enemy_types": {
        (5, 4):  "bug",
        (10, 3): "slime",
        (16, 4): "bug",
        (20, 7): "bee",
        (8, 9):  "slime",
        (14, 11):"bug",
        (3, 11): "bee",
        (22, 11):"slime",
    },
    "npc_positions": [],
    "intro_scene": (5, "intro"),
    "exit_scene":  (5, "exit"),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,0,0,0,0,0,S,S,0,0,0,0,0,S,S,0,0,0,0,0,S,S,0,0,T],
        [T,0,0,F,0,0,S,0,0,F,0,0,0,S,0,0,F,0,0,0,S,0,0,F,T],
        [T,0,0,0,0,0,0,0,E,0,0,0,0,0,0,E,0,0,0,0,0,0,0,0,T],
        [T,0,0,0,E,0,0,0,0,0,S,S,S,0,0,0,E,0,0,0,0,0,0,0,T],
        [T,S,S,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,S,S,0,T],
        [T,0,0,0,F,0,0,0,0,0,0,0,0,0,0,0,0,0,F,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,E,0,0,0,T],
        [T,0,F,0,0,0,0,0,E,0,0,0,F,0,0,0,0,0,0,0,0,0,F,0,T],
        [T,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,S,0,0,0,0,0,0,0,0,S,S,S,0,0,0,0,0,0,0,0,0,0,S,T],
        [T,0,0,E,0,0,0,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,E,0,T],
        [T,F,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,X,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

# -----------------------------------------------------------------------
# Chapter 6 — Acid/Base Kingdom (Boss Level)
# pH scale, acids/bases, neutralization
# -----------------------------------------------------------------------
LEVEL_6 = {
    "name": "Acid/Base Kingdom",
    "chapter": 6,
    "player_start": (2, 6),
    "required_items": 5,
    "enemy_types": {
        (6, 3):  "bug",
        (12, 2): "slime",
        (18, 3): "bug",
        (8, 6):  "bee",
        (16, 6): "bee",
        (5, 10): "bug",
        (12, 10):"slime",
        (20, 10):"bug",
        (12, 7): "bug",   # mini-boss position
    },
    "npc_positions": [],
    "intro_scene": (6, "intro"),
    "exit_scene":  (6, "boss_defeated"),
    "boss_pos": (12, 7),
    "grid": [
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
        [T,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,T],
        [T,S,0,0,0,0,E,0,0,0,0,0,E,0,0,0,0,0,E,0,0,0,0,S,T],
        [T,S,0,F,0,E,0,0,0,0,F,0,0,0,0,F,0,0,0,E,0,F,0,S,T],
        [T,S,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,S,T],
        [T,S,S,S,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,S,S,S,T],
        [T,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,T],
        [T,0,0,0,0,0,0,0,0,0,0,0,E,0,0,0,0,0,0,0,0,0,0,0,T],
        [T,0,F,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,F,0,0,0,T],
        [T,S,S,S,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,S,S,S,T],
        [T,S,0,0,0,E,0,0,0,0,F,0,E,0,0,F,0,0,0,E,0,0,0,S,T],
        [T,S,0,F,0,0,0,0,0,0,0,0,0,0,0,0,0,0,F,0,0,F,0,S,T],
        [T,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,S,X,S,T],
        [T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T,T],
    ],
}

LEVELS = [LEVEL_1, LEVEL_2, LEVEL_3, LEVEL_4, LEVEL_5, LEVEL_6]
