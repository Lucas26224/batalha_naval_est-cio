import random

# Configurações do Jogo
TAMANHO_TABULEIRO = 8
NUM_NAVIOS = 5

def criar_tabuleiro_vazio():
    # Cria uma matriz 8x8 preenchida com pontos (água)
    # '.' = Água desconhecida
    return [['.' for _ in range(TAMANHO_TABULEIRO)] for _ in range(TAMANHO_TABULEIRO)]

def posicionar_navios_aleatoriamente(tabuleiro_secreto):
    # Coloca os navios ('N') escondidos no tabuleiro secreto
    navios_colocados = 0
    while navios_colocados < NUM_NAVIOS:
        linha = random.randint(0, TAMANHO_TABULEIRO - 1)
        coluna = random.randint(0, TAMANHO_TABULEIRO - 1)
        
        # Verifica se já não tem um navio nessa posição
        if tabuleiro_secreto[linha][coluna] == '.':
            tabuleiro_secreto[linha][coluna] = 'N'
            navios_colocados += 1
    return tabuleiro_secreto

def imprimir_tabuleiro(tabuleiro_jogador):
    print("\n  " + " ".join([str(i) for i in range(TAMANHO_TABULEIRO)])) # Cabeçalho das colunas
    for i, linha in enumerate(tabuleiro_jogador):
        # Imprime o número da linha seguido pelo conteúdo da linha
        print(f"{i} " + " ".join(linha))

def obter_tiro_jogador(tabuleiro_jogador):
    while True:
        try:
            entrada = input("\nDigite linha e coluna do tiro (ex: 3 4): ").split()
            if len(entrada) != 2:
                print("Erro: Digite dois números separados por espaço.")
                continue
            
            linha, coluna = int(entrada[0]), int(entrada[1])
            
            if not (0 <= linha < TAMANHO_TABULEIRO and 0 <= coluna < TAMANHO_TABULEIRO):
                print(f"Erro: Coordenadas fora do tabuleiro (0 a {TAMANHO_TABULEIRO-1}).")
            elif tabuleiro_jogador[linha][coluna] != '.':
                print("Você já atirou nessa posição! Tente outra.")
            else:
                # Se passou por todas as verificações, retorna o tiro válido
                return linha, coluna
        except ValueError:
             print("Erro: Entrada inválida. Use apenas números.")

# --- Função Principal do Jogo ---
def jogar_batalha_naval():
    print("--- BEM-VINDO À BATALHA NAVAL TERMINAL ---")
    print(f"Existem {NUM_NAVIOS} navios (de 1 casa) escondidos no tabuleiro {TAMANHO_TABULEIRO}x{TAMANHO_TABULEIRO}.")
    print("Legenda: '.' = Água | 'X' = Fogo (Acerto) | '-' = Erro (Água)")
    
    # 1. Cria os dois tabuleiros
    # O secreto sabe onde estão os 'N' (Navios)
    tabuleiro_secreto = criar_tabuleiro_vazio()
    posicionar_navios_aleatoriamente(tabuleiro_secreto)
    
    # O do jogador começa vazio e só mostra onde ele já atirou
    tabuleiro_jogador = criar_tabuleiro_vazio()
    
    navios_restantes = NUM_NAVIOS
    tentativas = 0
    
    # 2. Loop principal do jogo
    while navios_restantes > 0:
        imprimir_tabuleiro(tabuleiro_jogador)
        print(f"\nNavios restantes: {navios_restantes} | Tentativas: {tentativas}")
        
        # Pega a jogada
        linha, coluna = obter_tiro_jogador(tabuleiro_jogador)
        tentativas += 1
        
        # Verifica o tiro no tabuleiro secreto
        if tabuleiro_secreto[linha][coluna] == 'N':
            print(f"\n>>> FOGO! Você acertou um navio na posição ({linha}, {coluna})! <<<")
            tabuleiro_jogador[linha][coluna] = 'X' # Marca acerto
            navios_restantes -= 1
        else:
            print(f"\n>>> Água. Tiro na posição ({linha}, {coluna}) errou o alvo. <<<")
            tabuleiro_jogador[linha][coluna] = '-' # Marca erro
            
    # Fim de jogo
    imprimir_tabuleiro(tabuleiro_jogador)
    print(f"\nPARABÉNS! Você afundou todos os {NUM_NAVIOS} navios em {tentativas} tentativas.")

# Executa o jogo
if __name__ == "__main__":
    # Se quiser "roubar" para testar, descomente a linha abaixo para ver onde os navios estão antes de começar
    # print("MODO CHEAT ATIVADO (Navios escondidos):")
    # temp_secreto = criar_tabuleiro_vazio()
    # posicionar_navios_aleatoriamente(temp_secreto)
    # imprimir_tabuleiro(temp_secreto)
    # print("-" * 20)
    
    jogar_batalha_naval()