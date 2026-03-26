n1 = n2 = 0

def ex26():
    global n1, n2
    n1 = int(input("Digite o primeiro: "))
    n2 = int(input("Digite o segundo: "))

    maior = max(n1, n2)
    menor = min(n1, n2)

    if maior % menor == 0:
        print("É múltiplo")
    else:
        print("Não é múltiplo")

def main():
    ex26()

main()