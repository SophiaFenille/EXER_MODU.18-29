a = b = c = 0
def ex20():
    global a,b, c
    a = float(input("A: "))
    b = float(input("B: "))
    c = float(input("C: "))
    delta = b**2 - 4*a*c
    if delta <0:
        print ("Não existem raízes reais: ")
    else: 
        x1 = (-b + delta**0.5)/(2*a)
        x2 = (-b - delta**0.5)/(2*a)
        print("Raízes:", x1,x2)
def main():
    ex20()
main()