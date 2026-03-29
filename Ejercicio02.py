# DEFINIMOS VARIABLES FIJAS

usuario = "alumno"
clave = "python123"

maximos_intentos = 3
numero_intentos = 0
detalles = ""
opcion = "4"

for intentos in range(maximos_intentos):

    entrada_user = input("Ingresa el usuario: ")
    contraseña = input("Ingresar contraseña: ")
    
    if entrada_user == usuario and contraseña == clave:

        detalles += (f"\nIntento {intentos + 1}/3 - Usuario: {usuario}\nClave: {contraseña}\nAcceso consedido")
        print(detalles)

        while True:
            # print(detalles += (f"\nIntento {intentos + 1}/3 - Usuario: {usuario}\nClave: {contraseña}\nAcceso consedido"))

            print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
            opcion = input("Ingresa una opcion: ")
            if not opcion.isdigit():
                print("Ingrese una opcion valida")
            else:
                opcion_num = int(opcion)
                if opcion_num < 1 or opcion_num > 4:
                    print("Fuera de rango")
                else: 
                    if opcion == "1":
                        print("Inscripto")
                    elif opcion == "2":
                        while True:
                            nueva_clave = input("Ingresar nueva clave: ")
                            longitud_clave = len(nueva_clave)
                            if longitud_clave > 6:
                                print("La clave debe tener hasta 6 caracteres")
                            else:
                                confirmacion = input("Confirmar clave: ")
                                if confirmacion != nueva_clave:
                                    print("Las claves deben coincidir")
                                else:
                                    print("Clave guardada")
                                    break
                    elif opcion == "3":
                        print("Vos podes! Constancia y Trabajo!")
                    elif opcion == "4":
                        print("Cerrando programa...")
                        break

        break
    





    numero_intentos += 1
    if numero_intentos == 3:
        print("Acceso bloqueado")    


        
    detalles += (f"\nIntento {intentos + 1}/3 - Usuario: {usuario}\nClave: XXX\nError Credenciales invalidas")




