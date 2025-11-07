"""def suma(lista):
    suma=0
    for elemen in lista:
        suma+=elemen
    return suma
lista=[1,2,3,4]
print(suma(lista))

def suma_opti():
    num=[1,2,3,4,5,5,5]
    resul = sum(num)
    print(resul)

suma_opti()"""

def sum_par():
    res= sum(num for num in nume if num % 2 == 0 )
    return res

nume=[1,6,7,8,12]
res = sum_par()
print(res)