from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from gastos import total_por_categoria
from db import (
    listar_gastos,
    insertar_gasto,
    borrar_gasto,
    obtener_gasto,
    actualizar_gasto,
    crear_usuario,
    obtener_usuario_por_email,
)
from auth import hashear_contrasena, verificar_contrasena, crear_token

app = FastAPI(title="Fluxo")


class Gasto(BaseModel):
    concepto: str
    importe: float
    categoria: str


class Registro(BaseModel):
    email: str
    contrasena: str = Field(min_length=8, max_length=50)


class Login(BaseModel):
    email: str
    contrasena: str = Field(max_length=50)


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


@app.post("/registro", status_code=201)
def registrar(datos: Registro):
    email = datos.email.strip().lower()
    if "@" not in email:
        raise HTTPException(status_code=400, detail="Email no valido")
    if not crear_usuario(email, hashear_contrasena(datos.contrasena)):
        raise HTTPException(status_code=409, detail="Ese email ya esta registrado")
    return {"mensaje": "Usuario creado"}


@app.post("/login")
def login(datos: Login):
    email = datos.email.strip().lower()
    usuario = obtener_usuario_por_email(email)
    if usuario is None or not verificar_contrasena(datos.contrasena, usuario["hash_contrasena"]):
        raise HTTPException(status_code=401, detail="Email o contrasena incorrectos")
    return {"access_token": crear_token(usuario["email"]), "token_type": "bearer"}


@app.get("/app")
def pagina():
    return FileResponse("index.html")