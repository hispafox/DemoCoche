---
name: pasar-de-fase
description: Comprueba si un proyecto puede pasar a la fase siguiente, de idea a diseño, prototipo, validación y producción, y cambia la fase cuando una persona lo decide. Úsala cuando pregunten en qué fase está un proyecto, qué le falta para pasar de fase, o pidan cambiarlo.
---

# Pasar de fase

La fase está en la ficha del proyecto, en la propiedad `fase`. Va en este orden: Idea, Diseño, Prototipo, Validación y Producción.

## Qué tiene que estar

| Para entrar en | Entregado en el `Plan` | Además |
|---|---|---|
| Diseño | «Requisitos aprobados» | La ficha tiene entrega y coste objetivo |
| Prototipo | «Revisión de diseño» y «Planos para prototipo» | |
| Validación | «Prototipo montado» | Las piezas críticas tienen proveedor |
| Producción | «Informe de ensayos» y «Expediente técnico» | Todos los requisitos ensayados y sin muestras que no cumplan |

En todas, ningún hallazgo que bloquee sin cerrar. Si el plan de un proyecto no tiene una de esas entregas, dilo y sigue con las demás.

## Comprobar

1. Lee la ficha y mira la fase.
2. Comprueba lo que hace falta para la fase siguiente, línea por línea, en `Plan`, `Hallazgos`, `Piezas`, `Requisitos` y `Ensayos`.
3. Mira también si cumple lo de la fase en la que dice estar. Si no, dilo lo primero: la ficha y el plan no coinciden.

## Cómo se entrega

Una tabla: qué tiene que estar, cómo está, si vale y quién lo puede resolver. Debajo, una frase: puede pasar o no, y qué es lo primero que hay que hacer.

## Cambiar la fase

1. Lo decide una persona, con su nombre. Si falta algo, enséñaselo antes y pregunta si sigue adelante.
2. Cambia `fase` en la ficha. No toques nada más.
3. Apunta con la skill `tareas` lo que haya quedado pendiente.
4. Ofrece poner al día el panel, con la skill `panel`.

## Reglas

- Comprobar no cambia la fase.
- Una entrega está hecha si el plan dice «Entregado». Si en otro documento parece hecha, dilo y que lo corrija quien lleva el plan.
