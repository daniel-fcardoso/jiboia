def some(*numeros):
    total = 0
    for n in numeros:
        total += n
    return total

def maior_numero(*numeros):
    for i, n in  enumerate(numeros):
        if i == 0:
            maior = n
        elif n > maior:
                maior = n
    return maior

def criar_lista_de_numeros(*numeros):
    lista = list()
    for n in numeros:
        lista.append(n)
    return lista




def mmc(n1,n2):
     return n1, n2

def mdc(n1,n2):
     return n1,n2