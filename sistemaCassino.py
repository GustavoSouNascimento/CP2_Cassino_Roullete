import os
import random
import time

# Variaveis

P1 = "Jogador 1"
P2 = "Jogador 2"
P3 = "Jogador 3"
BancaSaldo = 0

# Nomear Jogadores

os.system('cls')
menuOption = int(input("Deseja nomear os Jogadores?\n\n1 - Sim\n2 - Não\n\n"))

os.system('cls')
if menuOption == 1:
    P1 = str(input("Digite o nome do Jogador 1:\n\n"))
    os.system('cls')
    P2 = str(input("Digite o nome do Jogador 2:\n\n"))
    os.system('cls')
    P3 = str(input("Digite o nome do Jogador 3:\n\n"))

# Deposito de dinheiro

os.system('cls')
P1Saldo = float(input(f"Quanto {P1} gostária de depositar?\n\nR$: "))
os.system('cls')
P2Saldo = float(input(f"Quanto {P2} gostária de depositar?\n\nR$: "))
os.system('cls')
P3Saldo = float(input(f"Quanto {P3} gostária de depositar?\n\nR$: "))

#Funções

def P1MenuAposta():
    os.system('cls')
    global P1Aposta
    P1Aposta = float(input(f"Quanto {P1} gostária de apostar?\n\nR$: "))
    if P1Aposta > P1Saldo:
        os.system('cls')
        print("Saldo insuficiente")
        time.sleep(5)
        P1MenuAposta()

def P2MenuAposta():
    os.system('cls')
    global P2Aposta
    P2Aposta = float(input(f"Quanto {P2} gostária de apostar?\n\nR$: "))
    if P2Aposta > P2Saldo:
        os.system('cls')
        print("Saldo insuficiente")
        time.sleep(5)
        P2MenuAposta()


def P3MenuAposta():
    os.system('cls')
    global P3Aposta
    P3Aposta = float(input(f"Quanto {P3} gostária de apostar?\n\nR$: "))
    if P3Aposta > P3Saldo:
        os.system('cls')
        print("Saldo insuficiente")
        time.sleep(5)
        P3MenuAposta()

# Menu

while menuOption != 9:
    os.system('cls')
    menuOption = int(input(f" -==========-  Roleta  -==========-\n\n| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n1 - Unica\n2 - Dupla\n3 - Rua\n4 - Six\n5 - Coluna\n6 - Duzia\n7 - Par ou Impar\n\n8 - Consultar Saldo\n9 - Cancelar aposta\n\n"))
    if menuOption == 1:
        os.system('cls')
        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual numero {P1} deseja apostar?\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual numero {P2} deseja apostar?\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual numero {P3} deseja apostar?\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if P1Chute == roleta:
            P1Ganho = P1Aposta * 35
            P1Saldo = P1Saldo + P1Ganho
            print(f"{P1} Ganhou {P1Ganho:.2f}!")
        else:
            BancaSaldo = BancaSaldo + P1Aposta
            P1Saldo = P1Saldo - P1Aposta
            print(f"{P1} Perdeu {P1Aposta:.2f}")

        if P2Chute == roleta:
            P2Ganho = P2Aposta * 35
            P2Saldo = P2Saldo + P2Ganho
            print(f"{P2} Ganhou {P2Ganho:.2f}!")
        else:
            BancaSaldo = BancaSaldo + P2Aposta
            P2Saldo = P2Saldo - P2Aposta
            print(f"{P2} Perdeu {P2Aposta:.2f}")

        if P3Chute == roleta:
            P3Ganho = P3Aposta * 35
            P3Saldo = P3Saldo + P3Ganho
            print(f"{P3} Ganhou {P3Ganho:.2f}!")
        else:
            BancaSaldo = BancaSaldo + P3Aposta
            P3Saldo = P3Saldo - P3Aposta
            print(f"{P3} Perdeu {P3Aposta:.2f}")
        
        print(f"\n\nNumero da Roleta: {roleta}")
        print(f"Saldo total da Banca: {BancaSaldo}")
        time.sleep(10)
    elif menuOption == 2:
        os.system('cls')
        permDupla = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 25]
        
        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nQual o primeiro numero da dupla que {P1} deseja apostar?\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nQual o primeiro numero da dupla que {P2} deseja apostar?\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nQual o primeiro numero da dupla que {P3} deseja apostar?\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if (P1Chute in permDupla) or ((P1Chute + 1) in permDupla) == True:
            P1Dupla = [P1Chute]
            P1Dupla.append(P1Chute + 1)
            if (roleta in P1Dupla) == True:
                P1Ganho = P1Aposta * 17
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        else:
            print("Aposta Invalida")

        if (P2Chute in permDupla) or ((P2Chute + 1) in permDupla) == True:
            P2Dupla = [P2Chute]
            P2Dupla.append(P2Chute + 1)
            if (roleta in P2Dupla) == True:
                P2Ganho = P2Aposta * 17
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        else:
            print("Aposta Invalida")

        if (P3Chute in permDupla) or ((P3Chute + 1) in permDupla) == True:
            P3Dupla = [P3Chute]
            P3Dupla.append(P3Chute + 1)
            if (roleta in P3Dupla) == True:
                P3Ganho = P3Aposta * 17
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
        else:
            print("Aposta Invalida")

        print(f"\n\nNumero da Roleta: {roleta}")
        print(f"Saldo total da Banca: {BancaSaldo}")
        time.sleep(10)
    elif menuOption == 3:
        os.system('cls')
        permRua = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34]

        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Rua {P1} deseja apostar?\n(Selecione apenas o primeiro numero da Rua.)\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Rua {P2} deseja apostar?\n(Selecione apenas o primeiro numero da Rua.)\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Rua {P3} deseja apostar?\n(Selecione apenas o primeiro numero da Rua.)\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if (P1Chute in permRua) == True:
            P1Rua = [P1Chute]
            P1Rua.append(P1Chute + 1)
            P1Rua.append(P1Chute + 2)
            if (roleta in P1Rua) == True:
                P1Ganho = P1Aposta * 11
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        else:
            print("Valor invalido")

        if (P2Chute in permRua) == True:
            P2Rua = [P2Chute]
            P2Rua.append(P2Chute + 1)
            P2Rua.append(P2Chute + 2)
            if (roleta in P2Rua) == True:
                P2Ganho = P2Aposta * 11
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        else:
            print("Valor invalido")

        if (P3Chute in permRua) == True:
            P3Rua = [P3Chute]
            P3Rua.append(P3Chute + 1)
            P3Rua.append(P3Chute + 2)
            if (roleta in P3Rua) == True:
                P3Ganho = P3Aposta * 11
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")       
        else:
            print("Valor invalido")

        print(f"\n\nNumero da Roleta: {roleta}")
        print(f"Saldo total da Banca: {BancaSaldo}")

        time.sleep(10)
    elif menuOption == 4:
        os.system('cls')

        permSix = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31]

        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Six {P1} deseja apostar?\n(Selecione apenas o primeiro numero do Six.)\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Six {P2} deseja apostar?\n(Selecione apenas o primeiro numero do Six.)\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\nEm qual Six {P3} deseja apostar?\n(Selecione apenas o primeiro numero do Six.)\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if (P1Chute in permSix) == True:
            P1Six = [P1Chute]
            P1Six.append(P1Chute + 1)
            P1Six.append(P1Chute + 2)
            P1Six.append(P1Chute + 3)
            P1Six.append(P1Chute + 4)
            P1Six.append(P1Chute + 5)
            if (roleta in P1Six) == True:
                P1Ganho = P1Aposta * 5
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        else:
            print("Opção invalida")
        
        if (P2Chute in permSix) == True:
            P2Six = [P2Chute]
            P2Six.append(P2Chute + 1)
            P2Six.append(P2Chute + 2)
            P2Six.append(P2Chute + 3)
            P2Six.append(P2Chute + 4)
            P2Six.append(P2Chute + 5)
            if (roleta in P2Six) == True:
                P2Ganho = P2Aposta * 5
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        else:
            print("Opção invalida")
        
        if (P3Chute in permSix) == True:
            P3Six = [P3Chute]
            P3Six.append(P3Chute + 1)
            P3Six.append(P3Chute + 2)
            P3Six.append(P3Chute + 3)
            P3Six.append(P3Chute + 4)
            P3Six.append(P3Chute + 5)
            if (roleta in P3Six) == True:
                P3Ganho = P3Aposta * 5
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
        else:
            print("Opção invalida")

        print(f"\n\nNumero da Roleta: {roleta}") 
        print(f"Saldo total da Banca: {BancaSaldo:.2f}")
        time.sleep(10)
    elif menuOption == 5:
        os.system('cls')

        permColuna = [1, 2, 3]

        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P1}, Qual coluna deseja apostar?\n(Selecione apenas o primeiro numero da coluna.)\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P2}, Qual coluna deseja apostar?\n(Selecione apenas o primeiro numero da coluna.)\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P3}, Qual coluna deseja apostar?\n(Selecione apenas o primeiro numero da coluna.)\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if (P1Chute in permColuna) == True:
            P1Coluna = [P1Chute]
            colunaCount = P1Chute
            c = 1
            while c != 12:
                colunaCount = colunaCount + 3
                P1Coluna.append(colunaCount)
                c = c + 1
            c = 1
            if (roleta in P1Coluna) == True:
                P1Ganho = P1Aposta * 2
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        else:
            print("Opção invalida.")

        if (P2Chute in permColuna) == True:
            P2Coluna = [P2Chute]
            colunaCount = P2Chute
            c = 1
            while c != 12:
                colunaCount = colunaCount + 3
                P2Coluna.append(colunaCount)
                c = c + 1
            c = 1
            if (roleta in P2Coluna) == True:
                P2Ganho = P2Aposta * 2
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        else:
            print("Opção invalida.")

        if (P3Chute in permColuna) == True:
            P3Coluna = [P3Chute]
            colunaCount = P3Chute
            c = 1
            while c != 12:
                colunaCount = colunaCount + 3
                P3Coluna.append(colunaCount)
                c = c + 1
            c = 1
            if (roleta in P3Coluna) == True:
                P3Ganho = P3Aposta * 2
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
        else:
            print("Opção invalida.")
        
        print(f"\n\nNumero da Roleta: {roleta}") 
        print(f"Saldo total da Banca: {BancaSaldo:.2f}")
        time.sleep(10)
    elif menuOption == 6:
        os.system('cls')

        permDuzia = [1, 13, 25]

        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P1}, Qual Duzia deseja apostar?\n(Selecione apenas o primeiro numero da Duzia.)\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P2}, Qual Duzia deseja apostar?\n(Selecione apenas o primeiro numero da Duzia.)\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P3}, Qual Duzia deseja apostar?\n(Selecione apenas o primeiro numero da Duzia.)\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if (P1Chute in permDuzia) == True:
            P1Duzia = [P1Chute]
            duziaCount = P1Chute
            c = 1
            while c != 12:
                duziaCount = duziaCount + 1
                P1Duzia.append(duziaCount)
                c = c + 1
            c = 1
            if (roleta in P1Duzia) == True:
                P1Ganho = P1Aposta * 2
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        else:
            print("Opção invalida.")

        if (P2Chute in permDuzia) == True:
            P2Duzia = [P2Chute]
            duziaCount = P2Chute
            c = 1
            while c != 12:
                duziaCount = duziaCount + 1
                P2Duzia.append(duziaCount)
                c = c + 1
            c = 1
            if (roleta in P2Duzia) == True:
                P2Ganho = P2Aposta * 2
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        else:
            print("Opção invalida.")

        if (P3Chute in permDuzia) == True:
            P3Duzia = [P3Chute]
            duziaCount = P3Chute
            c = 1
            while c != 12:
                duziaCount = duziaCount + 1
                P3Duzia.append(duziaCount)
                c = c + 1
            c = 1
            if (roleta in P3Duzia) == True:
                P3Ganho = P3Aposta * 2
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
        else:
            print("Opção invalida.")
        
        print(f"\n\nNumero da Roleta: {roleta}") 
        print(f"Saldo total da Banca: {BancaSaldo:.2f}")
        time.sleep(10)
    elif menuOption == 7:
        os.system('cls')

        P1MenuAposta()
        P2MenuAposta()
        P3MenuAposta()

        os.system('cls')
        P1Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P1}, Par ou Impar?\n\n1 - Par\n2 - Impar\n\n"))
        os.system('cls')
        P2Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P2}, Par ou Impar?\n\n1 - Par\n2 - Impar\n\n"))
        os.system('cls')
        P3Chute = int(input(f"| 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 |\n| 2 | 5 | 8 | 11 | 14 | 17 | 20 | 23 | 26 | 29 | 32 | 35 |\n| 1 | 4 | 7 | 10 | 13 | 16 | 19 | 22 | 25 | 28 | 31 | 34 |\n\n{P3}, Par ou Impar?\n\n1 - Par\n2 - Impar\n\n"))

        roleta = random.randint(0, 37)
        os.system('cls')

        if P1Chute == 1:
            if roleta % 2 == 0:
                P1Ganho = P1Aposta * 1
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
        elif P1Chute == 2:
            if roleta % 2 == 0:
                BancaSaldo = BancaSaldo + P1Aposta
                P1Saldo = P1Saldo - P1Aposta
                print(f"{P1} Perdeu {P1Aposta:.2f}")
            else:
                P1Ganho = P1Aposta * 1
                P1Saldo = P1Saldo + P1Ganho
                print(f"{P1} Ganhou {P1Ganho:.2f}!")
        else:
            print("Opção Invalida")

        if P2Chute == 1:
            if roleta % 2 == 0:
                P2Ganho = P2Aposta * 1
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
        elif P2Chute == 2:
            if roleta % 2 == 0:
                BancaSaldo = BancaSaldo + P2Aposta
                P2Saldo = P2Saldo - P2Aposta
                print(f"{P2} Perdeu {P2Aposta:.2f}")
            else:
                P2Ganho = P2Aposta * 1
                P2Saldo = P2Saldo + P2Ganho
                print(f"{P2} Ganhou {P2Ganho:.2f}!")
        else:
            print("Opção Invalida")

        if P3Chute == 1:
            if roleta % 2 == 0:
                P3Ganho = P3Aposta * 1
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
            else:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
        elif P3Chute == 2:
            if roleta % 2 == 0:
                BancaSaldo = BancaSaldo + P3Aposta
                P3Saldo = P3Saldo - P3Aposta
                print(f"{P3} Perdeu {P3Aposta:.2f}")
            else:
                P3Ganho = P3Aposta * 1
                P3Saldo = P3Saldo + P3Ganho
                print(f"{P3} Ganhou {P3Ganho:.2f}!")
        else:
            print("Opção Invalida")

        print(f"\n\nNumero da Roleta: {roleta}") 
        print(f"Saldo total da Banca: {BancaSaldo:.2f}")
        time.sleep(10)
    elif menuOption == 8:
        os.system('cls')
        print(f"{P1}\nR${P1Saldo:.2f}\n\n{P2}\nR${P2Saldo:.2f}\n\n{P3}\nR${P3Saldo:.2f}\n\nSaldo da banca\nR${BancaSaldo:.2f}")
        time.sleep(10)
    elif menuOption == 9:
        os.system('cls')
    else:
        os.system('cls')
        print("Valor Incorreto.")
        time.sleep(10)
    