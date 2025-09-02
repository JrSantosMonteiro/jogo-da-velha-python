import random

tabuleiro = [" " for _ in range(9)] #cria o tabuleiro com 9 espacos

estatisticas = {
    "rodadas": 0,
    "X": 0,
    "O": 0,
    "empates": 0
}

def mostra_estatistica():
    print(f'Rodadas: {estatisticas["rodadas"]}')
    print(f'Vitória de X: {estatisticas["X"]}')
    print(f'Vitória de O: {estatisticas["O"]}')
    print(f'Empates: {estatisticas["empates"]}')

def prox_jogada():
    
    while True:
        posicao = input('Em qual posicao deseja jogar: ') 
        print()
        try:
            temp = int(posicao) #verifica se o usuario digitou um numero
            
            if temp >= 1 and temp <= 9: #verifica se o usuario digitou um numero entre 1 e 9
                return temp
            else:
                print('Digite apenas numeros de 1 a 9')            
        except:
            print('Digite um numero!')


def escolhe_jogador():
    jogador = random.randint(1, 2)
    return jogador

def verifica_vitoria(simbolo):
    # combinações vencedoras (linhas, colunas e diagonais)
    combinacoes = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # linhas
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # colunas
        [0, 4, 8], [2, 4, 6]             # diagonais
    ]
    for combo in combinacoes:
        if all(tabuleiro[i] == simbolo for i in combo):
            return True
    return False #caso n execute o if, retorna false

def exibe_tabuleiro():
    print(f'_{tabuleiro[0]}_|_{tabuleiro[1]}_|_{tabuleiro[2]}_') 
    print(f'_{tabuleiro[3]}_|_{tabuleiro[4]}_|_{tabuleiro[5]}_') 
    print(f'_{tabuleiro[6]}_|_{tabuleiro[7]}_|_{tabuleiro[8]}_')
    
def jogo():
    jogadores = {1 : 'X', 2 : 'O'}
    quem_comeca = escolhe_jogador() 
    rodada = 0
    
    print('_1_|_2_|_3_')
    print('_4_|_5_|_6_')
    print('_7_|_8_|_9_')
    
    print(f'{jogadores[quem_comeca]} começa!')
    while rodada < 9:
        
        pos = prox_jogada()
        
        if tabuleiro[pos - 1] == ' ': #verifica se a posicao esta vazia antes de alterar
            tabuleiro[pos - 1] = jogadores[quem_comeca]
            exibe_tabuleiro()
            rodada += 1
        else:
            print('Posicao ja ocupada')
            continue
        
        if verifica_vitoria(jogadores[quem_comeca]): #verifica se ja tem alguma das combinacoes possiveis de vitoria
            print(f"Jogador {jogadores[quem_comeca]} venceu!")
            estatisticas[jogadores[quem_comeca]] += 1   # adiciona vitória
            estatisticas["rodadas"] += 1                # adiciona rodada
            return
        
        quem_comeca = 1 if quem_comeca == 2 else 2 #alterna na vez dos jogadores
        print()
        print(f'Vez do {jogadores[quem_comeca]}')
        
    print("Deu velha! Empate.") #caso o if nao seja executado executa esse print no final do codigo
    estatisticas["rodadas"] += 1
    estatisticas['empates'] += 1
    
def jogar_novamente():
    aux = input('Deseja jogar novamente? ').lower() 
    if 's' in aux:
        return True
    return False
    
jogo()
while jogar_novamente():
    tabuleiro = [" " for _ in range(9)]
    jogo()
    
mostra_estatistica()