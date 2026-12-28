from entities.character import BaseCharacter
from entities.attack import Attack
from core.game import Game
from systems.exploration import generate_player

def main():
    attack_1 = Attack('Campfire Roar', 99, 2, 0)
    attack_2 = Attack('Marshmallow Toss', 4, 1, 0)
    player = generate_player()
    #player = BaseCharacter('Scorched Marshmallow', 10, [attack_1, attack_2], items=[], sugar = 99)
    #print(player)
    #print(player.attack[0])
    jogo = Game(player)
    jogo.start()
if __name__ == "__main__":
    main()