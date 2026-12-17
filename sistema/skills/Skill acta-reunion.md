---
tipo: skill
skill: acta-reunion
grupo: Llevar los proyectos
---

# Skill acta-reunion

Separa decisiones, tareas, cambios que se piden y dudas.

| | |
|---|---|
| Cuándo entra | Cuando traigan notas de una reunión, una transcripción o pidan el acta. |
| Qué lee | Las notas o la transcripción |
| Qué escribe | El acta, en `reuniones/` del proyecto |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | [[Recoger una reunión]] |
| Qué viene después | [[Skill tareas\|tareas]], [[Skill proponer-cambio\|proponer-cambio]] y [[Skill aplicar-cambio\|aplicar-cambio]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Lee las notas"] --> P1["2. Separa en cuatro"] --> P2["3. Enseña el acta"] --> P3["4. Reparte tareas y propuestas"]
```

## Cómo se pide

```
Haz el acta con las notas de demos/ficheros/Notas reunión de la tostadora.txt.
```

## Qué tiene que salir

- Una decisión: la tercera ranura, no.
- La música queda en duda: Ventas se lo piensa.
- El ciclo de 300 segundos: Software dice que lo retira y después duda, así que se pregunta.

## Con qué probarla

Cuatro notas en sucio en `demos/ficheros/`: la del coche, la de la tostadora, una transcripción de varios proyectos y una visita al cliente en la que nadie decide. Y cuatro actas hechas para comparar.

Demos: [[Demo 17 El acta de una reunión]], [[Demo 26 Una reunión sin decisiones]], [[Demo 40 De la reunión a las tareas]], [[Demo 41 Una reunión de varios proyectos]] y [[Demo 64 De la reunión a los documentos]].

## Si no sale bien

Si una opinión sale como decisión, dile quién lo dijo y con qué palabras, y corrige la regla.

## Lo que lee Claude

Este es el texto de `.claude/skills/acta-reunion/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Convierte las notas o la transcripción de una reunión en un acta con decisiones, tareas y propuestas. Úsala cuando traigan notas de una reunión, una transcripción o pidan el acta.

### Pasos

1. Averigua de qué proyecto es, la fecha y quién estuvo. Pregunta lo que falte, de una vez. Si se habló de varios proyectos, haz un acta para cada uno.
2. Separa lo que se dijo en cuatro montones:
   - **Decisiones:** alguien con nombre dijo que sí o que no.
   - **Tareas:** alguien se comprometió a hacer algo.
   - **Cambios que se piden:** alguien propone cambiar el producto, aunque nadie le conteste.
   - **Dudas:** preguntas que se quedaron sin contestar.
3. Escribe el acta en `proyectos/<proyecto>/reuniones/<código> Reunión AAAA-MM-DD.md`, desde `plantillas/Acta.md`, y enlázala en «Reuniones», en la ficha del proyecto.
4. Enseña el acta y pregunta si está bien.
5. Con el visto bueno:
   - las tareas pasan a la lista, con la skill `tareas`;
   - los cambios que se piden pasan a propuesta, con la skill `proponer-cambio`;
   - las decisiones sobre una propuesta se aplican con la skill `aplicar-cambio`, cuando lo pida quien decidió.

El agente `gestor` no puede esperar a que le contestes: deja el acta escrita, apunta las tareas y te lo enseña todo en su respuesta. Los cambios y las decisiones los devuelve en una lista, para seguir con ellos en la conversación principal.

### Reglas

- «Proponlo por escrito» son dos cosas: una tarea para quien lo tiene que escribir y un cambio que se pide.
- Una opinión no es una decisión. Si no está claro, va a dudas.
- Cada tarea tiene un responsable. Si en la reunión no se dijo, se pregunta.
- No se escribe nada que no se dijera.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
