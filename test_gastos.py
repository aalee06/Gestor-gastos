from gastos import calcular_total, total_por_categoria

def test_calcular_total():
    lista = [
        {"concepto": "Cafe", "importe": 1.5, "categoria": "ocio"},
        {"concepto": "Bus", "importe": 2.0, "categoria": "transporte"},
    ]
    assert calcular_total(lista) == 3.5

def test_calcular_total_lista_vacia():
    assert calcular_total([]) == 0

def test_total_por_categoria():
    lista = [
        {"concepto": "Cafe", "importe": 1.5, "categoria": "ocio"},
        {"concepto": "Bus", "importe": 2.0, "categoria": "transporte"},
        {"concepto": "Cine", "importe": 8.5, "categoria": "ocio"},
    ]
    assert total_por_categoria(lista) == {"ocio": 10.0, "transporte": 2.0}

def test_total_por_categoria_lista_vacia():
    assert total_por_categoria([]) == {}