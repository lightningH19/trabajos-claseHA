cantidad = int(input("¿De entre cuantos números quiere saber el máximo? "))

maximo = 0
for i in range(cantidad):
    numero = int(input("Escriba el siguiente número: "))
    if numero > maximo:
        maximo = numero

print()
print(f"El máximo es: {maximo}")