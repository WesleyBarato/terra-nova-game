from settings import *


class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.world_width  = WORLD_COLS * TILE_SIZE
        self.world_height = WORLD_ROWS * TILE_SIZE

    def follow(self, target):
        # Centraliza a câmera no alvo
        self.x = target.rect.centerx - SCREEN_WIDTH  // 2
        self.y = target.rect.centery - SCREEN_HEIGHT // 2

        # Impede a câmera de sair do mundo
        self.x = max(0, min(self.x, self.world_width  - SCREEN_WIDTH))
        self.y = max(0, min(self.y, self.world_height - SCREEN_HEIGHT))
