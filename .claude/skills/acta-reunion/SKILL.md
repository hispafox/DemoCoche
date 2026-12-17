---
name: acta-reunion
description: Convierte las notas o la transcripción de una reunión en un acta con decisiones, tareas y propuestas. Úsala cuando traigan notas de una reunión, una transcripción o pidan el acta.
---

# Acta de una reunión

## Pasos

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

## Reglas

- «Proponlo por escrito» son dos cosas: una tarea para quien lo tiene que escribir y un cambio que se pide.
- Una opinión no es una decisión. Si no está claro, va a dudas.
- Cada tarea tiene un responsable. Si en la reunión no se dijo, se pregunta.
- No se escribe nada que no se dijera.
