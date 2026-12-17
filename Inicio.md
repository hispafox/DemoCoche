---
tipo: portada
---

# Inicio

Aquí está lo que el equipo sabe de sus proyectos: los documentos que valen, los cambios que alguien ha propuesto y lo que queda por hacer. Todo es inventado.

> [!question] ¿Solo quieres un dato?
> Pregúntalo. «¿Cuántos vatios consume la tostadora?» se contesta con el dato y con el sitio del que sale. No abre ninguna petición.

> [!example] ¿Qué ha cambiado?
> «Soy de Electrónica. ¿Qué hay nuevo en el coche y qué me toca?»

> [!todo] ¿Quieres cambiar algo?
> «Quiero proponer un cambio en la tostadora.» Se escribe aparte, se revisa y lo decide una persona.

## Proyectos

![[Proyectos.base]]

## Propuestas por decidir

![[Propuestas.base]]

## Cómo va un cambio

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

## Departamentos

[[Mecánica]] · [[Electrónica]] · [[Software]] · [[Calidad]] · [[Compras]]

## Cómo está hecho

- [[Cómo funciona]]: las carpetas y el camino de un cambio.
- [[Skills]]: qué hace cada una y cómo se le pide.
- [[Agentes]]: los cinco departamentos.
- [[Cómo se usa]]: en Obsidian, en Claude Code y en el chat con Google Drive.
- [[Guion]]: el guion base de las dos sesiones.
