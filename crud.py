def menu_general():
    print("------MENU CRUD------")
    print("1. Agregar nueva cédula")
    print("2. Ver todas las cédulas")
    print("3. Buscar una cédula")
    print("4. Actualizar una cédula")
    print("5. Eliminar una cédula")
    print("6. Reportes")
    print("7. Salir")
    
    opcion = int(input("Digite su opcion (1-7): "))
    return opcion

# OPCIONA 1

def agregar_cedula(cedula):
    a = True
    while a == True:
        try:
            print("------AGREGAR NUEVA CEDULA------")
            create_cedula = int(input("Digite la nueva cedula: "))
            if create_cedula in cedula:
                print("Ya se encuentra la cedula.")
            else:
                cedula.append(create_cedula)
                print(f"La cedula agregada es: {create_cedula}")
                a = False
        except ValueError:
            print("Digito una letra, intente nuevamente.")
        
# OPCIONA 2
    
def ver_cedula(cedula):
    print("------VER TODAS LAS CEDULAS------")
    if len(cedula)>0:
        con= 0
        for i in range(len(cedula)):
            print(f"{con}: {cedula[i]}.")
            con+= 1
    else:
        print("No se encuentra ninguna cedula")

        
# OPCIONA 3

def buscar_cedula(cedula):
    b=True
    while b==True:
        try:
            print("------BUSCAR CEDULAS------")
            print(" 1. Buscar por valor \n 2. Buscar por su indice. \n 3. Volver")
            op = int(input("Digite la opcion (1-3): "))
            if op == 1:
                print("Buscar por valor")
                try:
                    buscar_cedula=int(input("Digite la cedula: "))
                    pos=cedula.index(buscar_cedula)
                    print(f"La cedula es correcta, se encuentra en la posicion: {pos}, N° de cedula {buscar_cedula}")
                except ValueError:
                    print("La cedula que busca no se encuentra en el programa.")
            elif op ==2:
                buscar_cedula= int(input(f"Digite La cedula (1-{len(cedula)}): "))
                print(f"La cedula es: {cedula[buscar_cedula]}")
            elif op == 3:
                print("Volviendo al menu...")
                b= False
            else:
                print("Presione enter.")   
        except ValueError:
            print("Digito una letra, Intente nuevamente.")


# OPCIONA 4

def actualizar_cedula(cedula):
    print("------ACTUALIZAR CEDULAS------")
    try:
        con=0
        for i in range(len(cedula)):
            print(f"{con}: {cedula[i]}.")
            con+= 1
        cedula_vieja = int(input("Digite la cedula que va actualizar: "))
        cedula_actualizada = int(input("Digite la nueva cedula: "))
        if cedula_actualizada in cedula:
            print("Ya se encuentra la cedula.")
        else:
            cedula[cedula.index(cedula_vieja)] = cedula_actualizada
            print(f"La cedula agregada es: {cedula_actualizada}")
    except ValueError:
            print("Digito una letra, intente nuevamente.")
    

# OPCIONA 5

def eliminar_cedula(cedula):
    print("------ELIMINAR CEDULA------")
    try:
        elimin_cedula = int(input("Ingrese la cédula a eliminar: "))
        if elimin_cedula in cedula:
            cedula.remove(elimin_cedula)
            print(f"La cedula {elimin_cedula} fue eliminada correctamente.")
        else:
            print("La cédula no existe.")
    except ValueError:
        print("Digito una letra, intente nuevamente.")
        
        
# OPCIONA 6
def reportes(cedula):
    print("------REPORTES------")
    print("1. Total de cédulas registradas")
    print("2. Cédula con el mayor valor")
    print("3. Cédula con el menor valor")
    print("4. Listado ordenado de cédulas")
    print("5. Volver al menú principal")
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-5): "))
            if opcion == 1:
                print(f"Total de cédulas registradas: {len(cedula)}")
            elif opcion == 2:
                print(f"Cédula con el mayor valor: {max(cedula)}")
            elif opcion == 3:
                print(f"Cédula con el menor valor: {min(cedula)}")
            elif opcion == 4:
                if cedula:
                    for i, cedula in enumerate(sorted(cedula), 1):
                        print(f"{i}. {cedula}")
            elif opcion == 5:
                break
            else:
                print("Opción inválida. Intente nuevamente.")
        except ValueError:
            print("Entrada inválida. Ingrese solo números.")
        
        
        
def main():
    cedula = []
    while True:
        try:
            opcion = menu_general()
            
            if opcion == 1:
                agregar_cedula(cedula)
            elif opcion == 2:
                ver_cedula(cedula)
            elif opcion == 3:
                buscar_cedula(cedula)
            elif opcion == 4:
                actualizar_cedula(cedula)
            elif opcion == 5:
                eliminar_cedula(cedula)
            elif opcion == 6:
                reportes(cedula)
            elif opcion == 7:
                print("Gracias por usar el sistema.")
                break
            else:
                print("Opción no válida. intente nuevamente.")
        except ValueError:
            print("Digito una letra, intente nuevamente con numeros.")

main()