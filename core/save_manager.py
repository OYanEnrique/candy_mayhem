import json
from pathlib import Path

from entities.attack import Attack
from entities.character import BaseCharacter
from gacha.gacha import Rarity
from items.potion import Potion


SAVE_PATH = Path(__file__).resolve().parent.parent / "saves" / "save_1.json"


def rarity_to_data(rarity):
    if rarity is None:
        return None

    return {
        "name": rarity.name,
        "probability": rarity.probability,
    }


def rarity_from_data(data):
    if data is None:
        return None

    return Rarity(data["name"], data["probability"])


def save_game(game):
    player = game.player

    data = {
        "version": 1,
        "progress": {
            "level": game.level,
            "enemies_defeated": game.enemies_defeated,
            "boss_pending": game.boss_pending,
        },
        "player": {
            "name": player.name,
            "hp": player.hp,
            "max_hp": player.max_hp,
            "nickname": player.nickname,
            "sugar": player.sugar,
            "enemy_type": player.enemy_type,
            "rarity": rarity_to_data(player.rarity),
            "attacks": [
                {
                    "name": attack.name,
                    "damage": attack.damage,
                    "cooldown": attack.cooldown,
                    "cooldown_remaining": attack.cooldown_remaining,
                    "category": attack.category,
                    "rarity": rarity_to_data(attack.rarity),
                }
                for attack in player.attack
            ],
            "items": [
                {
                    "name": item.name,
                    "amount": item.amount,
                    "rarity": rarity_to_data(item.rarity),
                }
                for item in player.items
            ],
        },
    }

    SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)
    SAVE_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_game():
    if not SAVE_PATH.exists():
        return None

    data = json.loads(SAVE_PATH.read_text(encoding="utf-8"))

    if data.get("version") != 1:
        raise ValueError("Versão do arquivo de save não suportada.")

    player_data = data["player"]
    progress = data["progress"]

    attacks = [
        Attack(
            name=attack["name"],
            damage=attack["damage"],
            cooldown=attack["cooldown"],
            cooldown_remaining=attack["cooldown_remaining"],
            category=attack["category"],
            rarity=rarity_from_data(attack["rarity"]),
        )
        for attack in player_data["attacks"]
    ]

    items = [
        Potion(
            name=item["name"],
            amount=item["amount"],
            rarity=rarity_from_data(item["rarity"]),
        )
        for item in player_data["items"]
    ]

    player = BaseCharacter(
        name=player_data["name"],
        hp=player_data["hp"],
        attack=attacks,
        nickname=player_data["nickname"],
        items=items,
        sugar=player_data["sugar"],
        enemy_type=player_data["enemy_type"],
        rarity=rarity_from_data(player_data["rarity"]),
    )
    player.max_hp = player_data["max_hp"]

    return (
        player,
        progress["level"],
        progress["enemies_defeated"],
        progress["boss_pending"],
    )