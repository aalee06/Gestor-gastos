gasto1 = {"concepto": "Cafe", "importe": 1.5, "categoria": "ocio"}
gasto2 = {"concepto": "Bus", "importe": 2.0, "categoria": "transporte"}
gasto3 = {"concepto": "Farmacia", "importe": 10, "categoria": "fundamental"}

def calcular_total(gastos):
    total = 0
    for i in gastos:
        total += i["importe"]
    return total

def anadir_gasto(lista , concepto , importe, categoria):
    gasto = {"concepto": concepto, "importe": importe, "categoria": categoria}
    lista.append(gasto)

gastos = []
gastos.append(gasto1)
gastos.append(gasto2)
gastos.append(gasto3)

print(gastos)
print(len(gastos))
print(gastos[0])
print(gastos[1]["concepto"])

for i in gastos:
    print(i["concepto"], i["importe"])

anadir_gasto(gastos, "Cine", 8.5 , "Ocio")
anadir_gasto(gastos, "Mercadona", 12 , "Cena")
anadir_gasto(gastos, "Steam", 60 , "Ocio")

print(len(gastos))

print("Total: ", calcular_total(gastos))