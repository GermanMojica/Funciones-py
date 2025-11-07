lista_tuplas = [(1, 2, 3), (5, 6, 7), (2, 3, 5), (8, 9, 10)]
num = 6
resultado = []

for tupla in lista_tuplas:
    for elemento in tupla:
        if elemento >= num:
            resultado.append(tupla)
            break

print(resultado)  
