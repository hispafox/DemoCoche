---
tipo: skill
skill: pasar-de-fase
grupo: Llevar los proyectos
---

# Skill pasar-de-fase

Comprueba si un proyecto puede pasar a la fase siguiente.

| | |
|---|---|
| Cuándo entra | Cuando pregunten en qué fase está un proyecto, qué le falta para pasar de fase, o pidan cambiarlo. |
| Qué lee | La ficha, `Plan`, `Hallazgos`, `Piezas` y `Ensayos` |
| Qué escribe | La fase, si una persona lo decide |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | [[Pasar de fase]] |
| Qué viene después | [[Skill tareas\|tareas]] y [[Skill panel\|panel]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Mira la fase"] --> P1["2. Comprueba cada condición"] --> P2["3. Dice qué falta y quién"] --> P3["4. Cambia la fase si lo decides"]
```

## Cómo se pide

```
¿Qué le falta al coche para pasar a Validación?
```

```
¿Puede pasar a Prototipo la nevera para vinos?
```

## Qué tiene que salir

- Al coche le faltan los motores, que no tienen proveedor, y cerrar el hallazgo H-05.
- La nevera para vinos puede pasar.

## Con qué probarla

Uno que puede pasar: la nevera para vinos (P-223). Uno al que le falta poco: el coche. Uno en el que la ficha y el plan no coinciden: la cafetera de cápsulas (P-104).

Demos: [[Demo 22 Listo para la fase siguiente]], [[Demo 40 El gestor prepara la mañana]], [[Demo 53 La ficha dice una cosa]] y [[Demo 64 Del encargo a la fábrica]].

## Si no sale bien

Si cambia la fase al preguntar, revisa la regla: comprobar no cambia nada.

## Lo que lee Claude

Este es el texto de `.claude/skills/pasar-de-fase/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Comprueba si un proyecto puede pasar a la fase siguiente, de idea a diseño, prototipo, validación y producción, y cambia la fase cuando una persona lo decide. Úsala cuando pregunten en qué fase está un proyecto, qué le falta para pasar de fase, o pidan cambiarlo.

La fase está en la ficha del proyecto, en la propiedad `fase`. Va en este orden: Idea, Diseño, Prototipo, Validación y Producción.

### Qué tiene que estar

| Para entrar en | Entregado en el `Plan` | Además |
|---|---|---|
| Diseño | «Requisitos aprobados» | La ficha tiene entrega y coste objetivo |
| Prototipo | «Revisión de diseño» y «Planos para prototipo» | |
| Validación | «Prototipo montado» | Las piezas críticas tienen proveedor |
| Producción | «Informe de ensayos» y «Expediente técnico» | Todos los requisitos ensayados y sin muestras que no cumplan |

En todas, ningún hallazgo que bloquee sin cerrar. Si el plan de un proyecto no tiene una de esas entregas, dilo y sigue con las demás.

### Comprobar

1. Lee la ficha y mira la fase.
2. Comprueba lo que hace falta para la fase siguiente, línea por línea, en `Plan`, `Hallazgos`, `Piezas`, `Requisitos` y `Ensayos`.
3. Mira también si cumple lo de la fase en la que dice estar. Si no, dilo lo primero: la ficha y el plan no coinciden.

### Cómo se entrega

Una tabla: qué tiene que estar, cómo está, si vale y quién lo puede resolver. Debajo, una frase: puede pasar o no, y qué es lo primero que hay que hacer.

### Cambiar la fase

1. Lo decide una persona, con su nombre. Si falta algo, enséñaselo antes y pregunta si sigue adelante.
2. Cambia `fase` en la ficha. No toques nada más.
3. Apunta con la skill `tareas` lo que haya quedado pendiente.
4. Ofrece poner al día el panel, con la skill `panel`.

### Reglas

- Comprobar no cambia la fase.
- Una entrega está hecha si el plan dice «Entregado». Si en otro documento parece hecha, dilo y que lo corrija quien lleva el plan.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
