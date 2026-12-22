
from ui.menu import choose_atk_menu, show_battle_menu, show_cooldowns

class Battle:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy

    def start(self):
        '''
        inicia a batalha entre o jogador e o inimigo.
        '''

        print(f"===== Batalha iniciada: =====")
        print(f"Uma batalha começou entre {self.player.name} e {self.enemy.name}!")
        print(self.player.hp_bar())
        print('======== vs ========')
        print(self.enemy.hp_bar())
        
        self.enemy.attack[0].cooldown_remaining = 0

        # escolha de ações de batalha do jogador
        while self.player.is_alive() and self.enemy.is_alive():
            
            show_battle_menu()
            choice = input("Escolha uma ação (1 - Atacar, 2 - Fugir): ")
            match choice:
                case '1':
                    # menu
                    choose_atk_menu(self.player)
                    show_cooldowns(self.player)

                    try:
                        atk_choice = int(input("Escolha um ataque: ")) -1
                    except ValueError:
                        print("Opção inválida. Tente novamente.")
                        continue
                    if atk_choice < 0 or atk_choice >= len(self.player.attack):
                        print("Opção de ataque inválida. Tente novamente entre as opções disponíveis.")
                        continue
                    self.process_turn(atk_choice)
                    
                case '2':
                    print(f"{self.player.name} fugiu da batalha!")
                    for atk in self.player.attack:
                        atk.cooldown_remaining = atk.cooldown
                    return "fled"
                case _:
                    print("Opção inválida. Tente novamente.")
        return "victory" if self.player.is_alive() else "defeat"

    def process_turn(self, atk_choice):
        '''
        processa o turno do jogador e do inimigo.
        '''
        
        self.is_turn(self.player, self.enemy, atk_choice)
        
        #print(self.enemy)

        if self.check_victory():
            print(f"{self.player.name} venceu a batalha!")
            self.player.add_sugar(self.enemy.sugar)
            self.player.level_up()
            # penalidade caso fuja mantem cooldown, ganhando reseta
            for atk in self.player.attack:
                atk.cooldown_remaining = 0
            return

        self.is_turn(self.enemy, self.player, 0)
            
        #print(self.player)

        if not self.player.is_alive():
            print(f"{self.enemy.name} venceu a batalha!")
            return

    def check_victory(self):
        '''
        verifica se o jogador venceu a batalha.
        '''
        return self.enemy.hp <= 0 and self.player.hp > 0
    
    def is_turn(self, player, enemy, atk_choice):
        print(f'===== Turno do {player.nickname}: =====')
        self.atk_turn(player, enemy, atk_choice)

    def atk_turn(self, attacker, defender, atk_choice):
        '''
        processa o turno de ataque de um personagem.
        '''
        cooldown_atks = [atk for atk in attacker.attack if atk.cooldown_remaining > 0]

        atk_is_available = attacker.attack[atk_choice].is_available()
        
        if atk_is_available:
            print(f'{attacker.name} atacou {defender.name} com {attacker.attack[atk_choice].name} causando {attacker.attack[atk_choice].damage} de dano.')
        defender.take_damage(attacker.attack[atk_choice].use())
        print(defender.hp_bar())

        for atk in cooldown_atks:
            atk.reduce_cooldown()

       



        
        