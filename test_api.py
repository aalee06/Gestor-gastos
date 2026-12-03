import pytest
from fastapi.testclient import TestClient
from api import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return TestClient(app)


def test_lista_vacia(client):
    respuesta = client.get("/gastos")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_crear_gasto(client):
    respuesta = client.post(
        "/gastos",
        json={"concepto": "Pizza", "importe": 9.5, "categoria": "COMIDA"},
    )
    assert respuesta.status_code == 200
    assert client.get("/gastos").json() == [
        {"id": 1, "concepto": "Pizza", "importe": 9.5, "categoria": "comida"}
    ]


def test_importe_invalido(client):
    respuesta = client.post(
        "/gastos",
        json={"concepto": "x", "importe": "abc", "categoria": "y"},
    )
    assert respuesta.status_code == 422


def test_borrar_gasto(client):
    client.post("/gastos", json={"concepto": "Cafe", "importe": 1.5, "categoria": "ocio"})
    respuesta = client.delete("/gastos/1")
    assert respuesta.status_code == 200
    assert client.get("/gastos").json() == []


def test_borrar_gasto_que_no_existe(client):
    respuesta = client.delete("/gastos/99")
    assert respuesta.status_code == 404


def test_resumen(client):
    client.post("/gastos", json={"concepto": "Cafe", "importe": 1.5, "categoria": "ocio"})
    client.post("/gastos", json={"concepto": "Cine", "importe": 8.5, "categoria": "ocio"})
    client.post("/gastos", json={"concepto": "Bus", "importe": 2.0, "categoria": "transporte"})
    assert client.get("/resumen").json() == {"ocio": 10.0, "transporte": 2.0}

def test_ver_un_gasto(client):
    client.post("/gastos", json={"concepto": "Pizza", "importe": 9.5, "categoria": "comida"})
    respuesta = client.get("/gastos/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"id": 1, "concepto": "Pizza", "importe": 9.5, "categoria": "comida"}

def test_ver_gasto_inexistente(client):
    respuesta = client.get("/gastos/99")
    assert respuesta.status_code == 404

def test_editar_gasto(client):
    client.post("/gastos", json={"concepto": "Pizza", "importe": 9.5, "categoria": "comida"})
    respuesta = client.put(
        "/gastos/1",
        json={"concepto": "Pizza grande", "importe": 12, "categoria": "COMIDA"},
    )
    assert respuesta.status_code == 200
    assert client.get("/gastos/1").json() == {
        "id": 1, "concepto": "Pizza grande", "importe": 12.0, "categoria": "comida"
    }

def test_editar_gasto_inexistente(client):
    respuesta = client.put(
        "/gastos/99",
        json={"concepto": "X", "importe": 1, "categoria": "otros"},
    )
    assert respuesta.status_code == 404


def test_editar_importe_invalido(client):
    client.post("/gastos", json={"concepto": "Pizza", "importe": 9.5, "categoria": "comida"})
    respuesta = client.put(
        "/gastos/1",
        json={"concepto": "Pizza", "importe": "mucho", "categoria": "comida"},
    )
    assert respuesta.status_code == 422