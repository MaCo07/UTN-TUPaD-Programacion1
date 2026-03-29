#INGRESO NOMBRE Y VALIDACION


print("\n------BIENVENIDO A LA ARENA-----")

while True:

    nombre_gladiador = input("Nombre del gladiador: ")

    if nombre_gladiador.isalpha():
        print(f"Bienvenido {nombre_gladiador}")
        break
    else:
        print("Error.Solo se permiten letras")

#INICIACION DE VARIABLES 

vida_gladiador = 30
vida_enemigo = 50
pociones_vida = 1
ataque_pesado = 15
ataque_enemigo = 12
turno_gladiador = True

#PRESENTACION Y OPCIONES DE ACCION

print("\n------INICIO DE COMBATE-----")


while True:

#EVALUAMOS LA CANTIDAD DE VIDA DE CADA JUGADOR

    if vida_gladiador <= 0 or vida_enemigo <= 0:
        if vida_gladiador > 0:
            print(f"VICTORIA, {nombre_gladiador} a ganado la batalla")
            break
        else:
            print(f"DERROTA, has caido en combate")
            break
    else:
        pass

#EVALUAMOS EL TURNO DEL JUGADOR

    if turno_gladiador == False:
        vida_gladiador -= 12
        print("El enemigo contrataco con 12 puntos de daño")
    else:
        pass

    print("\n------NUEVO TURNO-----")

    print(f"\n{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP:{vida_enemigo}) | Pociones {pociones_vida}  ")


    print("Selecciona tu accion: ")
    print("1 - Ataque Pesado\n2 - Rafaga Veloz\n3 - Curar")
    

#VALIDACION DE OPCION INGRESADA

    while True:

        opcion = input("Opcion: ")
        if not opcion.isdigit():
            print("Valor no valido.")
        else:
            opcion_num = int(opcion)
            if opcion_num < 1 or opcion_num > 3:
                print("Valor fuera de rango")
            else:
                if opcion_num == 1:
                    turno_gladiador = False
                    if vida_enemigo < 20:
                        golpe_critico = 1.5 * ataque_pesado
                        vida_enemigo -= golpe_critico
                        print(f"!Atacaste al enemigo por {golpe_critico} puntos de daño¡")
                        break
                    else:
                        vida_enemigo -= ataque_pesado
                        print(f"!Atacaste al enemigo por {ataque_pesado} puntos de daño¡")
                        break
                elif opcion_num == 2:
                    turno_gladiador = False
                    for golpe in range(3):
                        vida_enemigo -= 5
                        print("> Golpe conectado por 5 de daño")
                    break

                elif opcion_num == 3:
                    turno_gladiador = False
                    if pociones_vida > 0:
                        vida_gladiador += 30
                        pociones_vida -= 1
                        break
                    else:
                        print("!No te quedan pociones¡")
                        break


    
        


