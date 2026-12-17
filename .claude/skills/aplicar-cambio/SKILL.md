---
name: aplicar-cambio
description: Pasa un cambio ya decidido a los documentos del proyecto, con versión nueva y sus tareas. Úsala cuando una persona apruebe o rechace una propuesta, o pida aplicar un cambio aprobado.
---

# Aplicar un cambio

## Antes de empezar

Hace falta una decisión con nombre. Si quien habla aprueba o rechaza en este momento, vale. Si no está claro quién decide, pregúntalo y para.

## Si se rechaza

Pon en la propuesta `estado: rechazada`, `decide` y `fecha_decision`, y escribe el motivo en `## Decisión`. Ahí se acaba.

## Si se aprueba

1. Pon `estado: aprobada`, `decide` y `fecha_decision`, y escribe la decisión en `## Decisión`.
2. Haz la lista de todo lo que cambia: documento, sección, valor de antes y valor de después. Incluye los datos que dependen de otros, como un consumo total. Enséñala y espera el visto bueno.
3. Cambia solo lo de la lista. Suma uno a `version` y añade una fila a «Historial», con el enlace a la propuesta.
4. Apunta las tareas que salgan con la skill `tareas`, cada una con su departamento.
5. Vuelve a leer los documentos que has tocado y busca el valor antiguo. Si sigue en algún sitio, dilo.
6. Pon `estado: aplicada` en la propuesta.

## Reglas

- Si falta un dato para cambiar una sección, escribe «a definir por» y el departamento, y apúntalo como tarea.
- Los originales de `material/` no se tocan.
- Al terminar, di qué documentos han cambiado, de qué versión a cuál, y qué tareas hay nuevas.
