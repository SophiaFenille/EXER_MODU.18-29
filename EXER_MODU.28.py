def ex28(preco, venda):
    if venda < 500 and preco < 30:
        novo = preco * 1.10
    elif venda < 1000 and preco < 80:
        novo = preco * 1.15
    elif venda >= 1000 or preco >= 80:
        novo = preco * 0.95
    else:
        novo = preco

    print(f"Novo preço: {novo:.2f}")

def main():
    preco = float(input("Preço: "))
    venda = float(input("Venda mensal: "))
    ex28(preco, venda)

main()