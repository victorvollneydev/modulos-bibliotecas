import random

def lancar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    total = dado1 + dado2
    return dado1, dado2, total


def menu():
    while True:
        print("\n MENU DE LANÇAMENTO DE DADOS ")
        print("1 - Lançar dados")
        print("2 - Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            d1, d2, soma = lancar_dados()
            print(f"\nDado 1 = {d1}, Dado 2 = {d2}, Soma = {soma}")
        elif opcao == "2":
            print("\nEncerrando... Até a próxima!")
            break
        else:
            print("\nOpção inválida. Tente novamente.")

menu()