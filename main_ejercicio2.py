def suma_recursiva(lista, inicio, fin):

    if inicio > fin:
        return 0

    return lista[inicio] + suma_recursiva(lista, inicio + 1, fin)

lista = []

while True:

    print("\n====== MENU ======")
    print("1. Ingresar numeros")
    print("2. Mostrar lista")
    print("3. Sumar elementos internos")
    print("4. Salir")

    opcion = input("Ingrese una opcion: ")

    if opcion == "1":

        lista = []

        cantidad = int(input("Ingrese cantidad de numeros: "))

        if cantidad < 2:

            print("ERROR: Debe ingresar minimo 2 numeros")

        else:

            for i in range(cantidad):

                numero = int(input(f"Ingrese numero {i+1}: "))

                lista.append(numero)

            print("Lista creada correctamente")

    elif opcion == "2":

        if len(lista) == 0:

            print("La lista esta vacia")

        else:

            print("\nLista:")
            print(lista)

    elif opcion == "3":

        if len(lista) == 0:

            print("Primero debe ingresar numeros")

        else:

            primero = lista[0]

            ultimo = lista[len(lista) - 1]

            print("\nPrimer numero:", primero)
            print("Ultimo numero:", ultimo)

            inicio = 1
            fin = len(lista) - 2

            if inicio > fin:

                print("No existen elementos internos para sumar")

            else:

                resultado = suma_recursiva(lista, inicio, fin)

                print("Resultado de la suma:", resultado)

    elif opcion == "4":

        print("Programa finalizado")
        break

    else:

        print("Opcion incorrecta")