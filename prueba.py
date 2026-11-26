resumen = {}

categoria = "ocio"
importe = 1.5
if categoria in resumen:
    resumen[categoria] += importe
else:
    resumen[categoria] = importe

categoria = "ocio"
importe = 8.5
if categoria in resumen:
    resumen[categoria] += importe
else:
    resumen[categoria] = importe

print(resumen)