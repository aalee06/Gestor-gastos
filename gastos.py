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
        try:
            with open("gastos.json", "r") as archivo:
                return json.load(archivo)
        except json.JSONDecodeError:
            return []
    return []

def menu():

    gastos = cargar_gastos()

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
            if len(gastos) == 0:
                print("No hay gastos que borrar")
            else:
                for i, gasto in enumerate(gastos, 1):
                    print(i, gasto["concepto"], gasto["importe"], gasto["categoria"])
                try:
                    numero = int(input("Numero del gasto a borrar: "))
                    if 1 <= numero <= len(gastos):
                        gastos.pop(numero - 1)
                        guardar_gastos(gastos)
                        print("Gasto borrado")
                    else:
                        print("Ese numero no existe")
                except ValueError:
                    print("Eso no es un numero")
        elif opcion == "5":
            break
        else:
            print("Opcion no valida")
if __name__ == "__main__":
    menu()