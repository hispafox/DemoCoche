---
tipo: sistema
---

# Estructura de carpetas

Qué hay en cada carpeta, quién escribe en ella y dónde se guarda lo que llega nuevo.

## El árbol

```
DemoCoche/
├── Inicio.md                  la portada: se empieza aquí
├── Gestión.md                 todos los proyectos juntos
├── Tareas de todos.md         las tareas, por departamento
├── Panel.html                 lo mismo, con gráficos y filtros
├── Cuadro de mando.md         plazos, piezas y calidad, con gráficos
├── Guion.md                   las dos sesiones del curso
├── Montarlo desde cero.md     cómo se hace un vault como este
├── CLAUDE.md                  las reglas que lee Claude
├── README.md                  la presentación en GitHub
├── *.base                     las listas que enseña Obsidian
│
├── proyectos/                 lo que vale de cada producto
│   └── P-301 Coche de reparto/
│       ├── P-301 Coche de reparto.md     la ficha
│       ├── P-301 Diseño base.md          y los demás documentos
│       ├── cambios/                      las propuestas
│       ├── reuniones/                    las actas
│       └── img/                          fotos, planos y esquemas
├── proveedores/               una ficha por proveedor
├── familias/                  los productos que se parecen
├── departamentos/             de qué responde cada uno
│
├── material/                  los Word y los Excel originales
├── informes/                  lo que se escribe para Dirección
├── entregables/               los Word que salen
│
├── procesos/                  cómo se hace cada cosa
├── plantillas/                la forma de cada documento nuevo
├── sistema/                   esta documentación
│   ├── skills/                una ficha por skill
│   └── agentes/               una ficha por agente
├── demos/                     las demos, por grupos
│   └── ficheros/              los datos para hacerlas
│
├── .claude/                   lo que usa Claude Code
│   ├── skills/                una carpeta por skill, con su SKILL.md
│   └── agents/                un fichero por agente
└── .obsidian/                 los ajustes de Obsidian
```

`informes/` y `entregables/` aparecen con el primer documento. Obsidian no enseña las carpetas que empiezan por punto: para verlas, abre el vault con el explorador o con VS Code.

## Por dónde pasa un documento

```mermaid
flowchart LR
    M[material/<br/>el original] --> P[proyectos/<br/>lo que vale]
    C[cambios/<br/>lo que se propone] -- aprobado --> P
    R[reuniones/<br/>lo que se habló] --> C
    P --> G[Gestión y panel<br/>lo que se mira]
    P --> I[informes/<br/>lo que se cuenta]
    P --> E[entregables/<br/>lo que sale]
```

## ¿Dónde guardo esto?

| Tengo… | Va en… | Se pide así |
|---|---|---|
| Un Word, un PDF o un Excel que ha llegado | El original en `material/`, y su Markdown en el proyecto | «Mete este Word en el proyecto del coche» |
| Una idea para cambiar algo | `cambios/` del proyecto | «Quiero proponer un cambio» |
| Las notas de una reunión | `reuniones/` del proyecto | «Haz el acta con estas notas» |
| Una foto, una captura o un plano | `img/` del proyecto, con su texto en `Diagramas` | «Guarda esta captura en el coche» |
| Algo que hay que hacer | `<código> Tareas` | «Apunta una tarea para Compras» |
| Un producto nuevo | Una carpeta en `proyectos/` | «Empieza un proyecto» |
| Un proveedor, una familia o un departamento | Su carpeta | «Da de alta a un proveedor» |
| Un documento para mandar fuera | `entregables/` | «Sácame en Word el diseño base» |

No hace falta saberse la carpeta: si se pide así, cada skill lo deja en su sitio.

## Carpeta por carpeta

| Carpeta | Qué hay | Quién escribe |
|---|---|---|
| `proyectos/` | Los documentos que valen | [[Skill aplicar-cambio\|aplicar-cambio]], con un cambio aprobado, y [[Skill nuevo-proyecto\|nuevo-proyecto]] |
| `proveedores/`, `familias/` y `departamentos/` | Lo que une a unos proyectos con otros | [[Skill nueva-ficha\|nueva-ficha]]. A qué proyectos sirve cada proveedor lo pone [[Skill panel\|panel]] |
| `material/` | Los originales, tal como llegaron | [[Skill importar-documento\|importar-documento]], solo para guardarlos. Después no se tocan |
| `informes/` | Un informe por semana | [[Skill informe-semanal\|informe-semanal]] |
| `entregables/` | Los Word, con la versión en el nombre | [[Skill entregar-word\|entregar-word]] |
| `procesos/`, `plantillas/` y `sistema/` | Cómo se trabaja aquí | Una persona, cuando cambia la manera de trabajar |
| `demos/` | Las demos del curso y sus ficheros | Nadie mientras se usa. No sirven para contestar sobre un producto |
| `.claude/` | Las skills y los agentes | Una persona, o Claude cuando se le pide corregir una skill |

## Dentro de un proyecto

Todos llevan los mismos documentos, con el código delante:

| Documento | Para qué | Cómo cambia |
|---|---|---|
| La ficha, con el nombre de la carpeta | La entrada: familia, fase, fechas y enlaces | Al pasar de fase o con un cambio aprobado |
| `Estado` | Lo hecho, lo que falta y lo siguiente | Lo rehace [[Skill panel\|panel]] |
| `Diseño base` | Qué es y cómo está hecho | Con un cambio aprobado |
| `Diagramas` | Planos, esquemas, montaje y fotos, con su texto | Con [[Skill diagramas\|diagramas]] e [[Skill imagenes\|imagenes]] |
| `Requisitos` | Qué tiene que cumplir y quién lo pidió | Con un cambio aprobado |
| `Ensayos` | Si lo cumple | Cuando se hace un ensayo |
| `Piezas` | De qué está hecho, a quién se compra y cuánto tarda | Con un cambio aprobado |
| `Hallazgos`, `No conformidades` y `Cambios de piezas` | Lo que se ha visto, lo que ha salido mal y lo que se ha retocado | Cuando pasa |
| `Plan` | Las entregas y sus fechas | Quien lleva el proyecto |
| `Tareas` y `Riesgos` | Lo que hay que hacer y lo que puede salir mal | Con [[Skill tareas\|tareas]] y [[Skill riesgos\|riesgos]] |
| `Fabricación` | Las órdenes, el montaje y el control final | Con [[Skill preparar-fabricacion\|preparar-fabricacion]]. Solo lo tienen el coche y los que están en Producción |
| `cambios/`, `reuniones/` e `img/` | Las propuestas, las actas y las imágenes | Con su skill |

El coche tiene además tres diseños, uno por departamento: `Diseño mecánico`, `Electrónica de control` y `Software de control`. La tostadora de dos ranuras tiene su `Escandallo`.

## Cómo se llaman las cosas

- **Un proyecto:** código y nombre, como `P-301 Coche de reparto`. La ficha se llama igual que la carpeta.
- **Un documento:** el código delante, como `P-301 Piezas`. Así, dos proyectos no tienen nunca dos documentos con el mismo nombre, y los enlaces no se confunden.
- **Un acta:** con su fecha, `P-301 Reunión 2026-12-11`.
- **Una imagen:** sin espacios ni acentos y con su versión, `P-301-plano-planta-v1.svg`.
- **Sin estos signos:** `? : * " < > | / \`. Windows no los admite en un nombre de fichero.

## Lo que no se cambia a mano

`Gestión`, `Tareas de todos`, `Panel.html` y el `Estado` de cada proyecto los hace un programa con los demás documentos. Si un dato está mal, se corrige en su documento y se pide «Pon al día el panel».

## Qué se comparte

| Para… | Hace falta |
|---|---|
| Preguntar desde el chat, con Google Drive | `proyectos`, `proveedores`, `familias`, `departamentos` y `plantillas`, y el texto de `CLAUDE.md` |
| Trabajar con Claude Code | La carpeta entera, con `.claude` |
| Solo leer | La carpeta entera, abierta en Obsidian |

Los pasos están en [[Cómo se usa]], y por qué está hecho así, en [[Cómo funciona]].
