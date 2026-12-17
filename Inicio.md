---
tipo: portada
---

# Inicio

![Un taller con el coche de reparto y varios electrodomésticos. Imagen hecha con IA](sistema/img/portada.jpg)

Aquí está lo que el equipo sabe de sus proyectos: los documentos que valen, los cambios que alguien ha propuesto y lo que queda por hacer. Todo es inventado.

![Preguntar es una cosa y cambiar es otra](sistema/img/preguntar-o-cambiar.svg)

> [!question] ¿Solo quieres un dato?
> Pregúntalo. «¿Qué fusible lleva el coche?» se contesta con el dato y con el sitio del que sale. No abre ninguna petición.

> [!example] ¿Qué me he perdido?
> «Soy de Electrónica. ¿Qué hay nuevo en el coche y qué me toca?»

> [!info] ¿Cómo va un proyecto?
> «¿Cómo va el coche?» Lo hecho, lo que falta y lo siguiente. Está también en el documento `Estado` de cada proyecto.

> [!todo] ¿Quieres cambiar algo?
> «Quiero proponer un cambio en el coche.» Se escribe aparte, se revisa y lo decide una persona.

## Por dónde empezar

- [[P-301 Coche de reparto]]: el proyecto con más movimiento, y el que más se usa en las demos.
- [[P-101 Tostadora de dos ranuras]]: un diseño completo, con sus esquemas y su Word original.
- [[Gestión]]: proyectos, fases, entregas, tareas, cambios y fabricación, todo junto.
- `Panel.html`: lo mismo con gráficos y filtros. Se abre con doble clic desde el explorador.
- [[Cuadro de mando]]: cómo van los plazos, las piezas y la calidad, con gráficos.
- [[P-301 Diagramas]]: planos, esquemas y fotos del coche.
- [[Demos]]: 67 demos cortas, agrupadas por lo que hace falta para hacerlas.
- [[Guion]]: las dos sesiones.
- [[Montarlo desde cero]]: dieciocho pasos para hacer un vault como este a partir de una carpeta vacía.

## Propuestas por decidir

![[Propuestas.base]]

## Cómo va un cambio

![Los cinco pasos de un cambio](sistema/img/camino-de-un-cambio.svg)

```mermaid
flowchart LR
    A[Alguien lo propone] --> B[Carpeta «cambios»]
    B --> C[Cada departamento<br/>dice qué le afecta]
    C --> D{Lo decide<br/>una persona}
    D -- Sí --> E[El documento pasa<br/>a versión nueva]
    D -- No --> F[Queda el motivo]
    E --> G[Tareas para<br/>cada departamento]
    E --> H[Word para entregar]
```

## Lo que une a los proyectos

- **Departamentos:** [[Mecánica]] · [[Electrónica]] · [[Software]] · [[Calidad]] · [[Compras]] · [[Fabricación]]
- **Familias:** [[Tostar y asar]] · [[Cocinar]] · [[Café y bebidas]] · [[Triturar y mezclar]] · [[Conservar]] · [[Limpieza]] · [[Ropa]] · [[Aire y clima]] · [[Cuidado personal]] · [[Medir]] · [[Vehículos]]
- **Proveedores:** [[Proveedores P-1xx]] y [[Proveedores P-2xx]]

## Cómo está hecho

- [[Estructura de carpetas]]: qué hay en cada una, quién escribe y dónde se guarda lo nuevo.
- [[Cómo funciona]]: el camino de un cambio y en qué se apoya Claude.
- [[Procesos]]: once maneras de trabajar, paso a paso.
- [[Skills]]: las 20, con una ficha cada una.
- [[Agentes]]: los nueve, con una ficha cada uno.
- [[Flujo de skills y agentes]]: quién llama a quién, qué escribe y dónde decide una persona.
- [[Datos para probar]]: con qué se prueba cada skill.
- [[Cómo se usa]]: en Obsidian, en Claude Code y en el chat con Google Drive.

## Todos los proyectos

![[Proyectos.base]]
