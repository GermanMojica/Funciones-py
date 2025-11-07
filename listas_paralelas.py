nombre=["Ana", "Pedro", "Luisa", "Carlos"]
edades=[25,30,27,35]

"""nombre= input("Digite su nombre: ")

if nombre in nombre:
    indice=nombre.index(nombre)
    print(f"La edad de {nombre} es: {edades[indice]}")
    
else:
    print("Nombre no esta en la lista")"""
    
edad_mayor = max(edades)
indice = edad_mayor.index(edad_mayor)
print(f"El de mayor edad tiene: {edad_mayor}, y es: {nombre[indice]}")