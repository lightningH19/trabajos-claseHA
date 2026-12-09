
def comprobar_primos(numero):
    if (numero == 1) or (numero == 2) or (numero == 3) or (numero == 5) or (numero == 7) or (numero == 11):
        return numero
    if (numero % 2 == 0) or (numero % 3 == 0) or (numero % 5 == 0) or (numero % 7 == 0) or (numero % 11 == 0):
        pass
    else:
        return numero

def entrada(veces):
    for i in range(veces):
        entradaini = input()
        entradaspl = entradaini.split()
        n = int(entradaspl[0])
        k = int(entradaspl[1])
        lista.append(n)
        lista.append(k)
    
def execute(veles):
    for j in range(0, veles*2, 2):
        iniz = int(lista[j])
        num = int(lista[j + 1])
        numerosdados = 0
        salida =""
        if num == 0:
            if bool(comprobar_primos(iniz)) == True:
                print("SI")
            else:
                print("NO")
        else:    
            while numerosdados < num:
                for i in range(iniz+1, 10000):
                    if bool(comprobar_primos(i)) == True:
                        salida = salida + str(i) + " "
                        #print(i, end=" ")
                        numerosdados = numerosdados + 1
                    if numerosdados==num:
                        break
                print(salida.rstrip())


t = int(input())
lista = []

entrada(t)
execute(t)
#Niggers
