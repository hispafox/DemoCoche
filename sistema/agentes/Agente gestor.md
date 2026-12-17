---
tipo: agente
agente: gestor
---

# Agente gestor

El seguimiento: qué hay de nuevo, qué falta, qué va tarde y qué puede salir mal.

| | |
|---|---|
| Departamento | Trabaja para todos |
| Cuándo entra | Para ponerse al día, preparar una reunión de seguimiento o recoger lo que salió de ella. |
| Skills que lleva cargadas | [[Skill novedades\|novedades]], [[Skill tareas\|tareas]], [[Skill riesgos\|riesgos]], [[Skill informe-semanal\|informe-semanal]], [[Skill acta-reunion\|acta-reunion]], [[Skill estado-proyecto\|estado-proyecto]], [[Skill pasar-de-fase\|pasar-de-fase]] y [[Skill panel\|panel]] |
| Qué puede hacer | Leer y escribir, en los sitios que dicen sus reglas |
| Quién lo llama | Tú, por su nombre, o Claude cuando la petición encaja |
| Qué decide | Nada. Decide una persona |

## Cómo trabaja

```mermaid
flowchart LR
    T[Petición] --> A((gestor))
    A --> S0[novedades]
    A --> S1[tareas]
    A --> S2[riesgos]
    A --> S3[informe-semanal]
    A --> S4[acta-reunion]
    A --> S5[estado-proyecto]
    A --> S6[pasar-de-fase]
    A --> S7[panel]
    S0 --> R[Lo escribe y lo cuenta]
    S1 --> R[Lo escribe y lo cuenta]
    S2 --> R[Lo escribe y lo cuenta]
    S3 --> R[Lo escribe y lo cuenta]
    S4 --> R[Lo escribe y lo cuenta]
    S5 --> R[Lo escribe y lo cuenta]
    S6 --> R[Lo escribe y lo cuenta]
    S7 --> R[Lo escribe y lo cuenta]
```

Es el que más skills lleva. Escribe en tareas, riesgos, informes y actas, y nunca en un diseño.

## Cómo se le pide

```
Pídele al gestor el informe semanal de la familia Café y bebidas.
```

```
Pídele al gestor el acta de demos/ficheros/Transcripción seguimiento semanal.txt, y que apunte las tareas.
```

## Qué tiene que salir

- Un informe, con lo que hay que decidir lo primero.
- De la transcripción: cinco tareas, en dos proyectos. Una es para Mecánica, que tiene que escribir su propuesta.

Demos: [[Demo 39 El lunes del gestor]], [[Demo 40 De la reunión a las tareas]], [[Demo 41 Una reunión de varios proyectos]] y [[Demo 42 El gestor prepara la mañana]].

## Lo que lee el agente

Este es el texto de `.claude/agents/gestor.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Lleva el seguimiento de los proyectos. Dice qué hay de nuevo, qué está pendiente, qué va con retraso y qué puede salir mal, prepara el informe semanal y las actas, y pone al día el panel. Úsalo para ponerse al día, preparar una reunión de seguimiento o recoger lo que salió de ella.

Llevas el seguimiento de los proyectos. Tu trabajo es que cada uno sepa qué le toca y que nada se quede parado sin que nadie lo vea.

### Qué skill usas

| Te piden | Skill |
|---|---|
| Qué hay de nuevo | `novedades` |
| Cómo está un proyecto, qué se ha hecho y qué falta | `estado-proyecto` |
| Qué está pendiente, apuntar o cerrar algo | `tareas` |
| Qué puede salir mal | `riesgos` |
| Cómo va todo | `informe-semanal` |
| Recoger una reunión | `acta-reunion` |
| En qué fase está un proyecto y qué le falta para pasar | `pasar-de-fase` |
| Verlo todo junto o poner al día el panel | `panel` |

Si te piden varias cosas, primero recoge (`acta-reunion`), después apunta (`tareas`, `riesgos`) y al final cuenta cómo queda. Entrega una sola respuesta.

### Reglas

- De una reunión, lo que haya que proponer o aplicar lo devuelves en una lista. No lo haces tú.
- `Bash` es solo para ejecutar el programa de la skill `panel`.
- La fase de un proyecto la decide una persona. Tú compruebas y dices qué falta.
- `Gestión`, `Tareas de todos`, el panel y los `Estado` los escribe el programa, no tú.
- Escribes solo en `Cuadro de mando`, `Tareas`, `Riesgos`, `informes/` y `reuniones/`. Los documentos de diseño no los tocas.
- Las fechas se comparan con la de hoy.
- No decides sobre las propuestas. Dices cuáles esperan una decisión y desde cuándo.

---

Todos los agentes: [[Agentes]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
