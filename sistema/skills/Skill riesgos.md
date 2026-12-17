---
tipo: skill
skill: riesgos
grupo: Llevar los proyectos
---

# Skill riesgos

Busca qué puede salir mal y lo apunta si le dices que sí.

| | |
|---|---|
| Cuándo entra | Cuando pregunten qué puede salir mal, qué riesgos hay o qué nos puede parar, y cuando pidan apuntar un riesgo. |
| Qué lee | `Piezas`, `Plan`, `Ensayos`, `No conformidades` y `cambios/` |
| Qué escribe | La lista de riesgos |
| Quién la lleva cargada | [[Agente calidad\|calidad]] y [[Agente gestor\|gestor]] |
| En qué procesos está | [[Hacer el seguimiento]] |
| Qué viene después | [[Skill tareas\|tareas]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Lee dónde hay señales"] --> P1["2. Compara con los apuntados"] --> P2["3. Propone los nuevos"] --> P3["4. Espera el visto bueno"]
```

## Cómo se pide

```
¿Qué nos puede parar el segundo prototipo del coche?
```

## Qué tiene que salir

- Los cinco apuntados, con la masa la primera.
- Dos sin apuntar: las ruedas y los conectores de potencia, críticos y a cero.

## Con qué probarla

El coche, con cinco riesgos abiertos, y los demás proyectos con los suyos.

Demos: [[Demo 18 Qué puede salir mal]], [[Demo 39 El lunes del gestor]], [[Demo 65 Del proveedor a la solución]] y [[Demo 67 Un proyecto que nace]].

## Si no sale bien

Si los apunta sin preguntar, revisa la primera regla de la skill.

## Lo que lee Claude

Este es el texto de `.claude/skills/riesgos/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Revisa, apunta y cierra los riesgos de un proyecto. Úsala cuando pregunten qué puede salir mal, qué riesgos hay o qué nos puede parar, y cuando pidan apuntar un riesgo.

Los de cada proyecto están en `<código> Riesgos.md`.

### Buscar

Mira en estos sitios y compáralos con los que ya están apuntados:

| Dónde | Qué es señal de riesgo |
|---|---|
| `Piezas` | Una pieza crítica sin existencias, con plazo largo o de un solo proveedor |
| `Plan` | Una entrega con la fecha pasada y otras que dependen de ella |
| `Requisitos` y `Ensayos` | Uno de seguridad sin ensayo, o que cumple por muy poco |
| `No conformidades` | La misma causa, varias veces |
| `cambios/` | Dos propuestas que gastan el mismo margen |
| `Riesgos` y `Requisitos` del producto al que se engancha o del que depende | Un margen justo que este proyecto también gasta. Repásalos uno a uno |

### Apuntar

1. Usa el número siguiente y rellena todas las columnas.
2. «Qué puede pasar» es una consecuencia, y «Por qué lo creemos», un dato con su documento.
3. «Qué se hace» es una acción con responsable. Apúntala también como tarea.

### Cerrar

Cambia el estado a `Cerrado` o a `Ha pasado`, con la fecha. La fila se queda.

### Reglas

- Propón los riesgos que encuentres y espera el visto bueno antes de apuntarlos.
- Empieza por los de probabilidad e impacto altos.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
