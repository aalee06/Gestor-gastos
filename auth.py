import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

CLAVE_SECRETA = os.environ.get("FLUXO_SECRET", "clave-solo-para-desarrollo-cambiala-en-produccion")
ALGORITMO = "HS256"
MINUTOS_DE_VALIDEZ = 60


def hashear_contrasena(contrasena):
    hash_bytes = bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt())
    return hash_bytes.decode("utf-8")


def verificar_contrasena(contrasena, hash_guardado):
    return bcrypt.checkpw(contrasena.encode("utf-8"), hash_guardado.encode("utf-8"))


def crear_token(email):
    caducidad = datetime.now(timezone.utc) + timedelta(minutes=MINUTOS_DE_VALIDEZ)
    datos = {"sub": email, "exp": caducidad}
    return jwt.encode(datos, CLAVE_SECRETA, algorithm=ALGORITMO)


def leer_token(token):
    try:
        datos = jwt.decode(token, CLAVE_SECRETA, algorithms=[ALGORITMO])
        return datos["sub"]
    except jwt.InvalidTokenError:
        return None