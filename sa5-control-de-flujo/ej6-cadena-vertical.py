cadena = input("Escriba una frase/palabra qualquiera: ")
print(f"La longitud de lo que has escrito es: {len(cadena)}")

for i in range(len(cadena)):
    print(cadena[i:i+1])