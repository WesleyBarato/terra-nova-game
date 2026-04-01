# 🌿 Terra Nova

> Jogo de sobrevivência 2D com pixel art feito em Python + Pygame.  
> Colete recursos, crie itens e sobreviva ao ciclo dia e noite.

---

## 📸 Sobre o jogo

Terra Nova é um jogo de sobrevivência 2D top-down onde você explora um mundo gerado proceduralmente, coleta madeira e pedra, fabrica ferramentas e tenta sobreviver o maior número de dias possível.

O projeto foi construído do zero em Python com Pygame, sem engines externas.

---

## 🎮 Como jogar

| Tecla | Ação |
|-------|------|
| `WASD` ou `↑↓←→` | Mover o personagem |
| `E` | Coletar recurso próximo |
| `I` | Abrir / fechar inventário |
| `Tab` | Abrir / fechar crafting |
| `↑↓` (no crafting) | Navegar entre receitas |
| `C` (no crafting) | Craftar item selecionado |
| `F5` | Salvar o jogo manualmente |
| `ESC` | Fechar menu / Salvar e sair |

---

## ⚙️ Mecânicas

- **Coleta** — Aproxime-se de árvores ou pedras (ficam com borda amarela) e pressione `E`. Cada recurso tem HP e desaparece quando esgotado.
- **Inventário** — 18 slots (3×6). Recursos são empilhados automaticamente.
- **Crafting** — 5 receitas disponíveis na V1:

| Item | Madeira | Pedra |
|------|---------|-------|
| Fogueira | 5 | — |
| Bancada | 8 | 4 |
| Machado de pedra | 3 | 5 |
| Picareta de pedra | 3 | 6 |
| Parede | — | 4 |

- **Sobrevivência** — A fome drena lentamente. Sem fome, você perde HP. Se o HP chegar a zero, é game over.
- **Ciclo dia/noite** — O mundo escurece gradualmente. Sobreviva à noite!
- **Save automático** — O jogo salva ao fechar e carrega automaticamente na próxima sessão. `F5` para salvar manualmente.

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.10 – 3.13 (⚠️ Python 3.14+ ainda não é suportado pelo Pygame)
- pip

### Passos

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/terra-nova.git
cd terra-nova

# Instale o Pygame
pip install pygame --prefer-binary

# Rode o jogo
python main.py
```

> **Windows:** use `py -3.13 main.py` se tiver múltiplas versões do Python instaladas.

---

## 📁 Estrutura do projeto

```
terra-nova/
├── main.py          # Loop principal e integração dos sistemas
├── settings.py      # Constantes e configurações globais
├── savegame.json    # Gerado automaticamente ao salvar
└── src/
    ├── camera.py    # Câmera que segue o jogador
    ├── crafting.py  # Menu e lógica de crafting
    ├── daynight.py  # Ciclo dia/noite e overlay de escuridão
    ├── hud.py       # Barras de HP, fome e relógio
    ├── inventory.py # Sistema de inventário e hotbar
    ├── player.py    # Personagem, movimento, colisão e stats
    ├── savegame.py  # Salvar e carregar em JSON
    └── world.py     # Geração do mapa e sistema de tiles
```

---

## 🛠️ Tecnologias

- **Python 3.13**
- **Pygame 2.6**

Sem dependências externas além do Pygame. Sem engine, sem frameworks — tudo construído na mão.

---

## 🗺️ Roadmap

Funcionalidades planejadas para versões futuras:

- [ ] Geração procedural com Perlin Noise
- [ ] Inimigos e sistema de combate
- [ ] Sprites PNG em pixel art
- [ ] Sistema de construção (colocar paredes no mapa)
- [ ] Sons e trilha sonora
- [ ] Múltiplos biomas
- [ ] Sistema de missões
- [ ] Multiplayer local

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga os passos:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/minha-feature`)
3. Commit suas mudanças (`git commit -m 'Add: minha feature'`)
4. Push para a branch (`git push origin feature/minha-feature`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

<p align="center">Feito com 🐍 Python e ☕ café</p>
