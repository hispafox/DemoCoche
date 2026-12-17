---
name: proponer-cambio
description: Escribe una propuesta de cambio de un proyecto, aparte de los documentos que valen. Úsala cuando alguien quiera cambiar, añadir o quitar algo de un producto, o diga que se le ha ocurrido una mejora.
---

# Proponer un cambio

Recoge la idea con las palabras de quien la tiene, sin juzgarla. De revisarla se encarga `revisar-propuestas`.

## Pasos

1. Averigua el proyecto, quién lo propone y por qué. Pregunta solo lo que falte, y todo de una vez.
2. Busca en `cambios/` si ya hay una propuesta igual. Si la hay, enséñala y pregunta si se añade ahí. Si ya estaba revisada, cambia el título de esa parte a `## Revisión anterior`, pon `estado: propuesta` y di que hay que volver a revisarla.
3. Busca qué documento y qué sección habría que cambiar.
4. Crea `cambios/<código> <título>.md` desde `plantillas/Propuesta de cambio.md`, con `estado: propuesta` y la fecha de hoy.
5. Enseña la propuesta y di qué queda por mirar y a quién le toca.

## Reglas

- Los documentos del proyecto no se tocan.
- Lo que la persona no ha mirado va en «Lo que no hemos mirado», con su departamento.
- `decide` y `fecha_decision` se dejan vacíos.
- Si lo que quiere es un dato, contéstaselo y no crees nada.
