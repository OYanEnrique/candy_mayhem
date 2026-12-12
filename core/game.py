from ui.menu import show_menu, show_battle_menu, show_explore_menu, get_choice, show_status, show_attacks, show_inventory
from systems.exploration import explore
from systems.battle import Battle
class Game:
    def __init__(self, player, level = 1):
        self.player = player
        self.level = level

    def start(self):
        '''
        inicializa o jogo
        '''
        
        while True:
            show_menu()
            choice = get_choice()
            match choice:
                case 1:
                    print("Iniciando novo jogo...")
                    self.running()
                    return
                case 2:
                    print("Carregando jogo...")
                    pass
                case 3:
                    print("Saindo do jogo...")
                    return
                case _:
                    print("Opção inválida. Tente novamente.")

    def running(self):
        '''
        mantém o loop principal.
        '''

        while self.player.is_alive():
            show_explore_menu()
            choice = get_choice()
            match choice:
                case 1:
                    self.explore()
                case 2:
                    print("Mostrando status...")
                    show_status(self.player)
                case 3:
                    print("Mostrando ataques...")
                    show_attacks(self.player)
                case 4:
                    print("Mostrando inventário...")
                    show_inventory(self.player)
                    if not self.player.items:
                        print("Inventário vazio.")
                        continue
                    if self.player.hp == self.player.max_hp:
                        print("Você já está com a vida cheia. Não é necessário usar um item de cura.")
                        continue
                    try:
                        item_choice = int(input("Escolha um item para usar:")) - 1
                        if item_choice < 0 or item_choice >= len(self.player.items):
                            print("Opção de item inválida. Tente novamente entre as opções disponíveis.")
                            continue
                        if 0 <= item_choice < len(self.player.items):
                            item = self.player.items[item_choice]
                            item.use(self.player)
                            self.player.items.pop(item_choice)
                        
                    except ValueError:
                        print("Opção inválida. Tente novamente.")
                        continue

                case 5:
                    print("Saindo do jogo...")
                    return
                case _:
                    print("Opção inválida. Tente novamente.")


    def explore(self):
        '''
        solicita uma exploração.
        '''
        print("Explorando o mundo...")
        enemy = explore(self.player)
        if enemy and self.player.is_alive():
            print(f"Um {enemy.name} apareceu!")
            battle = Battle(self.player, enemy)
            battle.start()