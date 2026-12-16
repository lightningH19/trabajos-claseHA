nota = int(input("Introduzca la nota del alumno: "))
print()

match nota:
    case 0|1|2|3|4:
        print(f"Un {nota} es un insuficiente.")
    case 5:
        print(f"Un {nota} es un suficiente.")
    case 6:
        print(f"Un {nota} es un bien.")
    case 7|8:
        print(f"Un {nota} es un notable.")
    case 9|10:
        print(f"Un {nota} es un sobresaliente.")
    case _:
        print(f"{nota} no es una nota válida.")