import pygame
import random
from settings import *


class Tile:
    def __init__(self, tile_type, row, col):
        self.tile_type = tile_type
        self.row = row
        self.col = col
        self.x = col * TILE_SIZE
        self.y = row * TILE_SIZE
        self.rect      = pygame.Rect(self.x, self.y, TILE_SIZE, TILE_SIZE)
        self.solid     = tile_type in (TILE_STONE, TILE_TREE)
        self.highlight  = False   # acende quando está no alcance do jogador

        # Vida do recurso (quantas vezes pode ser coletado)
        if tile_type == TILE_TREE:
            self.hp = 3
        elif tile_type == TILE_STONE:
            self.hp = 4
        else:
            self.hp = 0

    # ------------------------------------------------------------------ draw
    def draw(self, surface, camera):
        sx = self.x - camera.x
        sy = self.y - camera.y

        if not (-TILE_SIZE < sx < SCREEN_WIDTH and -TILE_SIZE < sy < SCREEN_HEIGHT):
            return

        # Base de grama sempre embaixo
        pygame.draw.rect(surface, GREEN, (sx, sy, TILE_SIZE, TILE_SIZE))
        pygame.draw.rect(surface, DARK_GREEN, (sx, sy, TILE_SIZE, TILE_SIZE), 1)

        if self.tile_type == TILE_STONE:
            color = GRAY if self.hp > 2 else (160, 160, 160)
            pygame.draw.rect(surface, color, (sx+4, sy+4, TILE_SIZE-8, TILE_SIZE-8))
            pygame.draw.rect(surface, DARK_GRAY, (sx+4, sy+4, TILE_SIZE-8, TILE_SIZE-8), 1)

        elif self.tile_type == TILE_TREE:
            # Tronco
            pygame.draw.rect(surface, BROWN, (sx + TILE_SIZE//2 - 4, sy + TILE_SIZE//2, 8, TILE_SIZE//2 - 4))
            # Copa (fica menor conforme o hp cai)
            radius = max(6, (TILE_SIZE//2 - 4) * self.hp // 3)
            pygame.draw.circle(surface, DARK_GREEN, (sx + TILE_SIZE//2, sy + TILE_SIZE//2 - 2), radius)

        # Highlight de alcance
        if self.highlight:
            hl = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            hl.fill((255, 255, 100, 60))
            surface.blit(hl, (sx, sy))
            pygame.draw.rect(surface, YELLOW, (sx, sy, TILE_SIZE, TILE_SIZE), 2)


class World:
    def __init__(self):
        self.tiles = []
        self._generate()

    def _generate(self):
        random.seed(42)
        for row in range(WORLD_ROWS):
            for col in range(WORLD_COLS):
                if row == 0 or row == WORLD_ROWS-1 or col == 0 or col == WORLD_COLS-1:
                    tile_type = TILE_STONE
                else:
                    roll = random.random()
                    if roll < 0.08:
                        tile_type = TILE_STONE
                    elif roll < 0.20:
                        tile_type = TILE_TREE
                    else:
                        tile_type = TILE_GRASS
                self.tiles.append(Tile(tile_type, row, col))

    # ------------------------------------------------------------------ coleta
    def get_tile_at(self, row, col):
        idx = row * WORLD_COLS + col
        if 0 <= idx < len(self.tiles):
            return self.tiles[idx]
        return None

    def update_highlights(self, player_rect):
        """Marca o tile sólido mais próximo do jogador dentro do alcance."""
        px = player_rect.centerx
        py = player_rect.centery

        closest      = None
        closest_dist = COLLECT_RANGE

        for tile in self.tiles:
            if not tile.solid:
                tile.highlight = False
                continue
            dist = ((tile.rect.centerx - px)**2 + (tile.rect.centery - py)**2) ** 0.5
            if dist < closest_dist:
                closest_dist = dist
                closest      = tile

        for tile in self.tiles:
            tile.highlight = (tile is closest)

        return closest  # retorna o tile em destaque (ou None)

    def harvest(self, tile, inventory):
        """Coleta recursos de um tile. Remove-o quando HP chega a 0."""
        if tile is None or not tile.solid:
            return

        if tile.tile_type == TILE_TREE:
            inventory.add(RESOURCE_WOOD, 1)
        elif tile.tile_type == TILE_STONE:
            inventory.add(RESOURCE_STONE, 1)

        tile.hp -= 1

        if tile.hp <= 0:
            # Vira grama
            tile.tile_type = TILE_GRASS
            tile.solid     = False
            tile.highlight = False
            tile.hp        = 0

    # ------------------------------------------------------------------ draw
    def draw(self, surface, camera):
        for tile in self.tiles:
            tile.draw(surface, camera)