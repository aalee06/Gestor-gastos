import bcrypt


def hashear_contrasena(contrasena):
    hash_bytes = bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt())
    return hash_bytes.decode("utf-8")


def verificar_contrasena(contrasena, hash_guardado):
    return bcrypt.checkpw(contrasena.encode("utf-8"), hash_guardado.encode("utf-8"))