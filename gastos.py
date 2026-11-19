def calcular_total(lista):
    total = 0
    for gasto in lista:
        total += gasto["importe"]
    return total

def anadir_gasto(lista, concepto, importe, categoria):
    gasto = {"concepto": concepto, "importe": importe, "categoria": categoria}
    lista.append(gasto)

gastos = []

while True:
    print("1. Anadir gasto")
    print("2. Ver gastos")
    print("3. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        concepto = input("Concepto: ")
        importe = float(input("Importe: "))
        categoria = input("Categoria: ").lower()
        anadir_gasto(gastos, concepto, importe, categoria)
    elif opcion == "2":
        for gasto in gastos:
            print(gasto["concepto"], gasto["importe"], gasto["categoria"])
        print("Total:", calcular_total(gastos))
    elif opcion == "3":
        break
    else:
        print("Opcion no valida")