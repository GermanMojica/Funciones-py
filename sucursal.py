ventas = [
    [100, 200, 300, 400, 500, 600, 700],  
    [150, 250, 350, 450, 550, 650, 750],  
    [200, 300, 400, 500, 600, 700, 800],  
]



for sucursal in ventas:
    total_empresa = sum(sucursal)

for sucursal in ventas:
    promedio_sucursales = [sum(sucursal) / len(sucursal) ]


for sucursal in ventas:
    ventas_totales = [sum(sucursal)]

sucursal_max_venta = ventas_totales.index(max(ventas_totales)) + 1 

print("Total de ventas de la empresa:", total_empresa)
print("Venta promedio de cada sucursal:", promedio_sucursales)
print("La sucursal con la mayor venta total es la Sucursal", sucursal_max_venta)
