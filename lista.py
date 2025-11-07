lista = ["hola", 3, 2.5, True, "lista1"]

print(lista[0])

"""
#  METODOS

#cambiar valor 
lista[2] = 7.4
lista[0] = "bye"
lista[1] = 9
lista[3] = False

print(lista)

#agrega al final un valor
lista.append(8)
lista.append(False)
lista.append(5)
lista.append("Fin")
print(lista)

#agrega en cualquier posicion, muchas veces utilizado para agregar al principio
lista.insert(0,4)
lista.insert(0,"mundo")
lista.insert(0,True)
print(lista)

#Clear elimina la lista
lista.clear()
print(lista)

#Remueve por el valor o nombre
lista.remove("hola")
print(lista)

#pop elimina por su indice
lista.pop(0)
print(lista)

#metodo index 
pos=lista.index("lista1")
print(pos)"""






# FUNCIONES
# LEN:
#es utilizado para contar
"""print(len(lista))"""

#DEL:
#es utilizado para borrar (no devuelve nada)
"""print(lista)
del(lista[1:3])
print(lista)"""

for i in range(len(lista)):
    print(lista[i])

