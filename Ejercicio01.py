# INGRESO NOMBRE Y VALIDACION
while True:
    nombre = input("Ingresa el nombre del cliente 2: ")
    if nombre.isalpha() == True:
        break
    else:
        print("Error, ingrese nuevamente")

# INGRESO DE CANTIDAD DE PRODUCTOS Y VALIDACION
while True:
    productos = input("Cantidad de productos: ")
    if productos.isdigit() == True and int(productos) >= 0:
        productos = int(productos)
        break
    else:
        print("Error, ingrese nuevamente")

# PARA CADA PRODUCTO 

total_sin_descuento = 0
ahorro = 0
detalle = ""

for item in range(productos):
    precio_producto = input("Precio producto: ")
    while not precio_producto.isdigit():
        print("Ingresa nuevamente el precio.") 
        precio_producto = input("Precio producto: ")
    
    precio = int(precio_producto)
    total_sin_descuento += precio

    #VALIDACION DE DESCUENTO Y APLICACION DEL MISMO

    while True:

        descuento = input("Con descuento (s/n): ").lower()
        print(descuento.isalpha())
        if descuento == "s":
            precio_descuento = precio * 0.10
            ahorro += precio_descuento
            break
        elif descuento == "n":
            break
        elif descuento.isalpha() == False or (descuento != "n" or descuento != "s"):           
            print("Ingresa el dato correctamente.")


    detalle += (f"Producto: {item + 1} - Precio: {precio} Descuento (S/N): {descuento}\n")


promedio = total_sin_descuento / productos


print()
print(f"Cliente : {nombre}")
print(f"Cantidad de Productos: {productos}")
print(detalle)
print(f"Total con descuento: ${total_sin_descuento - ahorro}")
print(f"Total sin descuento: ${total_sin_descuento}")
print(f"Ahorro : ${ahorro}")
print(f"Promedio por producto : {promedio:.2f}")