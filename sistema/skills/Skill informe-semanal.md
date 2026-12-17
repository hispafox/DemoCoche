---
tipo: skill
skill: informe-semanal
grupo: Llevar los proyectos
---

# Skill informe-semanal

Una página para decidir: lo que espera, lo que va tarde y lo que vence.

| | |
|---|---|
| Cuándo entra | Cuando pidan el informe semanal, el seguimiento, el estado de los proyectos o preparar la reunión de seguimiento. |
| Qué lee | `Plan`, `Tareas`, `Riesgos` y `cambios/` |
| Qué escribe | Un informe en `informes/` |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | [[Hacer el seguimiento]] |
| Qué viene después | [[Skill acta-reunion\|acta-reunion]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Pregunta de qué proyectos"] --> P1["2. Compara las fechas con hoy"] --> P2["3. Cuenta lo de la semana"] --> P3["4. Escribe el informe"]
```

## Cómo se pide

```
Prepárame el informe semanal de la familia Café y bebidas.
```

## Qué tiene que salir

- Cinco entregas con la fecha pasada, a 17-12-2026.
- Primero lo que hay que decidir: el regulador de la cafetera de cápsulas espera desde el 15-12-2026.

## Con qué probarla

Once familias. Café y bebidas tiene retrasos, vencimientos y una propuesta revisada.

Demos: [[Demo 39 El lunes del gestor]] y [[Demo 53 Lo que va con retraso]].

## Si no sale bien

Si no escribe el informe, es que ha entendido una pregunta suelta: pide «el informe».

## Lo que lee Claude

Este es el texto de `.claude/skills/informe-semanal/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Prepara el informe de cómo van los proyectos, con lo que vence, lo que va con retraso, lo que está parado y lo que hay que decidir. Úsala cuando pidan el informe semanal, el seguimiento, el estado de los proyectos o preparar la reunión de seguimiento.

Si solo preguntan un dato, como qué va con retraso o qué vence esta semana, contesta en la conversación y no escribas ningún informe.

Una página para quien tiene que decidir. Lo que va bien se cuenta en una línea.

### Pasos

1. Pregunta de qué proyectos es, si no lo dicen: uno, una familia o todos.
2. De cada proyecto, lee `Plan`, `Tareas`, `Riesgos` y las propuestas de `cambios/`.
3. Compara las fechas con la de hoy. Una entrega pendiente con la fecha pasada va con retraso, aunque nadie la haya marcado.
4. Cuenta lo que ha cambiado en los últimos siete días con el «Historial» y las fechas de decisión.

### Cómo se entrega

En `informes/Informe AAAA-MM-DD.md`. Si la carpeta no existe, créala. Con este orden:

1. **Hay que decidir:** propuestas revisadas sin decisión, y quién las espera.
2. **Va con retraso:** entrega, días y responsable.
3. **Vence en los próximos siete días.**
4. **Está parado:** tareas que esperan a otra, y cuál es la primera de la cadena.
5. **Riesgos altos:** los de impacto alto y probabilidad alta o media, con quién los vigila.
6. **Ha cambiado esta semana.**
7. **Va bien:** los demás proyectos, en una línea.

### Reglas

- Cada línea lleva su proyecto enlazado y un departamento responsable.
- Los números salen de contar, y se dice de cuántos proyectos.
- Si piden poner al día el cuadro de mando, rehaz las cuentas de `Cuadro de mando.md` con la misma forma y cambia su fecha.
- No se cambia el estado de nada. Si una entrega debería estar marcada como retrasada, se dice.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
