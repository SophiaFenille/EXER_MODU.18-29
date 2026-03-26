n1 = 0

def ex24():
    global n1
    n1 = int(input("Digite um número: "))

    if n1 % 2 == 0 and n1 % 3 == 0:
        print("Divisível por 2 e 3")
    else:
        print("Não é divisível por 2 e 3")

def main():
    ex24()

main()