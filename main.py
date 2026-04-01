import pygame
import sys
from settings import *
from src.world     import World
from src.camera    import Camera
from src.player    import Player
from src.inventory import Inventory
from src.crafting  import CraftingMenu
from src.daynight  import DayNight
from src.hud       import HUD
from src.savegame  import save_game, load_game


class Game:
    def __init__(self):
        pygame.init()
        self.screen  = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock   = pygame.time.Clock()
        self.running = True

        self.world     = World()
        self.camera    = Camera()
        self.player    = Player(self.world.tiles)
        self.inventory = Inventory()
        self.crafting  = CraftingMenu()
        self.daynight  = DayNight()
        self.hud       = HUD()

        self.highlighted_tile = None
        self.save_msg_timer   = 0

        # Tenta carregar save automático
        loaded = load_game(self.player, self.inventory, self.daynight)
        if loaded:
            self.player.solid_rects = [t.rect for t in self.world.tiles if t.solid]

    # ---------------------------------------------------------------- helpers
    def _any_menu_open(self):
        return self.inventory.open or self.crafting.open

    # ---------------------------------------------------------------- events
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_game(self.player, self.inventory, self.daynight)
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    if self.crafting.open:
                        self.crafting.open = False
                    elif self.inventory.open:
                        self.inventory.open = False
                    else:
                        save_game(self.player, self.inventory, self.daynight)
                        self.running = False

                # F5 — salvar manualmente
                if event.key == pygame.K_F5:
                    save_game(self.player, self.inventory, self.daynight)
                    self.save_msg_timer = 120

                # E — coletar
                if event.key == pygame.K_e and not self._any_menu_open():
                    self.world.harvest(self.highlighted_tile, self.inventory)
                    self.player.solid_rects = [
                        t.rect for t in self.world.tiles if t.solid]

                # I — inventário
                if event.key == pygame.K_i:
                    self.crafting.open = False
                    self.inventory.toggle()

                # Tab — crafting
                if event.key == pygame.K_TAB:
                    self.inventory.open = False
                    self.crafting.toggle()

                # Navegação no crafting
                if self.crafting.open:
                    if event.key == pygame.K_UP:
                        self.crafting.select_up()
                    if event.key == pygame.K_DOWN:
                        self.crafting.select_down()
                    if event.key == pygame.K_c:
                        self.crafting.craft(self.inventory)

    # ---------------------------------------------------------------- update
    def update(self):
        if not self._any_menu_open() and self.player.alive:
            self.player.update()
            self.camera.follow(self.player)
            self.highlighted_tile = self.world.update_highlights(self.player.rect)

        self.inventory.update()
        self.crafting.update()
        self.daynight.update()

        if self.save_msg_timer > 0:
            self.save_msg_timer -= 1

    # ---------------------------------------------------------------- draw
    def draw(self):
        self.screen.fill(BLACK)

        # Mundo + personagem
        self.world.draw(self.screen, self.camera)
        self.player.draw(self.screen, self.camera)

        # Overlay de dia/noite (sobre o mundo, antes da UI)
        self.daynight.draw_overlay(self.screen)

        # UI
        self.inventory.draw(self.screen)
        self.crafting.draw(self.screen, self.inventory)
        self.hud.draw(self.screen, self.player, self.daynight)

        # Dicas de controles
        font = pygame.font.SysFont(None, 24)

        if not self._any_menu_open() and self.player.alive:
            parts = []
            if self.highlighted_tile:
                parts.append("[E] coletar")
            parts += ["[I] inventário", "[Tab] crafting", "[F5] salvar", "[ESC] sair"]
            hint = "   ".join(parts)
            self.screen.blit(font.render(hint, True, WHITE), (10, SCREEN_HEIGHT - 26))
        elif self.crafting.open:
            self.screen.blit(
                font.render("↑↓ navegar   [C] craftar   [ESC] fechar", True, WHITE),
                (10, SCREEN_HEIGHT - 26))
        elif self.inventory.open:
            self.screen.blit(
                font.render("[I] ou [ESC] fechar inventário", True, WHITE),
                (10, SCREEN_HEIGHT - 26))

        # Mensagem de save
        if self.save_msg_timer > 0:
            alpha   = min(255, self.save_msg_timer * 4)
            sv_surf = font.render("✔ Jogo salvo!", True, (100, 220, 100))
            sv_surf.set_alpha(alpha)
            self.screen.blit(sv_surf,
                             (SCREEN_WIDTH // 2 - sv_surf.get_width() // 2,
                              SCREEN_HEIGHT // 2 - 30))

        # Tela de game over
        if not self.player.alive:
            self._draw_gameover()

        pygame.display.flip()

    def _draw_gameover(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))

        font_big = pygame.font.SysFont(None, 80)
        font_sm  = pygame.font.SysFont(None, 34)

        title = font_big.render("Você morreu", True, RED)
        self.screen.blit(title,
                         (SCREEN_WIDTH  // 2 - title.get_width()  // 2,
                          SCREEN_HEIGHT // 2 - 60))

        sub = font_sm.render(f"Sobreviveu até o Dia {self.daynight.day}", True, WHITE)
        self.screen.blit(sub,
                         (SCREEN_WIDTH  // 2 - sub.get_width()  // 2,
                          SCREEN_HEIGHT // 2 + 20))

        hint = font_sm.render("Feche o jogo e delete o savegame.json para recomeçar", True, GRAY)
        self.screen.blit(hint,
                         (SCREEN_WIDTH  // 2 - hint.get_width()  // 2,
                          SCREEN_HEIGHT // 2 + 60))

    # ---------------------------------------------------------------- loop
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()