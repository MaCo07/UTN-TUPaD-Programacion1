cerraduras_abiertas = 0
energia = 100
salud = 12
alarma = False
contador_opcion1 = 0
codigo_parcial = ""
riesgo_alarma = False
nombre = ""

while True:
    nombre = input("Ingresa el nombre del jugador: ")

    if nombre.isalpha():
        print(f"\nBienvenido, {nombre}")
        break
    else:
        print("Solo se admiten caracteres, ingresa un nombre valido.")






while alarma != True:

    if cerraduras_abiertas == 3:
        print("VICTORIA, todas las cerraduras abiertas")
        print(f"\nPersonaje: {nombre}\nVida: {energia}\nTiempo: {salud}\nCerraduras Abiertas: {cerraduras_abiertas}")
        break
    elif energia <= 0 or salud <= 0:
        print(f"\nPersonaje: {nombre}\nVida: {energia}\nTiempo: {salud}\nCerraduras Abiertas: {cerraduras_abiertas}")
        print("DERROTA, se agoto tu tiempo o vida")
        break

    if energia > 0 and salud > 0 and cerraduras_abiertas <= 3:

        print(f"\nPersonaje: {nombre}\nVida: {energia}\nTiempo: {salud}\nCerraduras Abiertas: {cerraduras_abiertas}")

        print("\n1.Forzar Cerradura")
        print("2.Hackear Panel")
        print("3.Descansar")

        opcion = input("Ingresa la opcion: ")

        if opcion.isdigit():
            
            if opcion == "1":

                if contador_opcion1 < 3:
                    contador_opcion1 += 1
                    print(contador_opcion1)
                elif contador_opcion1 == 3:
                    print("\nLa cerradura se trabo.Intentaste 3 veces seguidas forzarla.\nAlarma Activada")
                    alarma = True
                
                energia -= 20
                salud -= 2
                
                if energia < 40:
                    print("\nRiesgo de alarma")
                    riesgo_alarma = True
                else:
                    pass
            
                while alarma != True:
                    print("Elegir un numero de 1 a 3")
                    numero_opcion = input("Elegi el numero: ")
                    if numero_opcion.isdigit():
                        if numero_opcion == "1" or numero_opcion == "2":
                            cerraduras_abiertas += 1
                            break
                        elif numero_opcion == "3":
                            print("Ha sonado la ALARMA. Juego terminado")
                            alarma = True
                            break
                        else:
                            print("Ingresar opcion valida")
                    else:
                        print("Ingresa opcion valida")
            elif opcion == "2":

                print(codigo_parcial)
                energia -= 10
                salud -= 3

                for paso in range(4):

                    letra = input("Introduzca una letra para agregar: ").upper()

                    if letra.isalpha():
                        codigo_parcial += letra
                    else:
                        print("Valor no valido.Introduzca una letra.")
                
                if len(codigo_parcial) >= 8:
                    cerraduras_abiertas += 1
                    codigo_parcial = ""
                    print("Abriste una cerradura !")

            elif opcion == "3":

                if energia == 100:
                    print("Tenes el maximo de energia")
                    salud -= 1
                else:
                    energia += 15
                    salud -= 1
                
                if riesgo_alarma == True:
                    energia -= 10
                else:
                    pass

        else:
            print("Ingrese una opcion valida")
    else:
        print("\nJuego terminado")
        print(f"\nPersonaje: {nombre}\nVida: {energia}\nTiempo: {salud}\nCerraduras Abiertas: {cerraduras_abiertas}")

        break

