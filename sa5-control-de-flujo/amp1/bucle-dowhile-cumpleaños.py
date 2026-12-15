edad = 12
regalo = 10
regalo_total = 0

while True:
    print(f"A Sara le han regalado {regalo}€ este año.")
    regalo_total += regalo
    regalo = regalo *2
    edad += 1
    if regalo > 1000:
        print(f"A Sara le han regalado {regalo}€ este año.")
        regalo_total += regalo
        regalo = regalo *2
        edad += 1
        break

print(f"A Sara le han dado su último regalo a la edad de {edad} años.")
print(f"En total sus padres le han regalado {regalo_total}€. ¡Qué generosos!")