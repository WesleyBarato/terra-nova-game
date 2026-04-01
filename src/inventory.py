import pygame
from settings import *

# Ícone de cada recurso desenhado com primitivas
RESOURCE_COLORS = {
    RESOURCE_WOOD:  BROWN,
    RESOURCE_STONE: GRAY,
}

RESOURCE_LABELS = {
    RESOURCE_WOOD:  "Mad",
    RESOURCE_STONE: "Ped",
}


def draw_resource_icon(surface, resource, cx, cy, size=28):
    """Desenha um ícone simples do recurso centrado em (cx, cy)."""
    h = size // 2
    if resource == RESOURCE_WOOD:
        # Tronco
        pygame.draw.rect(surface, BROWN,      (cx - 5, cy - h, 10, size), border_radius=2)
        pygame.draw.circle(surface, DARK_GREEN, (cx, cy - h + 2), 12)
    elif resource == RESOURCE_STONE:
        # Pedra hexagonal simplificada
        pygame.draw.circle(surface, GRAY,     (cx, cy), 13)
        pygame.draw.circle(surface, DARK_GRAY,(cx, cy), 13, 2)
        pygame.draw.circle(surface, (150,150,150), (cx - 4, cy - 4), 4)


class Slot:
    def __init__(self, index):
        self.index    = index
        self.resource = None   # nome do recurso
        self.amount   = 0

    def is_empty(self):
        return self.resource is None or self.amount == 0

    def add(self, resource, amount):
        if self.resource is None:
            self.resource = resource
        if self.resource == resource:
            self.amount += amount
            return True
        return False

    def remove(self, amount=1):
        self.amount -= amount
        if self.amount <= 0:
            self.resource = None
            self.amount   = 0


class Inventory:
    def __init__(self):
        self.slots         = [Slot(i) for i in range(INV_COLS * INV_ROWS)]
        self.open          = False
        self.notifications = []

    # ------------------------------------------------------------------ api
    def add(self, resource, amount=1):
        # Tenta empilhar em slot existente do mesmo recurso
        for slot in self.slots:
            if slot.resource == resource:
                slot.add(resource, amount)
                self._notify(f"+{amount} {resource}")
                return
        # Slot vazio
        for slot in self.slots:
            if slot.is_empty():
                slot.add(resource, amount)
                self._notify(f"+{amount} {resource}")
                return

    def count(self, resource):
        return sum(s.amount for s in self.slots if s.resource == resource)

    def remove(self, resource, amount):
        """Remove 'amount' unidades do recurso. Retorna True se conseguiu."""
        if self.count(resource) < amount:
            return False
        remaining = amount
        for slot in self.slots:
            if slot.resource == resource and remaining > 0:
                take = min(slot.amount, remaining)
                slot.remove(take)
                remaining -= take
        return True

    def toggle(self):
        self.open = not self.open

    # ------------------------------------------------------------------ notify
    def _notify(self, text):
        self.notifications.append({"text": text, "timer": 90, "alpha": 255})

    def update(self):
        for n in self.notifications:
            n["timer"] -= 1
            n["alpha"]  = int(255 * n["timer"] / 90)
        self.notifications = [n for n in self.notifications if n["timer"] > 0]

    # ------------------------------------------------------------------ draw
    def draw(self, surface):
        self._draw_hotbar(surface)
        if self.open:
            self._draw_panel(surface)
        self._draw_notifications(surface)

    def _slot_rect(self, col, row, origin_x, origin_y):
        x = origin_x + col * (INV_SLOT_SIZE + INV_PADDING)
        y = origin_y + row * (INV_SLOT_SIZE + INV_PADDING)
        return pygame.Rect(x, y, INV_SLOT_SIZE, INV_SLOT_SIZE)

    def _draw_hotbar(self, surface):
        """Primeira linha do inventário sempre visível na base da tela."""
        font  = pygame.font.SysFont(None, 20)
        total_w = INV_COLS * (INV_SLOT_SIZE + INV_PADDING) - INV_PADDING
        ox    = SCREEN_WIDTH  // 2 - total_w // 2
        oy    = SCREEN_HEIGHT - INV_SLOT_SIZE - 12

        # Fundo da hotbar
        bg = pygame.Surface((total_w + INV_PADDING, INV_SLOT_SIZE + INV_PADDING), pygame.SRCALPHA)
        bg.fill((0, 0, 0, 160))
        surface.blit(bg, (ox - INV_PADDING//2, oy - INV_PADDING//2))

        for col in range(INV_COLS):
            slot = self.slots[col]
            rect = self._slot_rect(col, 0, ox, oy)

            # Slot bg
            pygame.draw.rect(surface, DARK_BROWN, rect, border_radius=6)
            pygame.draw.rect(surface, GRAY,       rect, 2, border_radius=6)

            if not slot.is_empty():
                draw_resource_icon(surface, slot.resource, rect.centerx, rect.centery - 6)
                qty = font.render(str(slot.amount), True, WHITE)
                surface.blit(qty, (rect.right - qty.get_width() - 4, rect.bottom - qty.get_height() - 4))

            # Número do slot
            num = font.render(str(col + 1), True, GRAY)
            surface.blit(num, (rect.x + 4, rect.y + 4))

    def _draw_panel(self, surface):
        """Painel completo do inventário (I para abrir/fechar)."""
        font_title = pygame.font.SysFont(None, 32)
        font       = pygame.font.SysFont(None, 20)

        total_w = INV_COLS * (INV_SLOT_SIZE + INV_PADDING) + INV_PADDING
        total_h = INV_ROWS * (INV_SLOT_SIZE + INV_PADDING) + INV_PADDING + 44
        ox = SCREEN_WIDTH  // 2 - total_w // 2
        oy = SCREEN_HEIGHT // 2 - total_h // 2

        # Painel de fundo
        panel = pygame.Surface((total_w, total_h), pygame.SRCALPHA)
        panel.fill((30, 20, 10, 210))
        surface.blit(panel, (ox, oy))
        pygame.draw.rect(surface, BROWN, (ox, oy, total_w, total_h), 2, border_radius=8)

        # Título
        title = font_title.render("Inventário", True, YELLOW)
        surface.blit(title, (ox + total_w//2 - title.get_width()//2, oy + 10))

        # Slots
        slot_ox = ox + INV_PADDING
        slot_oy = oy + 44
        for row in range(INV_ROWS):
            for col in range(INV_COLS):
                idx  = row * INV_COLS + col
                slot = self.slots[idx]
                rect = self._slot_rect(col, row, slot_ox, slot_oy)

                pygame.draw.rect(surface, DARK_BROWN, rect, border_radius=6)
                pygame.draw.rect(surface, GRAY,       rect, 2, border_radius=6)

                if not slot.is_empty():
                    draw_resource_icon(surface, slot.resource, rect.centerx, rect.centery - 6)
                    lbl = font.render(RESOURCE_LABELS.get(slot.resource, slot.resource), True, WHITE)
                    surface.blit(lbl, (rect.x + 4, rect.bottom - lbl.get_height() - 4))
                    qty = font.render(str(slot.amount), True, YELLOW)
                    surface.blit(qty, (rect.right - qty.get_width() - 4, rect.bottom - qty.get_height() - 4))

    def _draw_notifications(self, surface):
        font = pygame.font.SysFont(None, 26)
        for i, n in enumerate(reversed(self.notifications)):
            surf = font.render(n["text"], True, YELLOW)
            surf.set_alpha(n["alpha"])
            nx = SCREEN_WIDTH  // 2 - surf.get_width() // 2
            ny = SCREEN_HEIGHT // 2 - 80 - i * 24
            surface.blit(surf, (nx, ny))