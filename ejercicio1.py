cedula =[
    12345,
    12346,
    12347,
    12348,
    12349,
]
def menu ():
    c = True
    while c == True:
        try:
            print("------MENU CRUD------")
            print("Opciones: \n 1.Agregar nueva cedula\n 2.Ver todas las cedulas \n 3.Buscar una cedula\n 4.Actualizar una cedula \n 5.Eliminar una cedula \n 6.Reportes \n 7.Salir")
            opcion = int(input("Digite su opcion (1-7): "))
            if opcion == 1:
                print("------CREAR NUEVA CEDULA------")
                create_cedula = int(input("Digite la nueva cedula: "))
                cedula.append(create_cedula)
                print(f"La cedula creada es: {create_cedula}")
            elif opcion == 2:
                print("------VER TODAS LAS CEDULAS------")
                con= 1
                for i in range(len(cedula)):
                    print(f"{con}: {cedula[i]}.")
                    con+= 1
            elif opcion == 3:
                print("------BUSCAR CEDULAS------")
                print("1. Buscar por valor \n 2. Buscar por su indice. \n 3. Volver")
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
                else:
                    print("hola")
            elif opcion == 4:
                pass
                
                
            else:
                print("hola")
        except ValueError:
            print("Digito una letra")
            
            
            
menu()