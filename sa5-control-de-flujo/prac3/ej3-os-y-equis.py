for i in range(10):
    for j in range(20):
        posicion = j+(i*20)+1
        if posicion%7 == 0:
            print("X", end="")
        else:
            print("O", end="")
    print()