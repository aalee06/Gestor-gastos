from fastapi import FastAPI
from gastos import cargar_gastos, total_por_categoria

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "API de gastos"}

@app.get("/gastos")
def listar_gastos():
    return cargar_gastos()

@app.get("/resumen")
def resumen():
    return total_por_categoria(cargar_gastos())