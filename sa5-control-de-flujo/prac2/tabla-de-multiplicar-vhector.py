#Solicitamos la entrada de datos
numero = int(input("Introduce un número(de 1 al 100): "))
ancho = int(input("Introduce el ancho de salilda (de 10 a 20): "))

#Dividimos el ancho total en dos zonas: un tercio y dos tercios
#Restamos un caracter porque el igual se pondrá literal
ancho1 = (ancho-1)/3
ancho2 = ancho1*2
ancho1 = round(ancho1)
ancho2 = round(ancho2)

#Sacamos la tabla de multiplicar usando los anchos y la alineación
for i in range(1,11):
    linea1 = f"{numero} x {i}"
    linea2 = f"{numero * i}"
    cadena = f"{linea1:<{ancho2}}={linea2:>{ancho1}}"
    print(cadena)