from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse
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
    anadir_gasto(gastos, gasto.concepto, gasto.importe, gasto.categoria.lower())
    guardar_gastos(gastos)
    return {"mensaje": "Gasto anadido"}

@app.delete("/gastos/{numero}")
def borrar_gasto(numero: int):
    gastos = cargar_gastos()
    if numero < 1 or numero > len(gastos):
        raise HTTPException(status_code=404, detail="Ese gasto no existe")
    gastos.pop(numero - 1)
    guardar_gastos(gastos)
    return {"mensaje": "Gasto borrado"}

@app.get("/app")
def pagina():
    return FileResponse("index.html")