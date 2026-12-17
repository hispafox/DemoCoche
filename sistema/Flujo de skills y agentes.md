---
tipo: sistema
---

# Flujo de skills y agentes

Quién llama a quién, qué escribe cada uno y en qué momento decide una persona.

## El mapa entero

```mermaid
flowchart TD
    T([Tú pides algo]) --> C{{Claude}}
    C -->|un dato| Q[consultar]
    C -->|cómo va| E[estado-proyecto y novedades]
    C -->|un cambio| P[proponer-cambio]
    C -->|un fichero| I[importar-documento]
    C -->|una reunión| M[acta-reunion]
    P --> V[revisar-propuestas]
    V --> D([Decide una persona])
    M --> D
    D --> X[aplicar-cambio]
    X --> Z[(Documentos)]
    I --> Z
    Z --> N[panel]
    N --> E
    Z --> Q
```

Claude elige la skill por su descripción. Un agente entra cuando lo llama una skill, cuando lo nombras o cuando la petición encaja con la suya.

## De la idea al documento

El recorrido más largo, con todos los que participan:

```mermaid
sequenceDiagram
    actor T as Tú
    participant C as Claude
    participant A as Agentes de departamento
    participant V as Vault
    T->>C: Quiero proponer un cambio
    C->>V: proponer-cambio escribe la propuesta
    T->>C: Revísala
    C->>A: revisar-propuestas pregunta a la vez
    A->>V: Cada uno lee lo suyo, con consultar
    A-->>C: Su opinión, con la cuenta
    C->>V: Escribe la «Revisión»
    C-->>T: Tabla y recomendación
    T->>C: Lo apruebo, con mi nombre
    C-->>T: aplicar-cambio enseña la lista
    T->>C: Adelante
    C->>V: Documentos, versión, historial y tareas
    C->>V: panel rehace el estado y el panel
```

## De la reunión a las tareas

```mermaid
flowchart LR
    N[Notas en sucio] --> G((gestor))
    G --> A[acta-reunion]
    A --> O[Acta]
    A --> T[tareas]
    A -. lo que se pide .-> P[proponer-cambio]
    A -. lo que se decide .-> X[aplicar-cambio]
```

El `gestor` llega hasta el acta y las tareas. Las dos flechas discontinuas las sigues tú en la conversación principal, porque hace falta alguien que decida.

## De la idea a la fábrica

```mermaid
flowchart LR
    NF[nueva-ficha] --> NU[nuevo-proyecto]
    NU --> CP[completar-proyecto]
    CP --> PF[pasar-de-fase]
    PF --> FA[preparar-fabricacion]
    FA --> TA[tareas]
    TA --> PA[panel]
    PA --> IN[informe-semanal]
    IN --> PF
```

## Un agente y sus skills

Un agente lleva las suyas ya leídas cuando arranca. Un punto quiere decir que la tiene.

| Skill | [[Agente mecanica\|mecanica]] | [[Agente electronica\|electronica]] | [[Agente software\|software]] | [[Agente calidad\|calidad]] | [[Agente compras\|compras]] | [[Agente fabricacion\|fabricacion]] | [[Agente documentalista\|documentalista]] | [[Agente gestor\|gestor]] | [[Agente delineante\|delineante]] |
|---|---|---|---|---|---|---|---|---|---|
| [[Skill consultar\|consultar]] | ● | ● | ● | ● | ● | ● | ● |  | ● |
| [[Skill estado-proyecto\|estado-proyecto]] |  |  |  |  |  |  |  | ● |  |
| [[Skill novedades\|novedades]] |  |  |  |  |  |  |  | ● |  |
| [[Skill tareas\|tareas]] |  |  |  |  |  |  |  | ● |  |
| [[Skill riesgos\|riesgos]] |  |  |  | ● |  |  |  | ● |  |
| [[Skill informe-semanal\|informe-semanal]] |  |  |  |  |  |  |  | ● |  |
| [[Skill acta-reunion\|acta-reunion]] |  |  |  |  |  |  |  | ● |  |
| [[Skill pasar-de-fase\|pasar-de-fase]] |  |  |  |  |  |  |  | ● |  |
| [[Skill preparar-fabricacion\|preparar-fabricacion]] |  |  |  |  |  | ● |  |  |  |
| [[Skill panel\|panel]] |  |  |  |  |  |  |  | ● |  |
| [[Skill completar-proyecto\|completar-proyecto]] |  |  |  |  |  |  | ● |  |  |
| [[Skill imagenes\|imagenes]] |  |  |  |  |  |  |  |  | ● |
| [[Skill diagramas\|diagramas]] |  |  |  |  |  |  |  |  | ● |

Sin agente, porque se trabajan contigo en la conversación: [[Skill proponer-cambio|proponer-cambio]], [[Skill revisar-propuestas|revisar-propuestas]], [[Skill aplicar-cambio|aplicar-cambio]], [[Skill importar-documento|importar-documento]], [[Skill entregar-word|entregar-word]], [[Skill nuevo-proyecto|nuevo-proyecto]] y [[Skill nueva-ficha|nueva-ficha]].

## Quién escribe dónde

| Sitio | Quién escribe | Hace falta que alguien decida |
|---|---|---|
| Diseños, requisitos y piezas | [[Skill aplicar-cambio\|aplicar-cambio]] | Sí, con su nombre |
| `cambios/` | [[Skill proponer-cambio\|proponer-cambio]] y [[Skill revisar-propuestas\|revisar-propuestas]] | No |
| `Tareas` y `Riesgos` | [[Skill tareas\|tareas]], [[Skill riesgos\|riesgos]] y el agente [[Agente gestor\|gestor]] | Los riesgos, sí |
| `Fabricación` | [[Skill preparar-fabricacion\|preparar-fabricacion]] | Para poner una orden en marcha, sí |
| La fase, en la ficha | [[Skill pasar-de-fase\|pasar-de-fase]] | Sí, con su nombre |
| `Diagramas` e `img/` | [[Skill diagramas\|diagramas]], [[Skill imagenes\|imagenes]] y el agente [[Agente delineante\|delineante]] | No |
| `reuniones/` e `informes/` | [[Skill acta-reunion\|acta-reunion]] e [[Skill informe-semanal\|informe-semanal]] | El acta la da por buena alguien que estuvo |
| `proveedores/`, `familias/` y `departamentos/` | [[Skill nueva-ficha\|nueva-ficha]] | Sí, se enseña antes de guardar |
| `material/` | [[Skill importar-documento\|importar-documento]], solo para guardar el original | No |
| `Estado`, `Gestión`, `Tareas de todos`, `Panel.html` y los proyectos de cada proveedor | [[Skill panel\|panel]] | No |
| `entregables/` | [[Skill entregar-word\|entregar-word]] | Lo lee una persona antes de mandarlo |

## Las tres cosas que no hace ninguno

- Aprobar o rechazar un cambio.
- Escribir en un diseño algo que nadie ha aprobado.
- Rellenar un dato que falta con lo que suele ser normal.

Las fichas, una por una: [[Skills]] y [[Agentes]]. Los recorridos, explicados para quien los usa: [[Procesos]].
