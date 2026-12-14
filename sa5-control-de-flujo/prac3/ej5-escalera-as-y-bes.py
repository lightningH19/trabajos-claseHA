altura = int(input("Escriba la altura que quiere que tenga la escalera: "))

for i in range(altura):
    if i%2 == 0:
        for j in range(i+1):
            print("A", end="")
    else:
        for j in range(i+1):
            print("B", end="")
    print()