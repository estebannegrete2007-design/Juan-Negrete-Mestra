print("CONVERSOR DE UNIDADES")

while True:
    print("\nMENU PRINCIPAL")
    print("1. Longitud")
    print("2. Masa")
    print("3. Tiempo")
    print("4. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        print("\nLONGITUD")
        print("Escalas de conversion:")
        print("1 km = 1000 m")
        print("1 m = 100 cm")
        print("1 cm = 10 mm")
        print("Unidades: mm, cm, m, km")

        valor = float(input("Ingrese el valor: "))
        origen = input("Unidad de origen: ").lower()
        destino = input("Unidad de destino: ").lower()

        metros = {
            "mm": 0.001,
            "cm": 0.01,
            "m": 1,
            "km": 1000
        }

        if origen in metros and destino in metros:
            resultado = valor * metros[origen] / metros[destino]
            print("Resultado:", resultado, destino)
        else:
            print("Unidad no valida.")

    elif opcion == "2":
        print("\nMASA")
        print("Escalas de conversion:")
        print("1 kg = 1000 g")
        print("1 g = 1000 mg")
        print("Unidades: mg, g, kg")

        valor = float(input("Ingrese el valor: "))
        origen = input("Unidad de origen: ").lower()
        destino = input("Unidad de destino: ").lower()

        gramos = {
            "mg": 0.001,
            "g": 1,
            "kg": 1000
        }

        if origen in gramos and destino in gramos:
            resultado = valor * gramos[origen] / gramos[destino]
            print("Resultado:", resultado, destino)
        else:
            print("Unidad no valida.")

    elif opcion == "3":
        print("\nTIEMPO")
        print("Escalas de conversion:")
        print("1 h = 60 min")
        print("1 min = 60 s")
        print("1 s = 1000 ms")
        print("Unidades: ms, s, min, h")

        valor = float(input("Ingrese el valor: "))
        origen = input("Unidad de origen: ").lower()
        destino = input("Unidad de destino: ").lower()

        segundos = {
            "ms": 0.001,
            "s": 1,
            "min": 60,
            "h": 3600
        }

        if origen in segundos and destino in segundos:
            resultado = valor * segundos[origen] / segundos[destino]
            print("Resultado:", resultado, destino)
        else:
            print("Unidad no valida.")

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opcion no valida.")
