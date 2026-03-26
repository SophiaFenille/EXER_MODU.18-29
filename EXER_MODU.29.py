def ex29(tipo, valor):
    if tipo == 1:
        valor_final = valor * 1.03
    elif tipo == 2:
        valor_final = valor * 1.05
    else:
        print("Tipo inválido")
        return

    print(f"Valor final: {valor_final:.2f}")

def main():
    tipo = int(input("Tipo (1 ou 2): "))
    valor = float(input("Valor: "))
    ex29(tipo, valor)

main()