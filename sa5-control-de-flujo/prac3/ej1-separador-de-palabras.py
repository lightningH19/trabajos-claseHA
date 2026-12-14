frase = input("Introduzca una frase: ")

for i in range(len(frase)):
    if frase[i] != " ":
        print(frase[i], end="")
    else:
        print()
print()