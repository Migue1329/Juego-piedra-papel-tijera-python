# Desafío
# Se puede colocar el nombre en la segunda solicitud
# lo ingresado por el usuario sea lowerCase de tal forma de comparar minúscula con minúscula
# Más de 1 turno con el bucle While

nombre1 = input("¿Cómo se llamará el jugador 1? ")
nombre2 = input("¿Cómo se llamará el jugador 2? ")

# Bucle para jugar más de un turno
while True:
    jugador1 = input("f{nombre1}, ¿Qué elegís? piedra, papel o tijera: ").lower()
    jugador2 = input("f{nombre2}, ¿Qué elegís? piedra, papel o tijera: ").lower()

    condicion1 = (jugador1 == "piedra" and jugador2 == "tijera")
    condicion2 = (jugador1 == "tijera" and jugador2 == "papel")
    condicion3 = (jugador1 == "papel"  and jugador2 == "piedra")

    if jugador1 == jugador2:
        print("Empate")
    elif condicion1 or condicion2 or condicion3:
        print(f"Ha ganado: {nombre1}")
    else:
        print(f"Ha ganado: {nombre2}")

    # Preguntar si quieren seguir jugando
    seguir = input("¿Quieren jugar otra vez? (si/no): ").lower()
    if seguir != "si":
        break





