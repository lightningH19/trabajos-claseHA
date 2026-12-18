import math

def calcularAreaCirculo(diametrof):
    area_circulo = 2*math.pi*(diametro**2)
    return area_circulo

def calcularVolumenCilindro(diametrof, alturaf):
    volumen_cilindro = calcularAreaCirculo(diametro) * altura
    return volumen_cilindro
#Entiendo que quieras que practique el meter una función dentro de otra. 
# Pero se puede hacer más eficiente; o calculando el área del círculo en la función o guardar el valo en una variable.
# Así no se ejecuta la función del círculo entera cada vez.

diametro = float(input("Escriba el diámetro del círculo base (en metros): "))
altura = float(input("Escriba la altura del cilindro (en metros): "))

print(f"El volumen del cilindro es: {round(calcularVolumenCilindro(diametro, altura), 3)} metros cúbicos.")