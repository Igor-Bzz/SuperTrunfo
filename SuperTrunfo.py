import random

# Gabarito de índices: 0=Nome, 1=Velocidade, 2=Tanque, 3=Ano
gabarito = ["Nome", "Velocidade (km/h)", "Tanque (litros)", "Ano (int)"]

# Baralho original representado por lista de listas
baralho_base = [
    ["Toyota Yaris Cross", 175, 36, 2024],
    ["Ferrari F40", 324, 120, 1987],
    ["Lamborghini Aventador", 350, 90, 2011],
    ["Bugatti Chiron", 420, 100, 2016],
    ["Porsche 911", 310, 64, 2023],
    ["McLaren P1", 350, 72, 2013],
    ["Audi R8", 330, 83, 2021],
    ["BYD Song Plus", 170, 60, 2023]
]

def jogar(multiplayer):
    # Cria uma cópia do baralho para não alterar a base original
    baralho = [carta[:] for carta in baralho_base]
    random.shuffle(baralho)

    # Distribuição de cartas
    meio = len(baralho) // 2
    mao_jogador1 = baralho[:meio]
    mao_jogador2 = baralho[meio:]
    
    monte_espera = []
    turno_j1 = True # Controla de quem é a vez

    # Loop principal da partida
    while len(mao_jogador1) > 0 and len(mao_jogador2) > 0:
        print("\n" + "="*50)
        print(f"PLACAR: J1 ({len(mao_jogador1)}) vs J2 ({len(mao_jogador2)}) | Monte de Espera: {len(monte_espera)}")
        print("="*50)

        # Remove a carta do topo de cada jogador
        c1 = mao_jogador1.pop(0)
        c2 = mao_jogador2.pop(0)

        if turno_j1:
            print("*** VEZ DO JOGADOR 1 ***")
            print(f"Sua Carta: {c1[0]}")
            print(f"1 - {gabarito[1]}: {c1[1]}")
            print(f"2 - {gabarito[2]}: {c1[2]}")
            print(f"3 - {gabarito[3]}: {c1[3]}")
            
            # Validação de input para evitar erro se digitar texto vazio ou letras
            while True:
                escolha_str = input("Escolha o atributo pelo índice (1, 2 ou 3): ")
                if escolha_str in ['1', '2', '3']:
                    escolha = int(escolha_str)
                    break
                print("Erro: Digite apenas os números 1, 2 ou 3.")
        else:
            if multiplayer:
                print("*** VEZ DO JOGADOR 2 ***")
                print(f"Sua Carta: {c2[0]}")
                print(f"1 - {gabarito[1]}: {c2[1]}")
                print(f"2 - {gabarito[2]}: {c2[2]}")
                print(f"3 - {gabarito[3]}: {c2[3]}")
                
                while True:
                    escolha_str = input("Escolha o atributo pelo índice (1, 2 ou 3): ")
                    if escolha_str in ['1', '2', '3']:
                        escolha = int(escolha_str)
                        break
                    print("Erro: Digite apenas os números 1, 2 ou 3.")
            else:
                print("*** VEZ DA MÁQUINA (J2) ***")
                escolha = random.randint(1, 3)
                print(f"A Máquina escolheu: {escolha} - {gabarito[escolha]}")

        v1 = c1[escolha]
        v2 = c2[escolha]

        print(f"\n--- BATALHA DE {gabarito[escolha].upper()} ---")
        print(f"J1 [{c1[0]}]: {v1}  vs  J2 [{c2[0]}]: {v2}")

        # Comparação e resultado
        if v1 > v2:
            print(">>> JOGADOR 1 VENCEU A RODADA! <<<")
            mao_jogador1.extend([c1, c2])
            if monte_espera:
                mao_jogador1.extend(monte_espera)
                monte_espera.clear()
                print("E levou as cartas acumuladas no monte de espera!")
            turno_j1 = True
            
        elif v2 > v1:
            print(">>> JOGADOR 2 VENCEU A RODADA! <<<")
            mao_jogador2.extend([c2, c1])
            if monte_espera:
                mao_jogador2.extend(monte_espera)
                monte_espera.clear()
                print("E levou as cartas acumuladas no monte de espera!")
            turno_j1 = False
            
        else:
            print(">>> EMPATE! Cartas enviadas ao monte de espera. <<<")
            monte_espera.extend([c1, c2])
            turno_j1 = not turno_j1 # Em empate, passa a vez para o outro escolher

    # Declaração do Vencedor
    print("\n" + "#"*40)
    if len(mao_jogador1) == 0:
        print("          JOGADOR 2 VENCEU O JOGO!          ")
    else:
        print("          JOGADOR 1 VENCEU O JOGO!          ")
    print("#"*40 + "\n")


def menu():
    while True:
        print("\n======== MENU SUPER TRUNFO ========")
        print("1. Single Player (Você vs Máquina)")
        print("2. Dual Player (Você vs Amigo)")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            jogar(multiplayer=False)
        elif opcao == '2':
            jogar(multiplayer=True)
        elif opcao == '3':
            print("Saindo do jogo...")
            break
        else:
            print("Opção inválida! Digite 1, 2 ou 3.")

if __name__ == "__main__":
    menu()
    