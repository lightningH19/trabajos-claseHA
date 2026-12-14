numero_de_tablas = int(input("¿Cúantas tablas de multiplicar quiere? "))

for i in range(1, numero_de_tablas+1):
    for j in range(1, 11):
        print(f"{i} X {j} = {i*j}")
    print()