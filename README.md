# Candy Mayhem

Candy Mayhem é um RPG roguelike de terminal em que doces enfrentam outros doces em batalhas por turnos. Explore um mundo açucarado, encontre inimigos, colete poções, melhore seus ataques e enfrente chefes enquanto avança de nível.

> O projeto está em desenvolvimento. Algumas telas, textos e sistemas ainda são básicos ou têm limitações descritas abaixo.

## Requisitos

- Python 3.12 ou superior
- Nenhuma dependência externa: o jogo usa apenas a biblioteca padrão do Python

## Como executar

Abra um terminal na pasta raiz do projeto e execute:

```bash
python main.py
```

No Windows, também é possível usar o launcher do Python:

```powershell
py -3.12 main.py
```

## Como jogar

O jogo começa no menu principal:

| Opção | Ação |
| --- | --- |
| 1 | Começar uma nova partida |
| 2 | Carregar a partida salva |
| 3 | Sair |

Durante a partida, escolha uma opção do menu de exploração:

| Opção | Ação |
| --- | --- |
| 1 | Explorar |
| 2 | Ver status do personagem |
| 3 | Ver ataques |
| 4 | Ver inventário e usar uma poção |
| 5 | Abrir a confeitaria e gastar açúcar para tentar obter um ataque |
| 6 | Salvar a partida |
| 7 | Sair da partida |

Ao explorar, um evento aleatório pode iniciar uma batalha, conceder uma poção, oferecer um ataque ou não encontrar nada. As batalhas são por turnos: escolha um ataque disponível ou fuja. Ataques têm dano e cooldown; ao vencer, o personagem ganha açúcar e sobe de nível. Após quatro inimigos comuns derrotados, um chefe fica pendente para a próxima exploração.

## Save e load

A opção **Save Game** grava uma partida em `saves/save_1.json`. A pasta e o arquivo são criados quando o primeiro save é feito; o arquivo está listado no `.gitignore` e não deve ser enviado ao repositório.

O save inclui o nível, inimigos comuns derrotados, estado de chefe pendente e dados do jogador: HP atual e máximo, açúcar, ataques, cooldowns e poções. Para continuar, escolha **Load Game** no menu principal.

### Limitações atuais do save

- Há um único slot de save (`save_1.json`); salvar novamente substitui o arquivo anterior.
- As listas globais de inimigos não são salvas. Ao carregar, inimigos derrotados podem voltar a aparecer.
- O estado do gerador aleatório não é persistido, então os próximos eventos e sorteios podem ser diferentes após carregar.
- O carregador aceita apenas a versão `1` do formato de save.

## Sistemas do jogo

- **Personagens:** personagens do jogador, inimigos comuns e chefes têm HP, ataques, açúcar, raridade e outros atributos.
- **Batalha:** ataques causam dano e respeitam cooldowns; fugir aplica cooldown aos ataques do jogador.
- **Exploração:** eventos aleatórios podem gerar inimigos, poções, ataques ou uma exploração sem encontro.
- **Progressão:** vitórias aumentam o nível; inimigos concedem açúcar, que pode ser usado na confeitaria.
- **Gacha e raridade:** personagens, ataques e poções são escolhidos de pools com pesos de raridade.
- **Inventário:** poções podem restaurar HP até o máximo do personagem.

## Estrutura do projeto

```text
.
├── core/
│   ├── game.py            # Loop principal, menus e progressão
│   └── save_manager.py    # Serialização e leitura do save JSON
├── entities/
│   ├── attack.py          # Ataques e cooldowns
│   └── character.py       # Personagens e atributos
├── gacha/
│   └── gacha.py           # Sorteios ponderados e raridades
├── generation_lists/
│   └── lists.py           # Pools e listas de nomes/conteúdo
├── items/
│   └── potion.py          # Poções de cura
├── systems/
│   ├── battle.py          # Sistema de batalha
│   ├── exploration.py     # Eventos, personagens e itens encontrados
│   └── rarity.py          # Raridades disponíveis
├── ui/
│   └── menu.py            # Menus de terminal
├── main.py                # Ponto de entrada
└── .gitignore
```

## Estado do desenvolvimento

O jogo já tem um ciclo jogável de exploração e batalha, personagens e ataques sorteados, poções, progressão por níveis e save/load em JSON. A quantidade de inimigos depende dos pools atualmente definidos no código.

<div align="center">

<br>

**Project Author:** [Yan Enrique (OYanEnrique)](https://github.com/OYanEnrique)  
*(Data Scientist | Machine Learning Engineer)*

</div>