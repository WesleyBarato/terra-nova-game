import json
import os
from settings import *


def save_game(player, inventory, daynight):
    """Salva o estado atual em savegame.json."""
    data = {
        "player": {
            "x":      player.rect.x,
            "y":      player.rect.y,
            "hp":     player.hp,
            "hunger": player.hunger,
        },
        "inventory": [
            {"resource": s.resource, "amount": s.amount}
            for s in inventory.slots
        ],
        "day":  daynight.day,
        "time": daynight.time,
    }
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[Save] Jogo salvo em {SAVE_FILE}")


def load_game(player, inventory, daynight):
    """Carrega savegame.json se existir. Retorna True se carregou."""
    if not os.path.exists(SAVE_FILE):
        return False

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        p = data["player"]
        player.rect.x  = p["x"]
        player.rect.y  = p["y"]
        player.hp      = p["hp"]
        player.hunger  = p["hunger"]

        for i, slot_data in enumerate(data["inventory"]):
            inventory.slots[i].resource = slot_data["resource"]
            inventory.slots[i].amount   = slot_data["amount"]

        daynight.day  = data["day"]
        daynight.time = data["time"]

        print(f"[Save] Jogo carregado — Dia {daynight.day}")
        return True

    except Exception as e:
        print(f"[Save] Erro ao carregar: {e}")
        return False
