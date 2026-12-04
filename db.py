import os
import sqlite3

NOMBRE_DB = os.environ.get("FLUXO_DB", "gastos.db")

def conectar():
    conexion = sqlite3.connect(NOMBRE_DB)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            concepto TEXT NOT NULL,
            importe REAL NOT NULL,
            categoria TEXT NOT NULL
        )
    """)
    return conexion


def listar_gastos():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, concepto, importe, categoria FROM gastos")
    filas = cursor.fetchall()
    conexion.close()

    gastos = []
    for fila in filas:
        gastos.append({
            "id": fila[0],
            "concepto": fila[1],
            "importe": fila[2],
            "categoria": fila[3],
        })
    return gastos


def insertar_gasto(concepto, importe, categoria):
    conexion = conectar()
    conexion.execute(
        "INSERT INTO gastos (concepto, importe, categoria) VALUES (?, ?, ?)",
        (concepto, importe, categoria),
    )
    conexion.commit()
    conexion.close()


def borrar_gasto(id_gasto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM gastos WHERE id = ?", (id_gasto,))
    conexion.commit()
    borrado = cursor.rowcount > 0
    conexion.close()
    return borrado

def obtener_gasto(id_gasto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT id, concepto, importe, categoria FROM gastos WHERE id = ?",
        (id_gasto,),
    )
    fila = cursor.fetchone()
    conexion.close()
    if fila is None:
        return None
    return {"id": fila[0], "concepto": fila[1], "importe": fila[2], "categoria": fila[3]}

def actualizar_gasto(id_gasto, concepto, importe, categoria):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "UPDATE gastos SET concepto = ?, importe = ?, categoria = ? WHERE id = ?",
        (concepto, importe, categoria, id_gasto),
    )
    conexion.commit()
    actualizado = cursor.rowcount > 0
    conexion.close()
    return actualizado