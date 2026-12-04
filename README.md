# Fluxo

Gestor de gastos personal hecho con Python. Empezó como un programa de consola y ahora tiene una API con FastAPI, base de datos SQLite, tests automáticos y una interfaz web sencilla.

Proyecto de aprendizaje: lo voy construyendo paso a paso mientras aprendo backend con Python.

## Qué hace

- Añade gastos con concepto, importe y categoría
- Lista los gastos y calcula el total
- Resume lo gastado por categoría
- Borra gastos
- Expone todo esto mediante una API REST
- Incluye una interfaz web en `/app`

## Tecnologías

- Python
- FastAPI + Uvicorn
- Pydantic (validación de datos)
- SQLite (base de datos)
- pytest (tests)

## Cómo ejecutarlo

Instala las dependencias:

```
pip install fastapi uvicorn pytest httpx
```

### API y web

```
uvicorn api:app --reload
```

- Documentación interactiva: http://127.0.0.1:8000/docs
- Interfaz web: http://127.0.0.1:8000/app

La base de datos `gastos.db` se crea sola la primera vez.

### Versión de consola

```
python gastos.py
```

## Endpoints de la API

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/` | Comprueba que la API funciona |
| GET | `/gastos` | Lista todos los gastos |
| POST | `/gastos` | Añade un gasto |
| DELETE | `/gastos/{id}` | Borra un gasto por su id |
| GET | `/resumen` | Total gastado por categoría |

Ejemplo de gasto para `POST /gastos`:

```json
{"concepto": "Pizza", "importe": 9.5, "categoria": "comida"}
```

## Tests

```
pytest
```

Los tests de la API usan una base de datos temporal, así que no tocan los datos reales.

## Estructura

- `api.py`: endpoints de la API
- `db.py`: acceso a la base de datos SQLite
- `gastos.py`: lógica de gastos y versión de consola
- `index.html`: interfaz web
- `test_api.py`, `test_gastos.py`: tests

## Historial de cambios

- Versión de consola con menú
- API con FastAPI y validación con Pydantic
- Tests automáticos con pytest
- Migración del almacenamiento de archivos JSON a SQLite
- Interfaz web

## Próximos pasos

- Migrar también la versión de consola a SQLite
- Usar el id del gasto en la interfaz web
- Dockerizar el proyecto
- Añadir autenticación
- Conectar un agente de IA que use la API como herramienta

## Ejecutar con Docker

Con Docker instalado no hace falta instalar Python ni las librerías.

Construir la imagen:

```
docker build -t fluxo .
```

Arrancar el contenedor:

```
docker run -p 8000:8000 -v fluxo-datos:/data fluxo
```

Abre http://127.0.0.1:8000/app.

El volumen `fluxo-datos` guarda la base de datos fuera del contenedor, así que los gastos se conservan aunque lo pares o lo borres.