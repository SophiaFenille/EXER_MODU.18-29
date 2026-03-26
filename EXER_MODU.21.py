nota1 = nota2 = nota3 = nota4 = 0
def ex21():
    global nota1, nota2, nota3, nota4
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))
    nota4 = float(input("Nota 4: "))
    media = (nota1+nota2+nota3+nota4)/4
    if media >= 6:
        print("Aprovado")
    elif media >= 3:
        print("Exame")
    else:
        print("Retido")
def main():
    ex21()
main()