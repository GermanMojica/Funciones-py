"""dataInicial={
    "nombre": "German",
    "Apellido" : "Mojica",
    "Edad" : "21 Años",
    "notas":{
        "matematicas": 4.0,
        "espanol":5.0,
        "ingles":4.5
    }
}
print(miDic["notas"]["ingles"])"""

"""datos={}

#Metodos

#copy()
nuevoDiccionario=dataInicial.copy()
nuevoDiccionario["edad"]=50
print(dataInicial)
print(nuevoDiccionario)

#pop()
print(dataInicial)
edad_eliminada=dataInicial.pop("edad","valor no encontrado")
print("Valor eliminado: edad_eliminada)
print(dataInicial)

#clear()
print(dataInicial)
dataInicial.clear()
print(dataInicial)

#values()
print(dataInicial.values())
lista

#keys()
lista_claves=list(dataInicial.keys())
print(lista_clave[])






#Iterar sobre un diccionario operador in con foreach
for clave, valor in dataInicial.items():
    print(f"{Clave}:{Valor}")




#eliminar claves de un diccionario
print(datainicial)
del dataInicial["edad"]
print(dataIniciañ)



# modificar claves de un diccionario
datos["valor"]=25
datos["Pais"]="Colombia"
datos["Estado"]="Soltero"
print(datos)"""



Cliente={
    1 :{ 
        "Codigo_cli": 1,
        "nombre": "Maria",
        "Edad": 25
        },
    2 :{
        "Codigo_cli": 2,
        "nombre": "Pedro",
        "Edad": 24,
    }
}
Factura={
    1:{
        "Codigo_fac": 1,
        "Valor": 500,
        "Estado":"Pagado",
        "Codigo_cli": 1
    }, 
    2: {
        "Codigo": 2,  
        "Valor": 300,
        "Estado": "Pendiente",
        "Codigo_cli": 2
    }
}
    



def Data_cliente(cliente_codigo):
    for factura_id, factura in Data_negocio["Factura"].items():
        for factura_id,  in cliente["cliente"].items():
        if factura["Codigo"] == cliente_codigo:
            return f"{cliente["nombre"]} corresponde al cliente con código {cliente_codigo}, valor: {factura['Valor']}, estado: {factura['Estado']}"
    return "No hay factura para este cliente."

print(Data_cliente(2))
"""print(Data_negocio)"""