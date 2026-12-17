---
tipo: skill
skill: nuevo-proyecto
grupo: Los documentos
---

# Skill nuevo-proyecto

Crea la carpeta de un proyecto con todos sus documentos.

| | |
|---|---|
| Cuándo entra | Cuando quieran empezar un proyecto o un producto nuevo, o meter en el vault uno que ya existe. |
| Qué lee | Lo que le cuentes y las plantillas |
| Qué escribe | La carpeta entera |
| Quién la lleva cargada | Ningún agente. La usa Claude en la conversación |
| En qué procesos está | [[Dar de alta]] y [[Empezar un proyecto]] |
| Qué viene después | [[Skill nueva-ficha\|nueva-ficha]], [[Skill importar-documento\|importar-documento]], [[Skill diagramas\|diagramas]], [[Skill completar-proyecto\|completar-proyecto]] y [[Skill panel\|panel]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Pregunta lo que falte"] --> P1["2. Enseña la ficha"] --> P2["3. Crea los documentos"] --> P3["4. Apunta lo que no se sabe"]
```

## Cómo se pide

```
Empieza un proyecto con el encargo de demos/ficheros/Encargo del remolque.txt.
```

## Qué tiene que salir

- Pregunta el coste, porque el cliente no da cifra.
- La carpeta P-302, con sus requisitos: 120 kg de carga y 45 kg en vacío como máximo.
- Como duda, si el coche frena bien con el remolque detrás.

## Con qué probarla

El encargo del remolque, en `demos/ficheros/`.

Demos: [[Demo 20 Un proyecto nuevo]], [[Demo 66 Del encargo a la fábrica]] y [[Demo 67 Un proyecto que nace]].

## Si no sale bien

Si rellena el coste por su cuenta, revisa la regla de «a definir por».

## Lo que lee Claude

Este es el texto de `.claude/skills/nuevo-proyecto/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Crea en el vault un proyecto nuevo, con su ficha, sus documentos y sus tareas. Úsala cuando quieran empezar un proyecto o un producto nuevo, o meter en el vault uno que ya existe.

### Pasos

1. Pregunta de una vez lo que falte: qué es, para quién, qué departamentos entran, cuándo se entrega y cuánto puede costar.
2. Propón el código: el siguiente libre. Los P-1xx y los P-2xx son electrodomésticos, y los P-3xx, vehículos.
3. Crea `proyectos/<código> <nombre>/`, con su ficha desde `plantillas/Proyecto.md`. Bajo «Cómo va» lleva `![[<código> Estado#Cómo va]]`, que se rellena al hacer el panel. Empieza en la fase Idea, salvo que digan otra cosa.
4. Si traen documentos, pásalos con la skill `importar-documento`. Si no, crea `<código> Diseño base.md` desde `plantillas/Documento.md`, con las secciones que le pegan y lo que se sabe hasta ahora. Si el producto es tan grande como el P-301, haz además un documento para cada departamento que diseñe, y que el base los junte. Calidad y Compras no diseñan: lo suyo va en `Requisitos`, `Ensayos` y `Piezas`.
5. Crea `<código> Requisitos.md`. Cada requisito lleva su número, se puede comprobar y dice de dónde sale.
6. Crea también `Ensayos`, `Piezas`, `Hallazgos`, `No conformidades` y `Cambios de piezas`, con la misma tabla que tienen en otro proyecto y sin filas.
7. Crea `<código> Plan.md`, `<código> Tareas.md` y `<código> Riesgos.md` desde sus plantillas. En las tareas va lo que ha quedado por definir.
8. Enlaza el proyecto en su familia, en `familias/`, y añade a la ficha el diagrama de quién depende de quién. Si la familia no existe, o hace falta un proveedor o un departamento que no está, créalo con la skill `nueva-ficha`.
9. Crea `<código> Diagramas.md` con la skill `diagramas`: al menos los bloques. Los estados y el montaje, cuando haya datos de los que sacarlos.
10. Comprueba el resultado con la skill `completar-proyecto`.
11. Pon al día el panel con la skill `panel`.

### Reglas

- Lo que no se sabe se escribe como «a definir por» y el departamento. No se rellena.
- Enseña la ficha antes de crear el resto. Si nadie puede contestar, sigue y deja escrito lo que has supuesto.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
