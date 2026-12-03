from db import listar_gastos, insertar_gasto, borrar_gasto


def calcular_total(lista):
    total = 0
    for gasto in lista:
        total += gasto["importe"]
    return total


def total_por_categoria(lista):
    resumen = {}
    for gasto in lista:
        categoria = gasto["categoria"]
        importe = gasto["importe"]
        if categoria in resumen:
            resumen[categoria] += importe
        else:
            resumen[categoria] = importe
    return resumen


def menu():
    while True:
        print("1. Anadir gasto")
        print("2. Ver gastos")
        print("3. Ver resumen por categoria")
        print("4. Borrar gasto")
        print("5. Salir")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            concepto = input("Concepto: ")
            while True:
                try:
                    importe = float(input("Importe: "))
                    break
                except ValueError:
                    print("Eso no es un numero, prueba otra vez")
            while True:
                categoria = input("Categoria: ").lower()
                if categoria != "":
                    break
                else:
                    print("La categoria no puede estar vacia.")

            insertar_gasto(concepto, importe, categoria)
        elif opcion == "2":
            gastos = listar_gastos()
            for gasto in gastos:
                print(gasto["concepto"], gasto["importe"], gasto["categoria"])
            print("Total:", calcular_total(gastos))
        elif opcion == "3":
            resumen = total_por_categoria(listar_gastos())
            for categoria in resumen:
                print(categoria, resumen[categoria])
        elif opcion == "4":
            gastos = listar_gastos()
            if len(gastos) == 0:
                print("No hay gastos que borrar")
            else:
                for gasto in gastos:
                    print(gasto["id"], gasto["concepto"], gasto["importe"], gasto["categoria"])
                try:
                    id_gasto = int(input("Id del gasto a borrar: "))
                    if borrar_gasto(id_gasto):
                        print("Gasto borrado")
                    else:
                        print("Ese id no existe")
                except ValueError:
                    print("Eso no es un numero")
        elif opcion == "5":
            break
        else:
            print("Opcion no valida")


if __name__ == "__main__":
    menu()