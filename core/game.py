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
        enemy = explore()
        if enemy and self.player.is_alive():
            print(f"Um {enemy.name} apareceu!")
            battle = Battle(self.player, enemy)
            battle.start()
        else:
            print("Nenhum inimigo encontrado. Continue explorando.")