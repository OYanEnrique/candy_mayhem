class Attack:
    def __init__(self, name, damage, cooldown, cooldown_remaining, category='starter', rarity=None):
        self.name = name
        self.damage = damage
        self.cooldown = cooldown
        self.cooldown_remaining = cooldown_remaining
        self.category = category
        self.rarity = rarity
    def __repr__(self):
        return f"Attack(name='{self.name}', damage={self.damage}, cooldown={self.cooldown}, cooldown_remaining={self.cooldown_remaining}, category='{self.category}', rarity={self.rarity})"

    def __str__(self):
        return f"{self.name} (Damage: {self.damage}, Cooldown: {self.cooldown}, Cooldown Remaining: {self.cooldown_remaining})"

    def use(self):
        if self.cooldown_remaining == 0:
            self.cooldown_remaining = self.cooldown
            return self.damage
        else:
            print(f"Attack {self.name} is on cooldown for {self.cooldown_remaining} more turns.")
            return 0
    def reduce_cooldown(self):
        if self.cooldown_remaining > 0:
            self.cooldown_remaining -= 1

    def is_available(self):
        return self.cooldown_remaining == 0

    