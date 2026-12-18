def calcularBase(precio_total_funcion, iva_funcion):
    baseimponible = precio_total_funcion / (1+iva_funcion/100)
    return baseimponible

def calcularIva(precio_total_funcion, iva_funcion):
    baseimponible = precio_total_funcion / (1+iva_funcion/100)
    importe_iva = precio_total_funcion - baseimponible
    return importe_iva

precio_total = float(input("¿Cuál es el precio total? "))
iva = float(input("¿Cuál es el iva que se ha aplicado? "))

print(f"Base imponible: {calcularBase(precio_total, iva):>12.2f}")
print(f"Impuestos del {iva}%: {calcularIva(precio_total, iva):>7.2f}")
print(f"Total a pagar: {precio_total:>13.2f}")
print()

#Solución más eficiente. Unifico las funciones e imprimo las variables asignadas

def calcularTodo(precio_total_funcion, iva_funcion):
    baseimponible2 = precio_total_funcion / (1+iva_funcion/100)
    importe_iva2 = precio_total_funcion - baseimponible2
    print(f"Base imponible: {baseimponible2:>12.2f}")
    print(f"Impuestos del {iva}%: {importe_iva2:>7.2f}")
    print(f"Total a pagar: {precio_total:>13.2f}")

calcularTodo(precio_total, iva)

