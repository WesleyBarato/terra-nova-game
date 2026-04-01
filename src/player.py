import pygame
from settings import *


def _draw_player_frame(surface, x, y, direction, frame, size):
    s = size
    h = s

    # --- Pernas ---
    leg_color = (60, 90, 160)
    if direction in ('down', 'up'):
        if frame == 0:
            pygame.draw.rect(surface, leg_color, (x + s//2 - 9, y + h - 14, 7, 10))
            pygame.draw.rect(surface, leg_color, (x + s//2 + 2,  y + h - 10, 7, 6))
        else:
            pygame.draw.rect(surface, leg_color, (x + s//2 - 9, y + h - 10, 7, 6))
            pygame.draw.rect(surface, leg_color, (x + s//2 + 2,  y + h - 14, 7, 10))
    else:
        if frame == 0:
            pygame.draw.rect(surface, leg_color, (x + s//2 - 7, y + h - 14, 7, 10))
            pygame.draw.rect(surface, leg_color, (x + s//2 + 1,  y + h - 10, 7, 6))
        else:
            pygame.draw.rect(surface, leg_color, (x + s//2 - 7, y + h - 10, 7, 6))
            pygame.draw.rect(surface, leg_color, (x + s//2 + 1,  y + h - 14, 7, 10))

    # --- Corpo (fica mais vermelho com HP baixo) ---
    body_color = (200, 80, 50)
    pygame.draw.rect(surface, body_color,
                     (x + s//2 - 10, y + h - 28, 20, 16), border_radius=3)

    # --- Braços ---
    arm_color = (200, 80, 50)
    if direction in ('down', 'up'):
        offset = 3 if frame == 0 else -3
        pygame.draw.rect(surface, arm_color,
                         (x + s//2 - 16, y + h - 26 + offset, 6, 10), border_radius=2)
        pygame.draw.rect(surface, arm_color,
                         (x + s//2 + 10, y + h - 26 - offset, 6, 10), border_radius=2)
    else:
        pygame.draw.rect(surface, arm_color,
                         (x + s//2 - 16, y + h - 26, 6, 10), border_radius=2)
        pygame.draw.rect(surface, arm_color,
                         (x + s//2 + 10, y + h - 26, 6, 10), border_radius=2)

    # --- Cabeça ---
    skin_color = (240, 195, 145)
    pygame.draw.rect(surface, skin_color,
                     (x + s//2 - 10, y + h - 44, 20, 18), border_radius=5)
    pygame.draw.rect(surface, (80, 50, 20),
                     (x + s//2 - 10, y + h - 44, 20, 6),  border_radius=5)

    eye_color = (30, 30, 30)
    if direction == 'down':
        pygame.draw.circle(surface, eye_color, (x + s//2 - 4, y + h - 32), 2)
        pygame.draw.circle(surface, eye_color, (x + s//2 + 4, y + h - 32), 2)
    elif direction == 'left':
        pygame.draw.circle(surface, eye_color, (x + s//2 - 6, y + h - 32), 2)
    elif direction == 'right':
        pygame.draw.circle(surface, eye_color, (x + s//2 + 6, y + h - 32), 2)


class Player:
    def __init__(self, world_tiles):
        self.speed      = PLAYER_SPEED
        self.direction  = 'down'
        self.moving     = False
        self.anim_frame = 0
        self.anim_timer = 0

        # Stats de sobrevivência
        self.hp           = float(PLAYER_MAX_HP)
        self.hunger       = float(PLAYER_MAX_HUNGER)
        self.hunger_timer = 0
        self.starve_timer = 0
        self.alive        = True

        self.solid_rects = [t.rect for t in world_tiles if t.solid]

        spawn_x, spawn_y = self._find_spawn(world_tiles)
        self.rect = pygame.Rect(spawn_x, spawn_y, PLAYER_SIZE, PLAYER_SIZE)

    # ---------------------------------------------------------------- spawn
    def _find_spawn(self, world_tiles):
        grass_tiles = [t for t in world_tiles if t.tile_type == TILE_GRASS]
        center_col  = WORLD_COLS // 2
        center_row  = WORLD_ROWS // 2
        grass_tiles.sort(
            key=lambda t: abs(t.col - center_col) + abs(t.row - center_row))
        for tile in grass_tiles:
            candidate = pygame.Rect(
                tile.x + (TILE_SIZE - PLAYER_SIZE) // 2,
                tile.y + (TILE_SIZE - PLAYER_SIZE) // 2,
                PLAYER_SIZE, PLAYER_SIZE)
            if not any(candidate.colliderect(r) for r in self.solid_rects):
                return candidate.x, candidate.y
        return (WORLD_COLS // 2) * TILE_SIZE, (WORLD_ROWS // 2) * TILE_SIZE

    # ---------------------------------------------------------------- colisão
    def _collides(self, rect):
        return any(rect.colliderect(r) for r in self.solid_rects)

    def _move_axis(self, dx, dy):
        if dx != 0:
            nr = self.rect.move(dx, 0)
            if not self._collides(nr):
                self.rect = nr
        if dy != 0:
            nr = self.rect.move(0, dy)
            if not self._collides(nr):
                self.rect = nr
        self.rect.x = max(0, min(self.rect.x, WORLD_COLS * TILE_SIZE - PLAYER_SIZE))
        self.rect.y = max(0, min(self.rect.y, WORLD_ROWS * TILE_SIZE - PLAYER_SIZE))

    # ---------------------------------------------------------------- stats
    def _update_survival(self):
        # Drena fome
        self.hunger_timer += 1
        if self.hunger_timer >= HUNGER_DRAIN_RATE:
            self.hunger_timer = 0
            self.hunger = max(0, self.hunger - 1)

        # Sem fome → perde HP
        if self.hunger <= 0:
            self.starve_timer += 1
            if self.starve_timer >= STARVE_RATE:
                self.starve_timer = 0
                self.hp = max(0, self.hp - 1)
        else:
            self.starve_timer = 0

        if self.hp <= 0:
            self.alive = False

    # ---------------------------------------------------------------- update
    def update(self):
        if not self.alive:
            return

        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy = -self.speed; self.direction = 'up'
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy =  self.speed; self.direction = 'down'
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -self.speed; self.direction = 'left'
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx =  self.speed; self.direction = 'right'

        self.moving = dx != 0 or dy != 0
        self._move_axis(dx, dy)

        if self.moving:
            self.anim_timer += 1
            if self.anim_timer >= PLAYER_ANIM_DELAY:
                self.anim_timer = 0
                self.anim_frame = 1 - self.anim_frame
        else:
            self.anim_frame = 0

        self._update_survival()

    # ---------------------------------------------------------------- draw
    def draw(self, surface, camera):
        sx = self.rect.x - camera.x
        sy = self.rect.y - camera.y
        _draw_player_frame(surface, sx, sy,
                           self.direction, self.anim_frame, PLAYER_SIZE)