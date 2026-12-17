---
tipo: skill
skill: completar-proyecto
grupo: Los documentos
---

# Skill completar-proyecto

Dice qué documentación falta y quién la puede dar.

| | |
|---|---|
| Cuándo entra | Cuando pregunten qué documentación falta, si un proyecto está completo, o pidan ponerlo al día. |
| Qué lee | Todos los documentos del proyecto |
| Qué escribe | Lo que digas que se complete |
| Quién la lleva cargada | [[Agente documentalista\|documentalista]] |
| En qué procesos está | [[Empezar un proyecto]] |
| Qué viene después | [[Skill tareas\|tareas]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Comprueba qué documentos hay"] --> P1["2. Mira los huecos de dentro"] --> P2["3. Enseña la tabla"] --> P3["4. Pregunta qué se completa"]
```

## Cómo se pide

```
¿Está completa la documentación del coche?
```

## Qué tiene que salir

- Los documentos están.
- Dentro falta el precio y el proveedor de los motores, seis ensayos y las horas de montaje.

## Con qué probarla

El coche, con huecos por dentro. Para uno al que le falte un documento entero, bórralo en la rama de clase.

Demos: [[Demo 19 Qué documentación falta]], [[Demo 41 Repaso a la documentación]], [[Demo 64 Del encargo a la fábrica]] y [[Demo 65 Un proyecto que nace]].

## Si no sale bien

Si rellena un hueco con un dato que no está, revisa la primera regla.

## Lo que lee Claude

Este es el texto de `.claude/skills/completar-proyecto/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Comprueba que un proyecto tiene toda su documentación y prepara la que falta. Úsala cuando pregunten qué documentación falta, si un proyecto está completo, o pidan ponerlo al día.

### Lo que tiene que tener

Ficha, `Diseño base`, `Diagramas`, `Requisitos`, `Ensayos`, `Piezas`, `Hallazgos`, `No conformidades`, `Cambios de piezas`, `Plan`, `Tareas` y `Riesgos`. Los que están en Producción, o tienen un prototipo en marcha, llevan además `Fabricación`. Las carpetas `cambios` y `reuniones` aparecen con el primer documento.

### Pasos

1. Comprueba qué documentos hay y si la ficha los enlaza todos.
2. Mira dentro:
   - secciones vacías o con «a definir por»;
   - requisitos sin ensayo;
   - piezas sin precio o sin proveedor;
   - entregas sin responsable;
   - diseños sin «Historial»;
   - imágenes sin su descripción al lado;
   - hallazgos cerrados con un cambio que no ha llegado al diseño.
3. Enseña una tabla: documento, si está, qué le falta y quién lo puede dar.
4. Pregunta qué se completa ahora. Lo que se pueda sacar de otros documentos, escríbelo desde su plantilla. Lo demás queda como «a definir por» y se apunta como tarea.

### Reglas

- Lo que falta se dice, no se inventa.
- Un documento que ya existe no se cambia con esta skill. Para eso está `proponer-cambio`.
- Si piden todos los proyectos, primero la tabla completa, y se rellena de uno en uno.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
