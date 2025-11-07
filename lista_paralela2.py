producto=["Manzana", "Banano","Naranja","Uva"]
precio=[1200,800,1500,2500]

producto= input("Digite el nombre del producto: ")

if producto in producto:
    indice=producto.index(producto)
    print(f"El precio de {producto} es: {precio[indice]}")
    
else:
    print("Nombre no esta en la lista")  