print("Sé sumar números")
print("Vamos a sumar números")

cantidad = int(input("Dime cuantos números quieres que sumenos: "))
if cantidad < 2:
    print("Para poder sumar hay que tener al menos 2 números.")
else:
    contador=0
    suma=0
    while contador != cantidad:
       numero = int(input(f"Dame el número {contador}: "))
       contador += 1
       suma += numero
    print(f"La suma de los {cantidad} números es {suma}. ")
