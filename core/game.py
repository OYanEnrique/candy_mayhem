from entities.attack import Attack
from entities.character import BaseCharacter
from ui.menu import show_menu, show_battle_menu, show_explore_menu, get_choice, show_status, show_attacks, show_inventory
from systems.exploration import explore, find_enemy, boss_adjectives, boss_sweets, gacha_enemy, gen_name, atk_adjectives, atk_names, sugar_pull, boss_pool, enemy_pool
from systems.battle import Battle
from random import choice, randint
from core.save_manager import load_game, save_game

class Game:
    def __init__(self, player, level = 1, enemies_defeated = 0, boss_pending = False):
        self.player = player
        self.level = level
        self.enemies_defeated = enemies_defeated
        self.boss_pending = boss_pending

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
                        print("Carregar jogo...")
                        saved_game = load_game()
                        if saved_game is None:
                            print("Nenhum save encontrado.")
                            continue

                        (
                            self.player,
                            self.level,
                            self.enemies_defeated,
                            self.boss_pending,
                        ) = saved_game

                        print("Jogo carregado!")
                        self.running()
                        return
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
                    print(self.player.hp_bar())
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
                    sugar_pull(self.player)
                case 6:
                    save_game(self)
                    print("Jogo salvo com sucesso!")
                case 7:
                    print("Saindo do jogo...")
                    return
                case _:
                    print("Opção inválida. Tente novamente.")


    def explore(self):
        '''
        solicita uma exploração.
        '''
        print("Explorando o mundo...")
        #boss_name = gen_name(boss_adjectives, boss_sweets)
        if self.boss_pending:
            #enemy = BaseCharacter(boss_name(), 20 + (self.level - 1) * 5, [Attack("Chocolate Crush", 5 + (self.level - 1) // 2, 1, 0)], "boss")
            enemy = gacha_enemy(boss_pool, self.level)
            print(f"Um doce muito açucarado saiu da confeitaria! É o {enemy.name}!")
            #enemy = find_enemy(boss_name, self.level + (self.level - 1) * 2, 5 + (self.level - 1) // 2, gen_name(atk_adjectives, atk_names), sugar = randint(3, 5))
            
        else:
            enemy = explore(self.player, self.level)

        if enemy and self.player.is_alive():
            print(f"Um {enemy.name} apareceu!")
            battle = Battle(self.player, enemy)
            result = battle.start()
            if result == "victory":
                if enemy in boss_pool:
                    boss_pool.remove(enemy)
                elif enemy in enemy_pool:
                    enemy_pool.remove(enemy)
                if self.boss_pending:
                    print("Você derrotou um doce muito açucarado! Parabéns!")
                    self.boss_pending = False
                    self.level += 1
                    print(f"Você avançou para o nível {self.level}!")
                else:
                    print(f"Você derrotou o inimigo {enemy.name}!")
                    self.level += 1
                    print(f"Você avançou para o nível {self.level}!")
                    self.enemies_defeated += 1
                    print(f"Inimigos derrotados: {self.enemies_defeated}")
                    if self.enemies_defeated % 4 == 0:
                        print("O ar está ficando mais doce!")
                        self.boss_pending = True
            if result == "defeat":
                print("Você foi derrotado. Fim do jogo.")
                return
            if result == "fled":
                print("Você fugiu da batalha. Seus ataques perderam o açúcar!")