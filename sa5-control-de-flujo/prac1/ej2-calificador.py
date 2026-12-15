nota = float(input("Escriba la nota del alumno: "))
print("las notas se redondean.")

if nota < 5:
    print(f"Ha sacado un {nota}, insuficiente.")
elif nota < 6:
    print(f"Ha sacado un {nota}, suficiente.")
elif nota < 7:
    print(f"Ha sacado un {nota}, bien.")
elif nota < 9:
    print(f"Ha sacado un {nota}, notable.")
else:
    print(f"Ha sacado un {nota}, sobresaliente.")