import pygame
from settings import *

# Cores do ícone de cada item craftável
ITEM_ICON_COLORS = {
    ITEM_CAMPFIRE:   (220, 100, 30),
    ITEM_WORKBENCH:  (120,  70, 20),
    ITEM_STONE_AXE:  (140, 140, 140),
    ITEM_STONE_PICK: (160, 160, 160),
    ITEM_WALL:       (100, 100, 100),
}

RESOURCE_COLORS = {
    RESOURCE_WOOD:  BROWN,
    RESOURCE_STONE: GRAY,
}


def draw_item_icon(surface, item, cx, cy, size=32):
    """Ícone simples de cada item craftável."""
    h = size // 2
    c = ITEM_ICON_COLORS.get(item, GRAY)

    if item == ITEM_CAMPFIRE:
        # Base de pedras
        pygame.draw.ellipse(surface, GRAY,   (cx - 14, cy + 4, 28, 10))
        # Chamas
        pygame.draw.polygon(surface, (230, 80, 20),
                            [(cx, cy - h), (cx - 8, cy + 4), (cx + 8, cy + 4)])
        pygame.draw.polygon(surface, YELLOW,
                            [(cx, cy - h + 8), (cx - 4, cy + 2), (cx + 4, cy + 2)])

    elif item == ITEM_WORKBENCH:
        # Mesa
        pygame.draw.rect(surface, c,        (cx - 16, cy - 6, 32, 14), border_radius=2)
        pygame.draw.rect(surface, DARK_BROWN,(cx - 14, cy + 8, 5, 10))
        pygame.draw.rect(surface, DARK_BROWN,(cx +  9, cy + 8, 5, 10))

    elif item == ITEM_STONE_AXE:
        # Cabo
        pygame.draw.rect(surface, BROWN,  (cx - 2, cy - h, 4, size), border_radius=2)
        # Lâmina
        pygame.draw.polygon(surface, c,
                            [(cx - 2, cy - h), (cx - 14, cy - 4), (cx - 2, cy + 2)])

    elif item == ITEM_STONE_PICK:
        # Cabo
        pygame.draw.rect(surface, BROWN,  (cx - 2, cy - h + 4, 4, size - 8), border_radius=2)
        # Cabeça
        pygame.draw.rect(surface, c,      (cx - 14, cy - h, 28, 8), border_radius=3)
        pygame.draw.polygon(surface, DARK_GRAY,
                            [(cx - 14, cy - h + 8), (cx - 18, cy - h + 16), (cx - 10, cy - h + 8)])
        pygame.draw.polygon(surface, DARK_GRAY,
                            [(cx + 14, cy - h + 8), (cx + 18, cy - h + 16), (cx + 10, cy - h + 8)])

    elif item == ITEM_WALL:
        # Grade de tijolos
        for row in range(2):
            for col in range(2):
                offset = 7 if row % 2 == 1 else 0
                rx = cx - 14 + offset + col * 16
                ry = cy - 10 + row * 12
                pygame.draw.rect(surface, c,         (rx, ry, 14, 10), border_radius=1)
                pygame.draw.rect(surface, DARK_GRAY, (rx, ry, 14, 10), 1, border_radius=1)


class CraftingMenu:
    def __init__(self):
        self.open         = False
        self.selected_idx = 0
        self.recipes      = list(RECIPES.keys())
        self.feedback_msg = ""
        self.feedback_timer = 0

    def toggle(self):
        self.open = not self.open
        if self.open:
            self.selected_idx = 0

    def select_up(self):
        self.selected_idx = (self.selected_idx - 1) % len(self.recipes)

    def select_down(self):
        self.selected_idx = (self.selected_idx + 1) % len(self.recipes)

    def craft(self, inventory):
        """Tenta craftar o item selecionado. Consome materiais do inventário."""
        item    = self.recipes[self.selected_idx]
        recipe  = RECIPES[item]

        # Verifica se tem materiais suficientes
        for resource, qty in recipe.items():
            if inventory.count(resource) < qty:
                self._feedback(f"Faltam materiais para {item}!", ok=False)
                return

        # Consome
        for resource, qty in recipe.items():
            inventory.remove(resource, qty)

        # Adiciona item craftado ao inventário
        inventory.add(item, 1)
        self._feedback(f"{item.capitalize()} criado!", ok=True)

    def _feedback(self, msg, ok=True):
        self.feedback_msg   = msg
        self.feedback_ok    = ok
        self.feedback_timer = 120

    def update(self):
        if self.feedback_timer > 0:
            self.feedback_timer -= 1

    # ------------------------------------------------------------------ draw
    def draw(self, surface, inventory):
        if not self.open:
            return

        font_title = pygame.font.SysFont(None, 34)
        font_item  = pygame.font.SysFont(None, 26)
        font_sm    = pygame.font.SysFont(None, 22)

        panel_w = 520
        panel_h = 460
        px = SCREEN_WIDTH  // 2 - panel_w // 2
        py = SCREEN_HEIGHT // 2 - panel_h // 2

        # Fundo
        panel = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
        panel.fill((30, 20, 10, 220))
        surface.blit(panel, (px, py))
        pygame.draw.rect(surface, ORANGE, (px, py, panel_w, panel_h), 2, border_radius=10)

        # Título
        title = font_title.render("Crafting", True, YELLOW)
        surface.blit(title, (px + panel_w // 2 - title.get_width() // 2, py + 12))

        # Divisória
        pygame.draw.line(surface, ORANGE, (px + 10, py + 48), (px + panel_w - 10, py + 48))

        # Lista de receitas (lado esquerdo)
        list_x  = px + 16
        list_y  = py + 60
        item_h  = 56

        for i, item in enumerate(self.recipes):
            iy       = list_y + i * item_h
            selected = (i == self.selected_idx)

            # Fundo do item
            bg_color = (80, 50, 15, 200) if selected else (40, 25, 8, 160)
            bg = pygame.Surface((240, item_h - 4), pygame.SRCALPHA)
            bg.fill(bg_color)
            surface.blit(bg, (list_x, iy))
            if selected:
                pygame.draw.rect(surface, ORANGE, (list_x, iy, 240, item_h - 4), 2, border_radius=4)

            # Ícone
            draw_item_icon(surface, item, list_x + 28, iy + item_h // 2 - 4)

            # Nome
            can_craft = all(inventory.count(r) >= q for r, q in RECIPES[item].items())
            name_color = WHITE if can_craft else (160, 100, 100)
            name = font_item.render(item.capitalize(), True, name_color)
            surface.blit(name, (list_x + 60, iy + 8))

            # Materiais resumidos
            mats = "  ".join(f"{r[:3]}:{q}" for r, q in RECIPES[item].items())
            mat_surf = font_sm.render(mats, True, GRAY)
            surface.blit(mat_surf, (list_x + 60, iy + 30))

        # Painel de detalhe (lado direito)
        detail_x = px + 276
        detail_y = py + 60

        pygame.draw.line(surface, ORANGE,
                         (detail_x - 8, py + 56), (detail_x - 8, py + panel_h - 12))

        item   = self.recipes[self.selected_idx]
        recipe = RECIPES[item]

        # Ícone grande
        draw_item_icon(surface, item, detail_x + 108, detail_y + 50, size=48)

        # Nome
        name = font_title.render(item.capitalize(), True, YELLOW)
        surface.blit(name, (detail_x + 108 - name.get_width() // 2, detail_y + 90))

        # Descrição
        desc = ITEM_DESC.get(item, "")
        words = desc.split()
        lines, line = [], []
        for w in words:
            line.append(w)
            if font_sm.size(" ".join(line))[0] > 220:
                lines.append(" ".join(line[:-1]))
                line = [w]
        lines.append(" ".join(line))
        for j, l in enumerate(lines):
            ls = font_sm.render(l, True, (200, 200, 180))
            surface.blit(ls, (detail_x, detail_y + 120 + j * 20))

        # Materiais necessários
        mat_title = font_item.render("Necessário:", True, ORANGE)
        surface.blit(mat_title, (detail_x, detail_y + 180))

        for j, (resource, qty) in enumerate(recipe.items()):
            have      = inventory.count(resource)
            ok        = have >= qty
            color     = GREEN if ok else RED
            icon_rect = pygame.Rect(detail_x, detail_y + 208 + j * 32, 18, 18)
            pygame.draw.rect(surface, RESOURCE_COLORS.get(resource, GRAY), icon_rect, border_radius=3)
            mat_txt = font_item.render(
                f"{resource.capitalize()}: {have}/{qty}", True, color)
            surface.blit(mat_txt, (detail_x + 26, detail_y + 208 + j * 32))

        # Botão craftar
        btn_y    = py + panel_h - 58
        btn_rect = pygame.Rect(detail_x, btn_y, 228, 40)
        can_craft = all(inventory.count(r) >= q for r, q in recipe.items())
        btn_color = (60, 130, 60) if can_craft else (80, 50, 50)
        pygame.draw.rect(surface, btn_color, btn_rect, border_radius=6)
        pygame.draw.rect(surface, ORANGE,   btn_rect, 2, border_radius=6)
        btn_txt = font_item.render("[C] Craftar", True, WHITE)
        surface.blit(btn_txt,
                     (btn_rect.centerx - btn_txt.get_width() // 2,
                      btn_rect.centery - btn_txt.get_height() // 2))

        # Feedback
        if self.feedback_timer > 0:
            alpha    = min(255, self.feedback_timer * 3)
            fb_color = GREEN if self.feedback_ok else RED
            fb_surf  = font_item.render(self.feedback_msg, True, fb_color)
            fb_surf.set_alpha(alpha)
            surface.blit(fb_surf,
                         (px + panel_w // 2 - fb_surf.get_width() // 2,
                          py + panel_h - 16))

        # Dica de navegação
        hint = font_sm.render("↑↓ navegar   [C] craftar   [ESC] fechar", True, GRAY)
        surface.blit(hint, (px + panel_w // 2 - hint.get_width() // 2, py + panel_h - 30))
