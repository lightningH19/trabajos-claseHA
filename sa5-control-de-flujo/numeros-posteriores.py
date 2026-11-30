n1 = int(input("Escriba el número inicial: "))
n2 = int(input("Escriba cuantos números siguientes quiere conocer: "))
for i in range(n2):
    print(n2+i, end=", ")
else:
    print(n2+i+1, end=".\n")
