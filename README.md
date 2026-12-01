# Gestor-gastos

Aplicacion que se encarga de gestionar los gastos esporadicos que vas realizando.

## Qué hace
- Añade gastos que vayas realizando , incluyendo el concepto , importe y categoria
- Muestra todos los gastos realizados almacenados en un JSON
- Muestra el conjunto de los importes agrupados por categorias
- Nos permite abandonar la app
- Nos permite borrar un gasto eligiendolo por su numero
- Tiene control de errores y no permite poner tipos incorrectos en cada uno de los campos

## Cómo ejecutarlo
- Necesario tener python 3 y lanzar el comando python gastos.py

## Proximos pasos
- Pasar una API con FastAPI
- Usar una base de datos 

## API
Arranca con `uvicorn api:app --reload` y abre `/docs`.
- GET `/gastos`: lista los gastos
- POST `/gastos`: añade un gasto
- GET `/resumen`: total por categoría