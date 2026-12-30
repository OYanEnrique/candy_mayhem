def show_menu():
    '''
    exibe o menu principal.
    '''
    print("=== Candy Mayhem ===")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")

def show_battle_menu():
    '''
    exibe o menu de batalha.
    '''
    print("=== Battle Menu ===")
    print("1. Attack")
    print("2. Flee")

def show_explore_menu():
    '''
    exibe o menu de exploração.
    '''
    print("=== Explore Menu ===")
    print("1. Explore")
    print("2. Show Status")
    print("3. Show Attacks")
    print("4. Show Inventory")
    print("5. Candy Shop")
    print("6. Save Game")
    print("7. Exit")

def get_choice():
    '''
    solicita a escolha do jogador.
    '''
    while True:
        try:
            return int(input("Escolha uma opção: "))
        except ValueError:
            print("Entrada inválida. Por favor, insira um número.")

def show_status(player):
    '''
    exibe o status do jogador.
    '''
    print("=== Status ===")
    print(f"Your Status:")

def show_attacks(player):
    '''
    exibe os ataques do jogador.
    '''
    for atk in player.attack:
        print(atk)

def show_inventory(player):
    '''
    exibe o inventário do jogador.
    '''
    print('=== Inventory ===')
    for i, item in enumerate(player.items, 1):
        print(f"{i} - {item}")

def choose_atk_menu(player):
    '''
    exibe o menu de escolha de ataque.
    '''
    print("Escolha um ataque:")
    for i, atk in enumerate(player.attack, 1):
        print(f"{i} - {atk.name}")

def show_cooldowns(player):
    '''
    exibe os cooldowns dos ataques do jogador.
    '''
    print("\nCooldowns:")
    for atk in player.attack:
        if atk.cooldown_remaining > 0:
            print(f"{atk.name}: {atk.cooldown_remaining} turn(s) remaining")
        else:
            print(f"{atk.name}: Ready to use")