
# ---------------------  
#    EJERCICIO 1
# ---------------------

def ejercicio1():
    estudiantes = ["Ana", "Luis", "Carlos", "Marta"]
    notas = [3.5, 4.0, 2.3, 3.8]

    for i in range(len(estudiantes)):
        print(f"El estudiante: {estudiantes[i]}, Nota: {notas[i]}")

# ---------------------   
#    EJERCICIO 2
# ---------------------

def ejercicio2():
    producto=["Manzana", "Banano","Naranja","Uva"]
    precio=[1200,800,1500,2500]
    
    print(f"Productos {producto}")
    producto= input("Digite el nombre del producto: ")

    if producto in producto:
        indice=producto.index(producto)
        print(f"El precio de {producto} es: {precio[indice]}")
        
    else:
        print("Nombre no esta en la lista")


# ---------------------
#    EJERCICIO 3
# ---------------------

def ejercicio3():
    empleados=["Ana", "Pedro","Luisa","Carlos"]
    sueldos=[1200,800,1500,2500]
    nom_empleados = input("Nombre del empleado: ")
    
    if  nom_empleados in empleados:
        nuevo_salario= int(input("Digite el nuevo salario: "))
        indice = empleados.index(nom_empleados)
        sueldos[indice]= nuevo_salario
        print(f"El nuevo sueldo de {nom_empleados} es de: {nuevo_salario}")
    else:
        print("El empleado no fue encontrado.")
        
# ---------------------
#    EJERCICIO 4
# ---------------------
def ejercicio4():
    estudiantes = ["Juan", "Ana", "Carlos", "Maria", "Pedro"]
    asistencia = [True, False, True, False, True]
    asistieron = []
    faltaron = []
    for i in range(len(estudiantes)):
        if asistencia[i]:
            asistieron.append(estudiantes[i])
        else:
            faltaron.append(estudiantes[i])
    print("Estudiantes que asistieron:", asistieron)
    print("Estudiantes que faltaron:", faltaron)


# ---------------------
#    EJERCICIO 5
# ---------------------
def ejercicio5 ():
    nombre=["Ana", "Pedro","Luisa","Carlos"]
    puntos=[100,98,123,132]
    puntuacion_mayor = max(puntos)
    indice= puntos.index(puntuacion_mayor)
    print(f"el jugador con mas puntos tiene: {puntuacion_mayor}, y es: {nombre[indice]}")


# ---------------------
#    EJERCICIO 6
# ---------------------

def ejercicio6():
    nombre=["Ana", "Pedro","Luisa","Carlos"]
    nota_mate=[4.5,2.8,4.9,3.2]
    nota_fisi=[3.5,2.8,3.2,3.2]

    for i in range(len(nombre)):
        n = nota_mate[i] + nota_fisi[i]
        resultado = n/2
        print(f": {nombre[i]} | {resultado:.1f}.")


# ------------------------------
#    LLAMADO DE EJERCICIO
# ------------------------------
"""ejercicio1()"""
ejercicio4()
"""ejercicio5()
ejercicio6()"""