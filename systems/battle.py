
from ui.menu import show_battle_menu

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
        self.player.attack[0].cooldown_remaining = 0
        self.enemy.attack[0].cooldown_remaining = 0

        # escolha de ações de batalha do jogador
        while self.player.is_alive() and self.enemy.is_alive():
            show_battle_menu()
            choice = input("Escolha uma ação (1 - Atacar, 2 - Fugir): ")
            match choice:
                case '1':
                    self.process_turn()
                    
                case '2':
                    print(f"{self.player.name} fugiu da batalha!")
                    return
                case _:
                    print("Opção inválida. Tente novamente.")

    def process_turn(self):
        '''
        processa o turno do jogador e do inimigo.
        '''
        
        print(f'===== Turno do jogador: =====')
        print(self.player)
        if self.player.attack[0].is_available():
            print(f'{self.player.name} atacou {self.enemy.name} com {self.player.attack[0].name} causando {self.player.attack[0].damage} de dano.')
            self.enemy.take_damage(self.player.attack[0].use())
        else:
            self.enemy.take_damage(self.player.attack[0].use())
            self.player.attack[0].reduce_cooldown()
        
        print(self.enemy)

        if self.check_victory():
            print(f"{self.player.name} venceu a batalha!")
            # penalidade caso fuja mantem cooldown, ganhando reseta
            #self.player.attack[0].cooldown_remaining = 0
            return

        print(f'===== Turno do inimigo: =====')
        print(self.enemy)
        if self.enemy.attack[0].is_available():
            print(f'{self.enemy.name} atacou {self.player.name} com {self.enemy.attack[0].name} causando {self.enemy.attack[0].damage} de dano.')
            self.player.take_damage(self.enemy.attack[0].use())
        else:
            self.player.take_damage(self.enemy.attack[0].use())
            self.enemy.attack[0].reduce_cooldown()
            
        print(self.player)

        if not self.player.is_alive():
            print(f"{self.enemy.name} venceu a batalha!")
            print('Derrota do jogador, fim do jogo.')
            return

    def check_victory(self):
        '''
        verifica se o jogador venceu a batalha.
        '''
        return self.enemy.hp <= 0 and self.player.hp > 0