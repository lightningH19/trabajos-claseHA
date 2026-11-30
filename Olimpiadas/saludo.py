entradaini = input()
entradaspl = entradaini.split()
n = int(entradaspl[0])
k = bool(int(entradaspl[1]))
nombres = []

if k:
    for i in range(n):
        nombres.append(input())
    for j in nombres:
        print(f"Hola {j}")
else:
    for i in range(n):
        print("Hola OICV")