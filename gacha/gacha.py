from random import choices
from entities.attack import Attack

class Rarity:
    def __init__(self, name: str, probability: float):
        self.name = name
        self.probability = probability
    

class Gacha:
    def __init__(self, attacks: list[Attack]):
        self.attacks = attacks

    def pull(self):
        rarities = [attack.rarity for attack in self.attacks]
        probabilities = [rarity.probability for rarity in rarities]
        selected_attack = choices(self.attacks, weights=probabilities, k=1)[0]
        return selected_attack
