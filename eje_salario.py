

def menu(empleados, sueldos):
    print("1. Ver Empleados")
    print("2. Editar Sueldos")
    print("3. Salir")
    
    opcion=int(input("Digite una opcion(1-4): "))
    return opcion
    
def ver_empleados(empleados, sueldos):
    if len(empleados)>0:
        con= 0
        print("INDICE | EMPLEADOS| SALARIOS")
        for i in range(len(empleados)):
            print(f"{con}: {empleados[i]} | {sueldos[i]}.")
            con+= 1
    else:
        print("No se encontro ese empleado")

        
def actualizar_salario(empleados, sueldos):
    try:
        nom_empleados = input("Nombre del empleado: ")
        
        if  nom_empleados in empleados:
            nuevo_salario= int(input("Digite el nuevo salario: "))
            indice = empleados.index(nom_empleados)
            sueldos[indice]= nuevo_salario
            print(f"El nuevo sueldo de {nom_empleados} es de: {nuevo_salario}")
        else:
            print("Ya se encuentra la cedula.")
    except ValueError:
            print("Digito una letra, intente nuevamente.")
            
def main():
    empleados=["Ana", "Pedro","Luisa","Carlos"]
    sueldos=[1200,800,1500,2500]
    while True:
        try:
            opcion = menu(empleados, sueldos)
            
            if opcion == 1:
                ver_empleados(empleados, sueldos)
            elif opcion == 2:
                actualizar_salario(empleados, sueldos)
            elif opcion == 3:
                print("Gracias por usar el sistema.")
                break
            else:
                print("Opción no válida. intente nuevamente.")
        except ValueError:
            print("Digito una letra, intente nuevamente con numeros.")

main()