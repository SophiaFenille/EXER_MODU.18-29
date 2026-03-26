def ex27(voltas, metros, tempo):
    distancia_km = (voltas * metros) / 1000
    tempo_horas = tempo / 60
    velocidade = distancia_km / tempo_horas

    print(f"Velocidade média: {velocidade:.2f} km/h")

def main():
    voltas = int(input("Voltas: "))
    metros = float(input("Metros: "))
    tempo = float(input("Tempo (min): "))
    ex27(voltas, metros, tempo)

main()