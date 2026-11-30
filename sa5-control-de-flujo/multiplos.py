mult = int(input("Escriba el número a multiplicar: "))
maxi = int(input("Escriba el número hasta el que conocer los múltiplos del primero: "))
produc = 0
i = 0

while produc < maxi:
    produc = mult * i
    if produc > maxi:
        break
    print(produc)
    i = i + 1
print()

produc = 0
for i in range(maxi + 1):
    if produc < maxi:
        produc = mult * i
        if produc > maxi:
            break
        print(produc)

#Necesité poner los breaks porque en conbinaciones de una diferencia menor al número a multiplicar (Ej: 2, 3) escribía multiplos que superában el máximo