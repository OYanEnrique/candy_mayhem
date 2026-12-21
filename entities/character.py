class BaseCharacter:
    def __init__(self, name, hp, attack, nickname = "player", items = None, sugar = 0):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.nickname = nickname
        self.sugar = sugar
        self.items = items if items is not None else []
    def __repr__(self):
        return f"BaseCharacter(name='{self.name}', hp={self.hp}, max_hp={self.max_hp}, attack={self.attack})"

    def __str__(self):
        return f"{self.name} (HP: {self.hp}/{self.max_hp})"

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0

    def add_sugar(self, amount):
        self.sugar += amount
        print(f"{self.name} ganhou {amount} de açúcar! Total de açúcar: {self.sugar}")

    def level_up(self):
        self.max_hp += 1
        print(f"{self.name} subiu de nível! Vida máxima aumentada para {self.max_hp}.")