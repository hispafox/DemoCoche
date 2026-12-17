---
name: tareas
description: Enseña, apunta y cierra las tareas pendientes de los proyectos. Úsala cuando pregunten qué tareas hay, qué está pendiente, qué tengo que hacer o qué espera a qué, y cuando pidan apuntar una tarea o darla por hecha.
---

# Tareas

Las tareas de cada proyecto están en `proyectos/<código> <nombre>/<código> Tareas.md`, una por fila.

## Enseñar

1. Lee el fichero de tareas del proyecto. Si no dicen proyecto, lee `Tareas de todos.md`, que las junta. Mira su fecha: si es de otro día, ofrece ponerla al día con la skill `panel`.
2. Filtra por departamento si lo dicen.
3. Enseña primero lo que está en curso, después lo pendiente y al final lo que espera a otra tarea, diciendo a cuál.

## Apuntar

1. Usa el número siguiente al último del fichero. Los números no se repiten ni se reutilizan.
2. Mira si ya hay una tarea que lo cubra. Si la hay, amplíala.
3. Rellena qué hay que hacer, quién y de dónde sale. «Quién» es un departamento o Dirección. Si hay fecha, va en el texto. Si falta quién, pregúntalo.
4. Si el proyecto no tiene fichero de tareas, créalo desde `plantillas/Tareas.md` y enlázalo en la ficha del proyecto.

## Cerrar

1. Cambia el estado a `Hecha` y pon la fecha en «Hecha el». La fila se queda.
2. Mira si otra tarea esperaba a esta. Si es así, pásala a `Pendiente` y dilo.

## Reglas

- Los estados son `Pendiente`, `En curso`, `Espera a T-00` y `Hecha`.
- Toca solo las filas que te piden y enseña cómo han quedado.
- Se apuntan y se cierran en el fichero del proyecto, nunca en `Tareas de todos.md`.
