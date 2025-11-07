lista=[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
resultados=[]
for sublista in lista:
    n1=0
    for elemento in  sublista:
        n1 += elemento
    resultados.append(n1)
print (resultados)
