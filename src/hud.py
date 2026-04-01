import pygame
from settings import *


def _bar(surface, x, y, w, h, value, maximum, color_full, color_bg=(50, 50, 50)):
    pygame.draw.rect(surface, color_bg, (x, y, w, h), border_radius=4)
    filled = int(w * max(0, value) / maximum)
    if filled > 0:
        pygame.draw.rect(surface, color_full, (x, y, filled, h), border_radius=4)
    pygame.draw.rect(surface, GRAY, (x, y, w, h), 1, border_radius=4)


class HUD:
    def __init__(self):
        self.font     = pygame.font.SysFont(None, 24)
        self.font_lg  = pygame.font.SysFont(None, 28)

    def draw(self, surface, player, daynight):
        self._draw_vitals(surface, player)
        self._draw_clock(surface, daynight)

    def _draw_vitals(self, surface, player):
        bx = 14
        by = 14
        bw = 160
        bh = 14

        # Vida
        hp_icon = self.font.render("♥", True, (220, 60, 60))
        surface.blit(hp_icon, (bx, by - 1))
        _bar(surface, bx + 22, by, bw, bh,
             player.hp, PLAYER_MAX_HP,
             (200, 50, 50))
        hp_txt = self.font.render(f"{int(player.hp)}/{PLAYER_MAX_HP}", True, WHITE)
        surface.blit(hp_txt, (bx + 22 + bw + 6, by))

        # Fome
        hunger_icon = self.font.render("🍖", True, (210, 140, 40))
        surface.blit(hunger_icon, (bx, by + 22))
        _bar(surface, bx + 22, by + 22, bw, bh,
             player.hunger, PLAYER_MAX_HUNGER,
             (190, 130, 30))
        hu_txt = self.font.render(f"{int(player.hunger)}/{PLAYER_MAX_HUNGER}", True, WHITE)
        surface.blit(hu_txt, (bx + 22 + bw + 6, by + 22))

        # Aviso de fome crítica
        if player.hunger <= 10:
            warn = self.font_lg.render("⚠ Com fome!", True, (255, 180, 0))
            surface.blit(warn, (SCREEN_WIDTH // 2 - warn.get_width() // 2, 60))

        # Aviso de HP crítico
        if player.hp <= 20:
            warn2 = self.font_lg.render("⚠ HP crítico!", True, (255, 60, 60))
            surface.blit(warn2, (SCREEN_WIDTH // 2 - warn2.get_width() // 2, 88))

    def _draw_clock(self, surface, daynight):
        # Canto superior direito: dia + hora
        label   = f"Dia {daynight.day}  {daynight.time_label}"
        txt     = self.font_lg.render(label, True, YELLOW if daynight.is_night else WHITE)

        # Ícone sol/lua
        icon = "🌙" if daynight.is_night else "☀"
        icon_surf = self.font_lg.render(icon, True, WHITE)

        tx = SCREEN_WIDTH - txt.get_width() - 14
        ty = 14
        surface.blit(icon_surf, (tx - icon_surf.get_width() - 6, ty))
        surface.blit(txt, (tx, ty))
