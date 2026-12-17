---
tipo: skill
skill: tareas
grupo: Llevar los proyectos
---

# Skill tareas

Enseña, apunta y cierra tareas.

| | |
|---|---|
| Cuándo entra | Cuando pregunten qué tareas hay, qué está pendiente, qué tengo que hacer o qué espera a qué, y cuando pidan apuntar una tarea o darla por hecha. |
| Qué lee | `<código> Tareas` y `Tareas de todos` |
| Qué escribe | La lista de tareas del proyecto |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | En ninguno en concreto |
| Qué viene después | [[Skill panel\|panel]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Busca el proyecto"] --> P1["2. Filtra por departamento"] --> P2["3. Apunta o cierra"] --> P3["4. Mira quién estaba esperando"]
```

## Cómo se pide

```
¿Qué tiene pendiente Compras en el coche?
```

```
El ensayo de calentamiento de la tostadora de dos ranuras ya está hecho.
```

## Qué tiene que salir

- Al cerrar la T-02 de la tostadora, la T-01 deja de esperar.

## Con qué probarla

418 tareas en 47 proyectos. Las que esperan a otra: la T-01 de la tostadora y la T-05 del coche.

Demos: [[Demo 11 Las tareas de cada uno]], [[Demo 39 El lunes del gestor]], [[Demo 40 De la reunión a las tareas]], [[Demo 41 Una reunión de varios proyectos]], [[Demo 42 El gestor prepara la mañana]], [[Demo 64 De la reunión a los documentos]] y [[Demo 65 Del proveedor a la solución]].

## Si no sale bien

Si la lista de todos no tiene la que acabas de apuntar, pide «pon al día el panel».

## Lo que lee Claude

Este es el texto de `.claude/skills/tareas/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Enseña, apunta y cierra las tareas pendientes de los proyectos. Úsala cuando pregunten qué tareas hay, qué está pendiente, qué tengo que hacer o qué espera a qué, y cuando pidan apuntar una tarea o darla por hecha.

Las tareas de cada proyecto están en `proyectos/<código> <nombre>/<código> Tareas.md`, una por fila.

### Enseñar

1. Lee el fichero de tareas del proyecto. Si no dicen proyecto, lee `Tareas de todos.md`, que las junta. Mira su fecha: si es de otro día, ofrece ponerla al día con la skill `panel`.
2. Filtra por departamento si lo dicen.
3. Enseña primero lo que está en curso, después lo pendiente y al final lo que espera a otra tarea, diciendo a cuál.

### Apuntar

1. Usa el número siguiente al último del fichero. Los números no se repiten ni se reutilizan.
2. Mira si ya hay una tarea que lo cubra. Si la hay, amplíala.
3. Rellena qué hay que hacer, quién y de dónde sale. «Quién» es un departamento o Dirección. Si hay fecha, va en el texto. Si falta quién, pregúntalo.
4. Si el proyecto no tiene fichero de tareas, créalo desde `plantillas/Tareas.md` y enlázalo en la ficha del proyecto.

### Cerrar

1. Cambia el estado a `Hecha` y pon la fecha en «Hecha el». La fila se queda.
2. Mira si otra tarea esperaba a esta. Si es así, pásala a `Pendiente` y dilo.

### Reglas

- Los estados son `Pendiente`, `En curso`, `Espera a T-00` y `Hecha`.
- Toca solo las filas que te piden y enseña cómo han quedado.
- Se apuntan y se cierran en el fichero del proyecto, nunca en `Tareas de todos.md`.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
