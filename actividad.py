# MENU PRINCIPAL
def menu():
    while True:
        print("\n**Escoge la Actividad**")
        print("1. Heladería")
        print("2. Gimnasio")
        print("3. Cafetería")
        print("4. Cine")
        print("5. Tienda mascotas")
        print("6. Parqueadero")
        print("7. Peluquería")
        print("8. Tienda deportiva")
        print("9. Spa")
        print("10. Academia baile")
        print("11. Heladería")
        print("12. Gimnasio")
        print("13. Cafetería")
        print("14. Cine_2")
        print("15. Parqueadero_2")
        print("16. Tienda mascotas_2")
        print("17. Peluquería_2")
        print("18. Centro idiomas")
        print("19. Tienda deportiva_2")
        print("20. Club recreativo")
        print("0. Salir")

        opcion = int(input("Seleccione actividad: "))

        if opcion == 1:
            actividad1()
        elif opcion == 2:
            actividad2()
        elif opcion == 3:
            actividad3()
        elif opcion == 4:
            actividad4()
        elif opcion == 5:
            actividad5()
        elif opcion == 6:
            actividad6()
        elif opcion == 7:
            actividad7()
        elif opcion == 8:
            actividad8()
        elif opcion == 9:
            actividad9()
        elif opcion == 10:
            actividad10()
        elif opcion == 11:
            actividad11()
        elif opcion == 12:
            actividad12()
        elif opcion == 13:
            actividad13()
        elif opcion == 14:
            actividad14()
        elif opcion == 15:
            actividad15()
        elif opcion == 16:
            actividad16()
        elif opcion == 17:
            actividad17()
        elif opcion == 18:
            actividad18()
        elif opcion == 19:
            actividad19()
        elif opcion == 20:
            actividad20()
        elif opcion == 0:
            print("Programa finalizado")
            break


# ACTIVIDADES
def actividad1():
    sabores = {"vainilla": 0, "chocolate": 0, "fresa": 0}

    for i in range(5):
        sabor = input("Sabor: ").lower()
        if sabor in sabores:
            sabores[sabor] += 1
    print(sabores)


def actividad2():
    edad = int(input("Edad: "))
    if edad < 13:
        print("No puede ingresar")
    elif edad <= 17:
        print("Clase juvenil")
    elif edad <= 59:
        print("Clase general")
    else:
        print("Clase senior")


def actividad3():
    precios = {"cafe": 4000, "te": 3500, "jugo": 5000}
    bebida = input("Bebida: ").lower()
    cantidad = int(input("Cantidad: "))
    if bebida in precios:
        total = precios[bebida] * cantidad
        print("Total:", total)


def actividad4():
    edad = int(input("Edad: "))
    if edad < 12:
        print("Pagar 8000")
    elif edad <= 59:
        print("Pagar 12000")
    else:
        print("Pagar 9000")


def actividad5():
    animal = input("Mascota: ").lower()

    if animal == "perro":
        print("Alimento para perro")
    elif animal == "gato":
        print("Alimento para gato")
    elif animal == "conejo":
        print("Alimento para conejo")
    else:
        print("Mascota no registrada")


def actividad6():
    horas = int(input("Horas: "))
    if horas == 1:
        total = 5000
    else:
        total = 5000 + (horas - 1) * 3000
    print("Total:", total)


def actividad7():
    hora = int(input("Hora (0-23): "))
    if 6 <= hora <= 11:
        print("Mañana")
    elif 12 <= hora <= 17:
        print("Tarde")
    elif 18 <= hora <= 22:
        print("Noche")
    else:
        print("Fuera horario")


def actividad8():
    contador = 0
    for i in range(6):
        precio = int(input("Precio: "))
        if precio > 100000:
            contador += 1
    print("Productos caros:", contador)


def actividad9():
    servicios = ["masaje", "facial", "manicure"]
    s = input("Servicio: ").lower()
    if s in servicios:
        print("Servicio disponible")
    else:
        print("No disponible")


def actividad10():
    clases = int(input("Clases asistidas: "))
    if clases < 5:
        print("Asistencia baja")
    elif clases <= 8:
        print("Media")
    else:
        print("Alta")


# INTERMEDIOS
def actividad11():
    precios = {"cono": 3000, "vaso": 4000, "banana": 9000}

    total = 0
    clientes = 0
    contador = {"cono": 0, "vaso": 0, "banana": 0}

    while True:
        prod = input("Producto (salir): ").lower()
        if prod == "salir":
            break

        cant = int(input("Cantidad: "))
        subtotal = precios[prod] * cant

        total += subtotal
        clientes += 1
        contador[prod] += cant

        print("Total cliente:", subtotal)

    print("Total vendido:", total)
    print("Clientes:", clientes)
    print("Producto mas pedido:", max(contador, key=contador.get))


def actividad12():
    bajo = medio = alto = 0

    for i in range(5):
        nombre = input("Nombre: ")
        dias = int(input("Dias asistidos: "))
        minutos = int(input("Minutos promedio: "))

        if dias < 3:
            bajo += 1
        elif dias <= 4:
            medio += 1
        else:
            alto += 1

    print("Bajo:", bajo)
    print("Medio:", medio)
    print("Alto:", alto)


def actividad13():
    precios = {"cafe": 4000, "capuchino": 7000, "pastel": 6000}

    total_dia = 0

    while True:
        prod = input("Producto (salir): ").lower()

        if prod == "salir":
            break

        cant = int(input("Cantidad: "))
        total = precios[prod] * cant

        if total > 20000:
            total *= 0.9

        total_dia += total
        print("Total cliente:", total)

    print("Total del dia:", total_dia)


def actividad14():
    capacidad = int(input("Capacidad sala: "))

    niños = adultos = mayores = 0

    for i in range(capacidad):
        edad = int(input("Edad: "))

        if edad < 12:
            niños += 1
        elif edad < 60:
            adultos += 1
        else:
            mayores += 1

    print("Total:", capacidad)
    print("Niños:", niños)
    print("Adultos:", adultos)
    print("Mayores:", mayores)


def actividad15():
    total = 0
    carros = motos = 0
    max_pago = 0
    max_vehiculo = ""

    for i in range(8):
        placa = input("Placa: ")
        tipo = input("Tipo carro/moto: ")
        horas = int(input("Horas: "))

        if tipo == "carro":
            pago = horas * 4000
            carros += 1
        else:
            pago = horas * 2000
            motos += 1

        total += pago

        if pago > max_pago:
            max_pago = pago
            max_vehiculo = placa

    print("Total:", total)
    print("Carros:", carros)
    print("Motos:", motos)
    print("Vehiculo que pago mas:", max_vehiculo)


def actividad16():
    ventas = {"alimento": 0, "juguete": 0, "accesorio": 0}

    for i in range(10):
        cat = input("Categoria: ")
        valor = int(input("Valor: "))

        ventas[cat] += valor

    print(ventas)
    print("Mayor venta:", max(ventas, key=ventas.get))


def actividad17():
    total = 0
    servicios = {"corte": 0, "cepillado": 0, "tintura": 0}

    for i in range(7):
        nombre = input("Nombre: ")
        serv = input("Servicio: ")
        valor = int(input("Valor: "))

        total += valor
        servicios[serv] += 1

    print("Total del dia:", total)
    print("Servicio mas solicitado:", max(servicios, key=servicios.get))


def actividad18():
    total_prom = 0
    mejor = 0
    mejor_nombre = ""
    bajo = medio = alto = 0
    estudiantes = 0

    while True:
        nombre = input("Nombre (salir): ")

        if nombre == "salir":
            break

        s = int(input("Speaking: "))
        l = int(input("Listening: "))
        r = int(input("Reading: "))

        prom = (s + l + r) / 3
        total_prom += prom
        estudiantes += 1

        if prom > mejor:
            mejor = prom
            mejor_nombre = nombre

        if prom < 60:
            bajo += 1
        elif prom < 80:
            medio += 1
        else:
            alto += 1

    print("Promedio grupo:", total_prom / estudiantes)
    print("Mejor estudiante:", mejor_nombre)
    print("Bajo:", bajo, "Medio:", medio, "Alto:", alto)


def actividad19():
    agotado = bajo = normal = 0

    for i in range(10):
        nombre = input("Producto: ")
        cant = int(input("Cantidad: "))

        if cant == 0:
            agotado += 1
        elif cant <= 5:
            bajo += 1
        else:
            normal += 1

    print("Agotados:", agotado)
    print("Stock bajo:", bajo)
    print("Normal:", normal)


def actividad20():
    precios = {"basico": 50000, "premium": 90000, "familiar": 130000}

    total = 0
    planes = {"basico": 0, "premium": 0, "familiar": 0}

    while True:
        nombre = input("Nombre (salir): ")

        if nombre == "salir":
            break

        edad = int(input("Edad: "))
        plan = input("Plan: ")

        total += precios[plan]
        planes[plan] += 1

        if edad < 18:
            print("Registro juvenil")
        elif edad >= 60:
            print("Beneficio senior")

    print("Total recaudado:", total)
    print("Plan mas vendido:", max(planes, key=planes.get))


# EJECUTAR PROGRAMA


menu()
