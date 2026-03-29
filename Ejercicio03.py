nombre = input("Nombre de operador: ")

while nombre.isalpha() == False:
    if nombre.isalpha():
        print("Bienvenido")
        break
    else:
        print("Valor invalido")
        nombre = input("Nombre de operador: ")

lunes1 = "juan"
lunes2 = "maria"
lunes3 = "matias"
lunes4 = ""

martes1 = ""
martes2 = "Jose"
martes3 = ""

while True:
    print("\nMenu Reservas")
    print("1 - Reservar Turno\n2 - Cancelar Turno\n3 - Ver Agenda del dia\n4 - Ver resumen general\n5 - Cerrar Sistema")
    opcion = input("\nElegir opcion: ")

    if opcion == "1":
        print("Reservar: Lunes o Martes")
        reserva = input("Elegir dia de reserva: ").lower()
        if reserva == "lunes":
            while True:
                nombre = input("Nombre paciente: ")
                if nombre.isdigit():
                    print("Solo letras")
                else:
                    if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                        print("El nombre ya existe")
                        break
                    else:
                        if lunes1.isalpha() == False or lunes1 == "vacio":
                            lunes1 = nombre
                            print("Turno reservado")
                            break
                        elif lunes2.isalpha() == False or lunes2 == "vacio":
                            lunes2 = nombre
                            print("Turno reservado")
                            break
                        elif lunes3.isalpha() == False or lunes3 == "vacio":
                            lunes3 = nombre
                            print("Turno reservado")
                            break
                        elif lunes4.isalpha() == False or lunes4 == "vacio":
                            lunes4 = nombre
                            print("Turno reservado")
                            break
        elif reserva == "martes":
            while True:
                nombre = input("Nombre paciente: ")
                if nombre.isdigit():
                    print("Solo letras")
                else:
                    if nombre == martes1 or nombre == martes2 or nombre == martes3:
                        print("El nombre ya existe")
                        break
                    else:
                        if martes1.isalpha() == False or martes1 == "vacio":
                            martes1 = nombre
                            print("Turno reservado")
                            break
                        elif martes2.isalpha() == False or martes2 == "vacio":
                            martes2 = nombre
                            print("Turno reservado")
                            break
                        elif martes3.isalpha() == False or martes3 == "vacio":
                            martes3 = nombre
                            print("Turno reservado")
                            break
        else:
            print("Opcion invalida")
    elif opcion == "2":
        while True:
            dia = input("Dia de la consulta: ")
            if dia == "lunes":
                nombre_cancelar = input("Nombre de paciente: ")
                if nombre_cancelar.isdigit():
                    print("Introducir un nombre valido.")
                else:
                    if nombre_cancelar == lunes1:
                        lunes1 = ""
                        print("Consulta cancelada")
                        break
                    elif nombre_cancelar == lunes2:
                        lunes2 = ""
                        print("Consulta cancelada")
                        break
                    elif nombre_cancelar == lunes3:
                        lunes3 = ""
                        print("Consulta cancelada")
                        break
                    elif nombre_cancelar == lunes4:
                        lunes4 = ""
                        print("Consulta cancelada")
                        break
                    else:
                        print("Nombre no encontrado")
            elif dia == "martes":
                    nombre_cancelar = input("Nombre de paciente: ")
                    if nombre_cancelar.isdigit():
                        print("Introducir un nombre valido.")
                    else:
                        if nombre_cancelar == martes1:
                            martes1 = ""
                            print("Consulta cancelada")
                            break
                        elif nombre_cancelar == martes2:
                            martes2 = ""
                            print("Consulta cancelada")
                            break
                        elif nombre_cancelar == martes3:
                            martes3 = ""
                            print("Consulta cancelada")
                            break
                        else:
                            print("Nombre no encontrado")
            else:
                print("Dia no valido")
    elif opcion == "3":
        dia_mostrar = input("Que dia queres visualizar: ")
        if dia_mostrar == "lunes":
            detalle_lunes = ""

            if lunes1 == "":
                lunes1 = "vacio"

            if lunes2 == "":
                lunes2 = "vacio"

            if lunes3 == "":
                lunes3 = "vacio"

            if lunes4 == "":
                lunes4 = "vacio"

            detalle_lunes += (f"\nTURNOS DIA LUNES\nTurno 1: {lunes1}\nTurno 2: {lunes2}\nTurno 3: {lunes3}\nTurno 4: {lunes4}")
            print(detalle_lunes)
        elif dia_mostrar == "martes":
            detalle_martes = ""

            
            if martes1 == "":
                martes1 = "vacio"

            if martes2 == "":
                martes2 = "vacio"

            if martes3 == "":
                martes3 = "vacio"

            detalle_martes += (f"\nTURNOS DIA MARTES\nTurno 1: {martes1}\nTurno 2: {martes2}\nTurno 3: {martes3}")
            print(detalle_martes)
        else:
            print("Dia no valido")
    elif opcion == "4":

        contador_lunes_ocupado = 0
        contador_lunes_libre = 0
        contador_martes_ocupado = 0
        contador_martes_libre = 0

        if lunes1 == "" or lunes1 == "vacio":
            contador_lunes_libre += 1
        else:
            contador_lunes_ocupado += 1

        if lunes2 == "" or lunes2 == "vacio":
            contador_lunes_libre += 1
        else:
            contador_lunes_ocupado += 1

        if lunes3 == "" or lunes3 == "vacio":
            contador_lunes_libre += 1
        else:
            contador_lunes_ocupado += 1

        if lunes4 == "" or lunes4 == "vacio":
            contador_lunes_libre += 1
        else:
            contador_lunes_ocupado += 1

        #MARTES

        if martes1 == "" or martes1 == "vacio":
            contador_martes_libre += 1
        else:
            contador_martes_ocupado += 1

        if martes2 == "" or martes2 == "vacio":
            contador_martes_libre += 1
        else:
            contador_martes_ocupado += 1

        if martes3 == "" or martes3 == "vacio":
            contador_martes_libre += 1
        else:
            contador_martes_ocupado += 1

        print(f"Turnos ocupados dia Lunes: {contador_lunes_ocupado}")
        print(f"Turnos libres dia Lunes: {contador_lunes_libre}")
        print(f"Turnos ocupados dia Martes: {contador_martes_ocupado}")
        print(f"Turnos libres dia Martes: {contador_martes_libre}")

        if contador_lunes_ocupado > contador_martes_ocupado:
            print("El dia Lunes tiene mas turnos ocupados")
        elif contador_lunes_ocupado < contador_martes_ocupado:
            print("El dia Martes tiene mas turnos ocupados")
        else:
            print("Los dos dias tienen los mismos turnos")
    elif opcion == "5":
        print("Cerrando programa...")
        break
    else:
        print("Eliga una opcion valida")
