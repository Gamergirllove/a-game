# Game Settings — Elements of Love
TITLE = "Elements of Love"
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Tile
TILE_SIZE = 32

# Map dimensions (in tiles)
MAP_WIDTH = 40
MAP_HEIGHT = 30

# Colors
BLACK       = (0, 0, 0)
WHITE       = (255, 255, 255)
GREEN       = (86, 170, 73)
DARK_GREEN  = (34, 85, 34)
BLUE        = (60, 120, 200)
BROWN       = (139, 90, 43)
YELLOW      = (255, 220, 50)
RED         = (220, 50, 50)
PINK        = (255, 150, 180)
PURPLE      = (160, 80, 200)
GRAY        = (120, 120, 120)
DARK_GRAY   = (60, 60, 60)
ORANGE      = (230, 130, 30)
TEAL        = (50, 180, 160)
BG_COLOR    = (20, 20, 30)
LIGHT_BLUE  = (180, 220, 255)
LOVE_PINK   = (255, 100, 160)
CHEM_TEAL   = (40, 200, 180)

# Player
PLAYER_SPEED    = 180   # pixels per second
PLAYER_HEALTH   = 5
PLAYER_INVINCIBLE_TIME = 1.5  # seconds after being hit

# Enemy
ENEMY_SPEED     = 55
ENEMY_PATROL_DIST = 96  # pixels

# Collectible
COLLECT_SCORE   = 10
FRESH_HERB_SCORE = 25
ELEMENT_SCORE   = 50

# Chapters / Levels
LEVEL_COUNT = 6
CHAPTER_NAMES = [
    "Chapter 1: Matter Meadow",
    "Chapter 2: Atomic Forest",
    "Chapter 3: Periodic Plains",
    "Chapter 4: Bond Bay",
    "Chapter 5: Reaction Ruins",
    "Chapter 6: Acid/Base Kingdom",
]

# UI
HUD_HEIGHT = 56
HEART_SIZE = 28
FONT_SIZE_LARGE  = 48
FONT_SIZE_MEDIUM = 32
FONT_SIZE_SMALL  = 20
FONT_SIZE_TINY   = 15

# Dialogue
DIALOGUE_BOX_HEIGHT = 130
DIALOGUE_SPEED = 0.03   # seconds per character

# Quiz
QUIZ_WRONG_DAMAGE = 1
QUIZ_CORRECT_HEAL = 0   # no heal, just no damage

# NPC tile code
TILE_NPC  = 9

# Elements collectible (for HUD counter)
ELEMENTS_NEEDED = 3   # per chapter to unlock exit
