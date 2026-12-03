from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from gastos import total_por_categoria
from db import listar_gastos, insertar_gasto, borrar_gasto, obtener_gasto, actualizar_gasto
app = FastAPI(title="Fluxo")


class Gasto(BaseModel):
    concepto: str
    importe: float
    categoria: str


@app.get("/")
def inicio():
    return {"mensaje": "Fluxo funcionando"}


@app.get("/gastos")
def ver_gastos():
    return listar_gastos()

@app.get("/gastos/{id_gasto}")
def ver_gasto(id_gasto: int):
    gasto = obtener_gasto(id_gasto)
    if gasto is None:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    return gasto

@app.get("/resumen")
def resumen():
    return total_por_categoria(listar_gastos())


@app.post("/gastos")
def crear_gasto(gasto: Gasto):
    insertar_gasto(gasto.concepto, gasto.importe, gasto.categoria.lower())
    return {"mensaje": "Gasto anadido"}

@app.put("/gastos/{id_gasto}")
def editar_gasto(id_gasto: int, gasto: Gasto):
    if not actualizar_gasto(id_gasto, gasto.concepto, gasto.importe, gasto.categoria.lower()):
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    return {"mensaje": "Gasto actualizado"}

@app.delete("/gastos/{id_gasto}")
def eliminar_gasto(id_gasto: int):
    if not borrar_gasto(id_gasto):
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    return {"mensaje": "Gasto borrado"}


@app.get("/app")
def pagina():
    return FileResponse("index.html")