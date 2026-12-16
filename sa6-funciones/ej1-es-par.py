def esMultiplo(numero, base):
    if numero%base == 0:
        return True
    else:
        return False

numero_a_comprobar = int(input("¿Que número quieres comprobar que sea par? "))
print()

#Opción de print directa
print(f"¿Es {numero_a_comprobar} par? {esMultiplo(numero_a_comprobar, 2)}")

#Opción de print estilizada
if esMultiplo(numero_a_comprobar, 2):
    print(f"{numero_a_comprobar} Es par.")
else:
    print(f"{numero_a_comprobar} No es par.")