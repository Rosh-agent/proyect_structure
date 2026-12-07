# 7 de octubre del 2026

def menu():
    print("\n===== RUTAS TURÍSTICAS DE MANABÍ =====")
    print("1. Registrar lugar turístico")
    print("2. Consultar lugares turísticos")
    print("3. Clasificación de lugares turísticos")
    print("4. Gestionar conexiones")
    print("5. Consultar matriz de distancias")
    print("6. Calcular ruta turística")
    print("7. Historial de rutas")
    print("8. Salir")


def menu_consult():
    print("\n===== CONSULTAR LUGARES TURÍSTICOS =====")
    print("1. Mostrar todos los lugares")
    print("2. Buscar por nombre")
    print("3. Filtrar por cantón")
    print("4. Filtrar por categoría")
    print("5. Ordenar lugares")
    print("6. Regresar al menú principal")


def option(limit):
    while True:
        op = input("Ingrese una opción: ").strip()

        if op == "":
            print("Error: Opción vacía.")
        # isdecimal opcion numerica7/10/26
        elif op.isdigit() == False:
            print("Error: La opción debe ser numérica.")

        elif int(op) < 1 or int(op) > limit:
            print("Error: Ingrese solo opciones del 1 al", limit, ".")

        else:
            return int(op)

# txt y valida number funtion para validar lo que ingresa el usaruio
# porteclado 8/10/26


def validation_txt(menssage):
    while True:
        txt = input(menssage).strip()

        if txt == "":
            print("Error: Campo vacío.")

        elif txt.replace(" ", "").isalpha() == False:
            print("Error: Ingrese solo texto.")

        else:
            return txt


def validation_number(menssage):
    while True:
        number = input(menssage).strip()

        if number == "":
            print("Error: Campo vacío.")

        elif number.isdigit() == False:
            print("Error: Ingrese solo números.")

        else:
            return int(number)


def location():
    print("\n===== Registró de lugares turísticos =====")

    namber = validation_txt("Ingrese el nombre: ").title()
    canton = validation_txt("Ingrese el cantón: ").title()
    category = validation_txt("Ingrese la categoría: ").title()

    return [namber, canton, category]


def consult_location(locations):
    print("\n===== Consultar lugares turísticos =====")

    if len(locations) == 0:
        print("No hay lugares turísticos registrados.")

    else:
        for i in range(len(locations)):
            print("\nLugar", i + 1)
            print("Nombre:", locations[i][0])
            print("Cantón:", locations[i][1])
            print("Categoría:", locations[i][2])


def search_location(locations):

    print("\n===== Buscar lugar turístico =====")

    namber = validation_txt("Ingrese el nombre a buscar: ")

    found = False

    for i in range(len(locations)):
        if namber.lower() == locations[i][0].lower():
            print("\nNombre:", locations[i][0])
            print("Cantón:", locations[i][1])
            print("Categoría:", locations[i][2])

            found = True

    if found == False:
        print("Lugar turístico no encontrado.")


def filter_canton(locations):
    print("\n===== Filtrar por cantón =====")

    canton = validation_txt("Ingrese el cantón: ")
    found = False

    for i in range(len(locations)):
        if canton.lower() == locations[i][1].lower():
            print("\nNombre:", locations[i][0])
            print("Cantón:", locations[i][1])
            print("Categoría:", locations[i][2])

            found = True

    if found == False:
        print("No existen lugares en este cantón.")


def filter_category(locations):
    print("\n===== Filtrar por categoría =====")

    category = validation_txt("Ingrese la categoría: ")
    found = False

    for i in range(len(locations)):
        if category.lower() == locations[i][2].lower():
            print("\nNombre:", locations[i][0])
            print("Cantón:", locations[i][1])
            print("Categoría:", locations[i][2])

            found = True

    if found == False:
        print("No existen lugares en esta categoría.")


def order_location(locations):
    locations = locations.copy()

    for i in range(len(locations)):
        for j in range(len(locations) - i - 1):

            if locations[j][0].lower() > locations[j + 1][0].lower():

                aux = locations[j]
                locations[j] = locations[j + 1]
                locations[j + 1] = aux

    consult_location(locations)
    """
    for i in range(len(locations)):
        for j in range(len(locations) - i - 1):

            if locations[j][0].lower() > locations[j + 1][0].lower():

                aux = locations[j]
                locations[j] = locations[j + 1]
                locations[j + 1] = aux

    consult_location(locations)
"""


def op_consult(locations):
    while True:
        menu_consult()
        op = option(6)

        if op == 1:
            consult_location(locations)

        elif op == 2:
            search_location(locations)

        elif op == 3:
            filter_canton(locations)

        elif op == 4:
            filter_category(locations)

        elif op == 5:
            order_location(locations)

        elif op == 6:
            break


def connection(locations, matriz, matriz_time, matriz_cost):
    print("\n===== Registrar conexiones =====")

    if len(locations) < 2:
        print("Debe registrar al menos dos lugares turísticos.")
        return

    consult_location(locations)

    print("\nSeleccione el lugar de origen:")
    origin = option(len(locations)) - 1

    print("\nSeleccione el lugar de destino:")
    destiny = option(len(locations)) - 1

    if origin == destiny:
        print("Error: El origen y destino deben ser diferentes.")
        return

    distance = validation_number("Ingrese la distancia en km: ")
    time = validation_number("Ingrese el tiempo en minutos: ")
    cost = validation_number("Ingrese el costo en dólares: ")

    if distance == 0 or time == 0:
        print("Error: La distancia y el tiempo deben ser mayores a cero.")
        return

    matriz[origin][destiny] = distance
    matriz[destiny][origin] = distance

    matriz_time[origin][destiny] = time
    matriz_time[destiny][origin] = time

    matriz_cost[origin][destiny] = cost
    matriz_cost[destiny][origin] = cost

    print("Conexión registrada correctamente.")


def crt_matriz(locations):
    matrix = []

    for i in range(len(locations)):
        row = []

        for j in range(len(locations)):
            if i == j:
                row.append(0)

            else:
                row.append(-1)

        matrix.append(row)

    return matrix


def up_matriz(matriz):
    for i in range(len(matriz)):
        matriz[i].append(-1)

    row = []

    for i in range(len(matriz)):
        row.append(-1)

    row.append(0)
    matriz.append(row)


def main():
    matriz = []
    locations = []
    matriz_tiempo = []
    matriz_costo = []

    while True:
        menu()
        op = option(8)

        if op == 1:
            place = location()
            locations.append(place)
            up_matriz(matriz)
            up_matriz(matriz_tiempo)
            up_matriz(matriz_costo)
            # place almacena la informacion de la funcion location()
            # apped en la lista locations
            # ahora locations tiene esa informacion en una lista.9/10/26
            print("\nEl lugar turistico a sido registrado. ")
            print("Lugar:", place[0])
            print("Cantón:", place[1])
            print("Categoría:", place[2])

        elif op == 2:
            print("Consultar lugares turísticos")

            # llamamos a la funcion consult_location y le pasamos locations como parametro
            # estos nos devuelve la informacion de turisticas que  heregistrados/10/10/26
            # consult_location(locations)
            # 1search_location(locations)
            # filter_canton(locations)
            # filter_category(locations)
            # order_location(locations)
            op_consult(locations)
        elif op == 3:
            print("Clasificación de lugares turísticos")

        elif op == 4:
            print("Gestionar conexiones")
            connection(locations, matriz, matriz_tiempo, matriz_costo)

        elif op == 5:
            print("Consultar matriz de distancias")

            for i in range(len(matriz)):
                print(matriz[i])

        elif op == 6:
            print("Calcular ruta turística")

        elif op == 7:
            print("Historial de rutas")

        elif op == 8:
            print("Gracias por usar nuestro sistema.")
            break


main()
