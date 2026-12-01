from fastapi import FastAPI
from pydantic import BaseModel
from gastos import cargar_gastos, total_por_categoria, anadir_gasto, guardar_gastos

app = FastAPI()

class Gasto(BaseModel):
    concepto: str
    importe: float
    categoria: str

@app.get("/")
def inicio():
    return {"mensaje": "API de gastos"}

@app.get("/gastos")
def listar_gastos():
    return cargar_gastos()

@app.get("/resumen")
def resumen():
    return total_por_categoria(cargar_gastos())

@app.post("/gastos")
def crear_gasto(gasto: Gasto):
    gastos = cargar_gastos()
    anadir_gasto(gastos, gasto.concepto, gasto.importe, gasto.categoria)
    guardar_gastos(gastos)
    return {"mensaje": "Gasto anadido"}