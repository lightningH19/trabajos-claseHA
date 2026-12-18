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
