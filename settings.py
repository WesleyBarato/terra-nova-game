# Configurações gerais do jogo
TITLE = "Terra Nova"

# Tela
SCREEN_WIDTH  = 1280
SCREEN_HEIGHT = 720
FPS           = 60

# Tiles
TILE_SIZE  = 48
WORLD_COLS = 50
WORLD_ROWS = 50

# Tipos de tile
TILE_GRASS = 0
TILE_STONE = 1
TILE_TREE  = 2

# Jogador
PLAYER_SPEED      = 3
PLAYER_SIZE       = 36
PLAYER_ANIM_DELAY = 8
PLAYER_MAX_HP     = 100
PLAYER_MAX_HUNGER = 100

# Fome: perde 1 ponto a cada N frames
HUNGER_DRAIN_RATE = 300   # ~5 segundos por ponto
# Fome zerada: perde HP a cada N frames
STARVE_RATE       = 180

# Coleta
COLLECT_RANGE = 64

# Recursos
RESOURCE_WOOD  = "madeira"
RESOURCE_STONE = "pedra"

# Itens craftáveis
ITEM_CAMPFIRE   = "fogueira"
ITEM_WORKBENCH  = "bancada"
ITEM_STONE_AXE  = "machado de pedra"
ITEM_STONE_PICK = "picareta de pedra"
ITEM_WALL       = "parede"

# Receitas
RECIPES = {
    ITEM_CAMPFIRE:   {RESOURCE_WOOD: 5},
    ITEM_WORKBENCH:  {RESOURCE_WOOD: 8, RESOURCE_STONE: 4},
    ITEM_STONE_AXE:  {RESOURCE_WOOD: 3, RESOURCE_STONE: 5},
    ITEM_STONE_PICK: {RESOURCE_WOOD: 3, RESOURCE_STONE: 6},
    ITEM_WALL:       {RESOURCE_STONE: 4},
}

ITEM_DESC = {
    ITEM_CAMPFIRE:   "Ilumina a noite e mantém o calor.",
    ITEM_WORKBENCH:  "Permite crafts mais avançados.",
    ITEM_STONE_AXE:  "Coleta madeira mais rápido.",
    ITEM_STONE_PICK: "Coleta pedra mais rápido.",
    ITEM_WALL:       "Proteção contra o mundo hostil.",
}

# Inventário
INV_COLS      = 6
INV_ROWS      = 3
INV_SLOT_SIZE = 64
INV_PADDING   = 8

# Ciclo dia/noite
DAY_DURATION   = 3600   # frames por dia completo (~60s)
SUNRISE_FRAC   = 0.20   # fração do dia em que amanhece
SUNSET_FRAC    = 0.70   # fração do dia em que anoitece

# Save
SAVE_FILE = "savegame.json"

# Cores
BLACK      = (0,   0,   0)
WHITE      = (255, 255, 255)
GREEN      = (34,  139, 34)
DARK_GREEN = (20,  100, 20)
GRAY       = (110, 110, 110)
DARK_GRAY  = (60,  60,  60)
BROWN      = (80,  50,  20)
DARK_BROWN = (50,  30,  10)
YELLOW     = (255, 220,  50)
ORANGE     = (220, 130,  30)
RED        = (180,  40,  40)