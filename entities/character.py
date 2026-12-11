class BaseCharacter:
    def __init__(self, name, hp, attack, nickname = "player", items = None):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.nickname = nickname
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