class Potion:
    def __init__(self, name, amount, rarity):
        self.name = name
        self.amount = amount
        self.rarity = rarity

    def use(self, target):
        print(f"Current HP: {target.hp}/{target.max_hp}")
        print(f"{target} uses {self.name}!")
        print(f"It restores {self.amount} health.")
        target.heal(self.amount)
        print(f"{target.name} healed to {target.hp}/{target.max_hp} HP.")

    def __str__(self):
        return f"{self.name} (Restores {self.amount} HP)"