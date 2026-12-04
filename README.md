# Fluxo

Gestor de gastos personal hecho con Python. Empezó como un programa de consola y ahora tiene una API con FastAPI, base de datos SQLite, usuarios con login, tests automáticos, una interfaz web sencilla y soporte para Docker.

Proyecto de aprendizaje: lo voy construyendo paso a paso mientras aprendo backend con Python.

## Qué hace

- Añade, consulta, edita y borra gastos (concepto, importe y categoría)
- Calcula el total y el resumen por categoría
- Registra usuarios y permite iniciar sesión con tokens JWT
- Guarda las contraseñas con hash (bcrypt), nunca en texto plano
- Expone todo mediante una API REST
- Incluye una interfaz web en `/app` y una versión de consola

## Tecnologías

- Python
- FastAPI + Uvicorn
- Pydantic (validación de datos)
- SQLite (base de datos)
- bcrypt (hash de contraseñas) y PyJWT (tokens)
- pytest (tests)
- Docker

## Cómo ejecutarlo

Instala las dependencias:

```
pip install -r requirements.txt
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

Usa la misma base de datos que la API.

## Ejecutar con Docker

Con Docker instalado no hace falta instalar Python ni las librerías.

Construir la imagen:

```
docker build -t fluxo .
```

Arrancar el contenedor:

```
docker run -p 8000:8000 -v fluxo-datos:/data -e FLUXO_SECRET="una-clave-larga-y-aleatoria" fluxo
```

Abre http://127.0.0.1:8000/app.

El volumen `fluxo-datos` guarda la base de datos fuera del contenedor, así que los datos se conservan aunque lo pares o lo borres.

## Variables de entorno

| Variable | Para qué sirve | Valor por defecto |
|---|---|---|
| `FLUXO_DB` | Ruta del archivo de la base de datos | `gastos.db` |
| `FLUXO_SECRET` | Clave con la que se firman los tokens | Una clave solo para desarrollo |

En producción hay que definir siempre `FLUXO_SECRET` con una clave larga y aleatoria. Se puede generar con:

```
python -c "import secrets; print(secrets.token_hex(32))"
```

## Endpoints de la API

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/` | Comprueba que la API funciona |
| GET | `/gastos` | Lista todos los gastos |
| GET | `/gastos/{id}` | Devuelve un gasto |
| POST | `/gastos` | Añade un gasto |
| PUT | `/gastos/{id}` | Edita un gasto |
| DELETE | `/gastos/{id}` | Borra un gasto |
| GET | `/resumen` | Total gastado por categoría |
| POST | `/registro` | Crea un usuario |
| POST | `/login` | Devuelve un token JWT |

Ejemplo de gasto para `POST /gastos`:

```json
{"concepto": "Pizza", "importe": 9.5, "categoria": "comida"}
```

Ejemplo para `POST /registro` y `POST /login`:

```json
{"email": "ana@correo.com", "contrasena": "clave12345"}
```

## Tests

```
pip install pytest httpx
pytest
```

Los tests de la API usan una base de datos temporal, así que no tocan los datos reales.

## Estructura

- `api.py`: endpoints de la API
- `db.py`: acceso a la base de datos SQLite
- `auth.py`: hash de contraseñas y tokens JWT
- `gastos.py`: lógica de gastos y versión de consola
- `index.html`: interfaz web
- `Dockerfile` y `requirements.txt`: ejecución con Docker y dependencias
- `test_api.py`, `test_gastos.py`: tests

## Historial de cambios

- Versión de consola con menú
- API con FastAPI y validación con Pydantic
- Tests automáticos con pytest
- Migración del almacenamiento de JSON a SQLite
- Consulta y edición de gastos
- Interfaz web
- Ejecución con Docker y volumen para los datos
- Registro y login de usuarios con bcrypt y JWT

## Próximos pasos

- Proteger los endpoints de gastos con el token, para que cada usuario vea solo los suyos
- Añadir login a la interfaz web
- Conectar un agente de IA que use la API como herramienta
- Exponer la API como servidor MCP