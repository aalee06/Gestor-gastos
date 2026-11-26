import json
import os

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

def anadir_gasto(lista, concepto, importe, categoria):
    gasto = {"concepto": concepto, "importe": importe, "categoria": categoria}
    lista.append(gasto)

def guardar_gastos(lista):
    with open("gastos.json", "w") as archivo:
        json.dump(lista, archivo)

def cargar_gastos():
    if os.path.exists("gastos.json"):
        with open("gastos.json", "r") as archivo:
            return json.load(archivo)
    return[]

gastos = cargar_gastos()

while True:
    print("1. Anadir gasto")
    print("2. Ver gastos")
    print("3. Ver resumen por categoria")
    print("4. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        concepto = input("Concepto: ")
        importe = float(input("Importe: "))
        categoria = input("Categoria: ").lower()
        anadir_gasto(gastos, concepto, importe, categoria)
        guardar_gastos(gastos)
    elif opcion == "2":
        for gasto in gastos:
            print(gasto["concepto"], gasto["importe"], gasto["categoria"])
        print("Total:", calcular_total(gastos))
    elif opcion == "3":
        resumen = total_por_categoria(gastos)
        for categoria in resumen:
            print(categoria, resumen[categoria])
    elif opcion == "4":
        break
    else:
        print("Opcion no valida")