turno = 0
turnosmaximos = 2

while turno < turnosmaximos:
    nombre1 = input("cómo se llamará el jugador 1?: ").lower().strip()
    nombre2 = input("cómo se llamará el jugador 2?: ").lower().strip()

    jugador1 = input(f"hola {nombre1} que elijes?, Piedra, Papel o Tijera?: ").lower().strip()
    jugador2 = input(f"hola {nombre2} que elijes?, Piedra, Papel o Tijera?: ").lower().strip()
    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"
    if jugador1 == jugador2:
        print("ha sido un empate!")
    elif  condicion1 or condicion2 or condicion3 :
        print("ha ganado ", nombre1)
    else:
        print("ha ganado ", nombre2)
    turno += 1
if turno == turnosmaximos:
    print("GAME OVER TE QUEDATE SIN TURNOS")
