---
tipo: skill
skill: novedades
grupo: Preguntar
---

# Skill novedades

Dice qué ha cambiado y qué le toca a quien pregunta.

| | |
|---|---|
| Cuándo entra | Cuando pregunten qué hay de nuevo, qué ha cambiado, qué me he perdido o qué me afecta de un cambio. |
| Qué lee | El historial de los documentos, `cambios/` y `Tareas` |
| Qué escribe | Nada |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | En ninguno en concreto |
| Qué viene después | [[Skill tareas\|tareas]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Averigua proyecto y departamento"] --> P1["2. Lee los historiales"] --> P2["3. Lee las propuestas"] --> P3["4. Termina con tus tareas"]
```

## Cómo se pide

```
Soy de Electrónica. ¿Qué ha cambiado en el coche y qué me toca?
```

## Qué tiene que salir

- Ya vale: el fusible pasó de 40 a 50 A el 10-12-2026.
- Sin decidir: la quinta rueda, la batería y los 30 km/h.
- Sus tareas: la T-03 y la T-04.

## Con qué probarla

El coche: un cambio aplicado, cuatro propuestas abiertas y una rechazada.

Demos: [[Demo 10 Qué hay de nuevo]], [[Demo 39 El lunes del gestor]], [[Demo 61 Corregir una skill]] y [[Demo 63 Un cambio de principio a fin]].

## Si no sale bien

Si cuenta una propuesta como si ya valiera, enséñale su `estado` y revisa la regla de la skill.

## Lo que lee Claude

Este es el texto de `.claude/skills/novedades/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Cuenta qué ha cambiado en un proyecto y qué le toca a cada departamento. Úsala cuando pregunten qué hay de nuevo, qué ha cambiado, qué me he perdido o qué me afecta de un cambio.

Pone al día a una persona, empezando por lo que le toca a su departamento.

### Qué necesitas saber

- El proyecto. Si no lo dice y hay varios con novedades, pregunta cuál.
- Su departamento. Si no lo dice, cuéntalo todo y ofrece mirarlo desde el suyo.
- Desde cuándo. Si no lo dice, los últimos 30 días.

### Pasos

1. Lee la tabla «Historial» de los documentos del proyecto. Ahí está lo que ya vale.
2. Lee las propuestas de `cambios/` con su `estado` y su `fecha`.
3. Lee `<código> Tareas.md`.
4. Si hay departamento, lee `departamentos/<departamento>.md` y mira cada novedad con sus preguntas. Rehaz las cuentas que haga falta y enséñalas.

### Cómo se entrega

En este orden, y sin los apartados que se queden vacíos:

- **Ya vale:** documento, versión, qué cambió y cuándo. Si un documento sigue en su versión de partida, no lo nombres.
- **Propuesto, sin decidir:** qué proponen, quién, y en una o dos frases qué le supone a quien pregunta.
- **Tus tareas:** las de su departamento que no están hechas.
- **Pregunta pendiente:** el dato que falta y quién lo tiene, si hay alguno.

### Reglas

- Cada línea lleva su documento y su sección.
- Una propuesta nunca se cuenta como si ya valiera.
- No escribas nada en el vault. Esta skill solo lee.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
