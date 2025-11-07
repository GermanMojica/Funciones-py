puntuaciones={
    "Ana":1500,
    "Pedro":2300,
    "Luis":1800,
    "Maria":2700    
}

jugador=input("Ingrese el nombre del jugador: ")

puntos=puntuaciones.get(jugador,"Jugador no encontrado. ")

print(f"Puntuacion de {jugador} es de {puntos}")