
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
                    self.player.attack[0].cooldown_remaining = self.player.attack[0].cooldown
                    return
                case _:
                    print("Opção inválida. Tente novamente.")

    def process_turn(self):
        '''
        processa o turno do jogador e do inimigo.
        '''
        
        self.is_turn(self.player, self.enemy)
        
        print(self.enemy)

        if self.check_victory():
            print(f"{self.player.name} venceu a batalha!")
            # penalidade caso fuja mantem cooldown, ganhando reseta
            self.player.attack[0].cooldown_remaining = 0
            return

        self.is_turn(self.enemy, self.player)
            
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

    def atk_turn(self, attacker, defender):
        '''
        processa o turno de ataque de um personagem.
        '''
        atk_is_available = attacker.attack[0].is_available()
        
        if atk_is_available:
            print(f'{attacker.name} atacou {defender.name} com {attacker.attack[0].name} causando {attacker.attack[0].damage} de dano.')

        defender.take_damage(attacker.attack[0].use())
        
        if not atk_is_available:
            attacker.attack[0].reduce_cooldown()

    def is_turn(self, player, enemy):
        print(f'===== Turno do {player.nickname}: =====')
        print(player)
        self.atk_turn(player, enemy)

        
        