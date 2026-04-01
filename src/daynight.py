import pygame
from settings import *


class DayNight:
    def __init__(self):
        self.time  = 0          # frame atual dentro do dia
        self.day   = 1          # número do dia

    @property
    def fraction(self):
        return self.time / DAY_DURATION

    @property
    def is_night(self):
        f = self.fraction
        return f < SUNRISE_FRAC or f > SUNSET_FRAC

    @property
    def darkness(self):
        """
        Retorna um valor 0‥200 que indica quanta escuridão aplicar.
        0 = pleno dia, 200 = meia-noite.
        """
        f = self.fraction

        # Amanhecer: SUNRISE_FRAC-0.08 → SUNRISE_FRAC
        dawn_start = SUNRISE_FRAC - 0.08
        # Anoitecer: SUNSET_FRAC → SUNSET_FRAC+0.08
        dusk_end   = SUNSET_FRAC  + 0.08

        if f < dawn_start:
            return 200                          # noite total
        elif f < SUNRISE_FRAC:
            t = (f - dawn_start) / 0.08
            return int(200 * (1 - t))           # clareando
        elif f < SUNSET_FRAC:
            return 0                            # dia
        elif f < dusk_end:
            t = (f - SUNSET_FRAC) / 0.08
            return int(200 * t)                 # escurecendo
        else:
            return 200                          # noite total

    @property
    def sky_color(self):
        """Cor de fundo do céu/vinheta baseada na hora."""
        d = self.darkness
        # De preto (noite) para um azul escuro (crepúsculo) para nada (dia)
        if d == 0:
            return None
        night_blue = (10, 10, 40)
        r = int(night_blue[0] * d / 200)
        g = int(night_blue[1] * d / 200)
        b = int(night_blue[2] * d / 200)
        return (r, g, b)

    @property
    def time_label(self):
        """Hora do dia no formato HH:MM."""
        minutes_total = int(self.fraction * 24 * 60)
        h = minutes_total // 60
        m = minutes_total % 60
        return f"{h:02d}:{m:02d}"

    def update(self):
        self.time += 1
        if self.time >= DAY_DURATION:
            self.time = 0
            self.day += 1

    def draw_overlay(self, surface):
        """Aplica camada escura sobre o mundo durante a noite."""
        d = self.darkness
        if d == 0:
            return
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 10, 40, d))
        surface.blit(overlay, (0, 0))
