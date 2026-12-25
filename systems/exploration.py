from random import randint, choices, choice
from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion
from gacha.gacha import Gacha, Rarity
from generation_lists.lists import *


def gen_name(adjectives, sweets):
    return f"{choice(adjectives)} {choice(sweets)}"

def find_enemy(enemy_name, multiplier_hp, multiplier_damage, atk_name, sugar):
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter(enemy_name, multiplier_hp, [Attack(atk_name, multiplier_damage, 1, 0)], "enemy", sugar=sugar)
    #return BaseCharacter(enemy_name, 5+2 *(level-1), [Attack("Salt Drop", 1+(level - 1) // 2, 1, 0)], "enemy")

def explore(player, level):
    '''
    solicita uma exploração.
    '''
    event = generate_event()
    if event == "nothing":
        print("Nenhum inimigo encontrado. Continue explorando.")
        return
    elif event == "item":
        item = find_item(player)
        player.items.append(item)
        print(f"Você encontrou o item {item.name}!")
        return
    elif event == "attack":
        choose_atk(player)
    else:
        return gacha_enemy(enemy_pool, level)

def generate_event():
    '''
    gera um evento aleatório.
    '''
    enemy_rarity = Rarity("enemy", 50)
    item_rarity = Rarity("item", 30)
    attack_rarity = Rarity("attack", 15)
    nothing_rarity = Rarity("nothing", 5)
    event_rarity = choices([enemy_rarity, item_rarity, attack_rarity, nothing_rarity], weights=[50, 30, 15, 5], k=1)[0]
    return event_rarity.name

def find_item(player):
    '''
    encontra um item aleatório.
    '''
    potions_pool = [Potion("Ambrosia of the Sugar Gods", player.max_hp, mythic), 
                    Potion("Eternal Dulce de Leche", player.max_hp, mythic), 
                    Potion("Celestial Baklava Elixir", player.max_hp, mythic), 
                    Potion("Divine Honeycake Nectar", player.max_hp, mythic), 
                    Potion("Philosopher's Bonbon", player.max_hp, mythic), 
                    
                    Potion("Black Forest Elixir", player.max_hp//2, epic), 
                    Potion("Pistachio Nectar", player.max_hp//2, epic),
                    Potion("Velvet Truffle Essence", player.max_hp//2, epic),
                    Potion("Golden Baklava Brew", player.max_hp//2, epic),
                    Potion("Raspberry Soufflé Tonic", player.max_hp//2, epic),

                    Potion("Praline Elixir", player.max_hp//3, rare),
                    Potion("Butterscotch Tonic", player.max_hp//3, rare),
                    Potion("Macaron Essence", player.max_hp//3, rare),
                    Potion("Rock Candy Brew", player.max_hp//3, rare),
                    Potion("Honeycomb Draught", player.max_hp//3, rare),

                    Potion("Jellybean Tonic", player.max_hp//4, common),
                    Potion("Gumdrop Elixir", player.max_hp//4, common),
                    Potion("Marzipan Brew", player.max_hp//4, common),
                    Potion("Lemon Drop Potion", player.max_hp//4, common),
                    Potion("Sugarcube Draught", player.max_hp//4, common),]
    
    
    gacha_potions = Gacha(potions_pool)
    return gacha_potions.pull()
    

def find_attack():
    '''
    encontra um novo ataque aleatório.
    '''
    attacks_pool = [Attack("Sugar Rush", 2, 1, 0, 'common', common), Attack("Candy Cane Strike", 3, 1, 0, 'common', common),
               Attack("Sticky Sugar", 4, 2, 0, 'rare', rare), Attack("Coffee Strike", 5, 2, 0, 'rare', rare),
               Attack("Caramel Crush", 6, 3, 0, 'epic', epic), Attack("Chocolate Bomb", 7, 3, 0, 'epic', epic),
               Attack("Marshmallow Meteor", 8, 1, 0, 'mythic', mythic), Attack("Chocolate Tsunami", 9, 1, 0, 'mythic', mythic)]
    gacha_atks = Gacha(attacks_pool)
    return gacha_atks.pull()

def gacha_enemy(pool, level):
    gacha_enemy = Gacha(pool)
    enemy = gacha_enemy.pull()
    if enemy.enemy_type == 'Boss':
        enemy.max_hp += 2 * (level - 5)
        enemy.hp = enemy.max_hp
        enemy.attack[0].damage += int(0.20 * (level - 5))
    else:
        enemy.max_hp += (level - 1)
        enemy.hp = enemy.max_hp
        enemy.attack[0].damage += int(0.15 * (level - 1))
    return enemy

def choose_atk(player):
        attack = find_attack()
        substitute_attack = input(f"Você encontrou o ataque {attack}, da raridade {attack.category}! Deseja substituir um ataque existente? (s/n): ")
        if substitute_attack.lower() == 's':
            print("Ataques atuais:")
            for i, atk in enumerate(player.attack, 1):
                print(f"{i}. {atk.name} (Dano: {atk.damage}, Cooldown: {atk.cooldown})")
            try:
                atk_choice = int(input("Escolha um ataque para substituir (1-2): ")) - 1
                if atk_choice < 0 or atk_choice >= len(player.attack):
                    print("Opção de ataque inválida. Tente novamente entre as opções disponíveis.")
                    return
                print(f"Você substituiu o ataque {player.attack[atk_choice].name} pelo ataque {attack.name}!")
                player.attack[atk_choice] = attack
            except ValueError:
                print("Opção inválida. Tente novamente.")
                return

def sugar_pull(player):
    print("===== Confeitaria =====")
    print(f"Você tem {player.sugar} de açúcar\n(açúcar é obtido ao derrotar inimigos).")
    if player.sugar > 0:
        try:
            decision = input("Você deseja gastar 1 de açúcar para puxar um ataque aleatório? (s/n): ")
            if decision.lower() == 's':
                player.sugar -= 1
                print(f"Você gastou 1 de açúcar. Açúcar restante: {player.sugar}")
                choose_atk(player)
                return
            else:
                print("Você decidiu não gastar açúcar.")
                return
        except ValueError:
            print("Opção inválida. Tente novamente.")
            return
    else:
        print("Você não tem açúcar suficiente para puxar um ataque.")
        return

def generate_player():
    player_pool = [
    BaseCharacter("Fluffy Macaron", 10, [Attack("Macaron Burst", 1, 0, 0), Attack("Almond Barrage", 2, 1, 0)], nickname = "player", items = None, sugar = 0, enemy_type = 'Player', rarity = common),
    BaseCharacter("Golden Baklava", 10, [Attack("Golden Flurry", 2, 1, 0), Attack("Honey Shards", 3, 1, 0)], nickname = "player", items = None, sugar = 0, enemy_type = 'Player', rarity = common),
    BaseCharacter("Velvety Cheesepuff", 10, [Attack("Velvet Blast", 2, 0, 0), Attack("Creamy Impact", 2, 1, 0)], nickname = "player", items = None, sugar = 0, enemy_type = 'Player', rarity = rare),
    BaseCharacter("Twice-Baked Biscotti", 10, [Attack("Biscotti Break", 4, 2, 0), Attack("Double Crunch", 3, 1, 0)], nickname = "player", items = None, sugar = 0, enemy_type = 'Player', rarity = epic),
    BaseCharacter("Heavenly Matcha Soufflé", 10, [Attack("Matcha Cataclysm", 5, 1, 0), Attack("Green Tempest", 7, 2, 0)], nickname = "player", items = None, sugar = 10, enemy_type = 'Player', rarity = mythic),
    BaseCharacter("Jumble Jelly", 10, [find_attack(), find_attack()], nickname = "player", items = None, sugar = 10, enemy_type = 'Player', rarity = mythic),


]
    gacha_player = Gacha(player_pool)
    player_candy = gacha_player.pull()
    while player_candy.attack[0].name == player_candy.attack[1].name:
        player_candy.attack[1] = find_attack()
    return player_candy