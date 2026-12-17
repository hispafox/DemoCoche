---
tipo: skill
skill: consultar
grupo: Preguntar
---

# Skill consultar

Contesta un dato con su documento y su sección.

| | |
|---|---|
| Cuándo entra | Cuando pregunten un dato, un valor, un porqué, qué norma o requisito se aplica, o quién decidió algo. |
| Qué lee | Los documentos del proyecto que toca |
| Qué escribe | Nada |
| Quién la lleva cargada | [[Agente calidad\|calidad]], [[Agente compras\|compras]], [[Agente delineante\|delineante]], [[Agente documentalista\|documentalista]], [[Agente electronica\|electronica]], [[Agente fabricacion\|fabricacion]], [[Agente mecanica\|mecanica]] y [[Agente software\|software]] |
| En qué procesos está | [[Consultar un dato]] |
| Qué viene después | [[Skill proponer-cambio\|proponer-cambio]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Averigua el proyecto"] --> P1["2. Busca en su documento"] --> P2["3. Mira si hay una propuesta que lo cambie"] --> P3["4. Contesta con su sitio"]
```

## Cómo se pide

```
¿Qué fusible general lleva el coche?
```

```
¿Por qué la velocidad máxima es de 25 km/h?
```

## Qué tiene que salir

- 50 A, en [[P-301 Electrónica de control]], sección 2.
- Avisa si otro documento dice otra cosa, o si hay un cambio propuesto.

## Con qué probarla

Los 47 proyectos. Para ver dos valores distintos, el cable de red de la tostadora: 0,75 mm² en el diseño y 1,5 mm² en el escandallo.

Demos: [[Demo 09 La misma pregunta de tres maneras]], [[Demo 25 Tres ofertas en un Excel]], [[Demo 41 Repaso a la documentación]], [[Demo 47 Planos que se quedan viejos]], [[Demo 48 Una infografía para Dirección]], [[Demo 49 De qué nos quejamos]], [[Demo 50 Un proveedor que falla]], [[Demo 52 Piezas que nos pueden parar]] y [[Demo 63 Del proveedor a la solución]].

## Si no sale bien

Si contesta sin decir de dónde sale, falta la regla en `CLAUDE.md`. Si se inventa un dato, pregunta «¿en qué documento está?» y corrige la skill.

## Lo que lee Claude

Este es el texto de `.claude/skills/consultar/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Contesta preguntas sobre los productos con los documentos del vault, siempre de la misma manera y con el sitio del que sale cada dato. Úsala cuando pregunten un dato, un valor, un porqué, qué norma o requisito se aplica, o quién decidió algo.

Una pregunta se contesta con lo que hay escrito. No abre una propuesta, ni una tarea, ni cambia nada.

### Dónde se busca

| Si preguntan por… | Se mira, en este orden |
|---|---|
| Un valor o cómo funciona algo | `Diseño base` y los diseños de cada departamento |
| Qué tiene que cumplir | `Requisitos` |
| Si cumple | `Ensayos` |
| Cómo es, cómo se monta o cómo se conecta | `Diagramas`, y el texto que acompaña a cada imagen |
| Una pieza, un precio o un plazo | `Piezas` y la ficha en `proveedores/` |
| Si se puede fabricar, cómo se monta o en qué orden va | `Fabricación` |
| Por qué es así o quién lo decidió | «Historial» del documento y la propuesta que enlaza |
| Qué falla o qué se discute | `Hallazgos` y `No conformidades` |
| Algo común a varios proyectos | `familias/`, `proveedores/` y `departamentos/` |

### Pasos

1. Averigua de qué proyecto hablan. Si puede ser más de uno, pregunta cuál.
2. Busca en el sitio que toca. Después mira si hay una propuesta en `cambios/` que lo cambie.
3. Si el dato sale en dos documentos, compáralos.
4. Contesta.

### Cómo se contesta

1. **La respuesta**, en la primera frase.
2. **De dónde sale:** documento y sección.
3. **Lo que conviene saber,** solo si lo hay: otro documento dice otra cosa, está sin decidir, hay una propuesta en marcha o está [sin verificar].

Si el dato no está, la respuesta es que no está, dónde se ha mirado y qué departamento lo puede dar.

### Reglas

- La misma pregunta tiene la misma respuesta, la haga quien la haga y como la haga.
- Una cuenta hecha en el momento se enseña como cuenta, con los datos de los que sale.
- No se rellena ningún hueco con lo que suele ser normal en otros productos.
- Si lo que quieren es cambiar algo, díselo y ofrece la skill `proponer-cambio`.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
