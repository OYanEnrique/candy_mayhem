from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion
from ui.menu import show_menu
from core.game import Game


def main():
    attack_1 = Attack('Campfire Roar', 6, 2, 0)
    attack_2 = Attack('Marshmallow Toss', 4, 1, 0)
    potion = Potion('Health Potion', 5)
    player = BaseCharacter('Scorched Marshmallow', 10, [attack_1, attack_2], items=[potion, potion])
    #print(player)
    #print(player.attack[0])
    jogo = Game(player)
    jogo.start()

if __name__ == "__main__":
    main()