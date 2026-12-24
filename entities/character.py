class BaseCharacter:
    def __init__(self, name, hp, attack, nickname = "player", items = None, sugar = 0, enemy_type = None, rarity = None):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.nickname = nickname
        self.sugar = sugar
        self.items = items if items is not None else []
        self.enemy_type = enemy_type
        self.rarity = rarity

    def __repr__(self):
        return f"BaseCharacter(name='{self.name}', hp={self.hp}, max_hp={self.max_hp}, attack={self.attack})"

    def __str__(self):
        return f"{self.name}"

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
        if self.hp == self.max_hp - 1:
            self.hp = self.max_hp
        else:
            self.hp += 1
        print(f"{self.name} subiu de nível! Vida máxima aumentada para {self.max_hp}.")

    def hp_bar(self):
        percentage = self.hp / self.max_hp
        if percentage > 0.60:
            color = "\033[92m"  # Verde
        elif percentage > 0.30:
            color = "\033[93m"  # Amarelo
        else:
            color = "\033[91m"  # Vermelho

        filled_bar = int(percentage * 20)
        empty_bar = 20 - filled_bar
        print(f'\033[1m{"\033[92m" if self.nickname == "player" else "\033[91m"}{self.name}\033[0m')
        return f"{color}{'█' * filled_bar}{'░' * empty_bar}\033[0m {self.hp}/{self.max_hp} HP"