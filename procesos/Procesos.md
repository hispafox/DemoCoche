---
tipo: procesos
---

# Procesos

Once maneras de trabajar, y cómo se pasa de una a otra.

```mermaid
flowchart TD
    E[Empezar un proyecto] --> C[Consultar un dato]
    A[Dar de alta] --> E
    M[Meter un documento] --> C
    C -- quiero cambiarlo --> X[Cambiar un producto]
    R[Recoger una reunión] --> X
    R --> S[Hacer el seguimiento]
    X --> S
    X --> W[Entregar un documento]
    S --> R
    I[Trabajar con imágenes] --> X
    S --> P[Pasar de fase]
    P --> F[Fabricar]
    F --> S
```

| Proceso | Para qué |
|---|---|
| [[Consultar un dato]] | Que cualquiera pueda preguntar y reciba la misma respuesta, sin molestar a nadie y sin abrir una petición. |
| [[Cambiar un producto]] | Que ningún cambio llegue a los documentos sin que lo sepan los que se ven afectados y sin que alguien lo firme. |
| [[Recoger una reunión]] | Que lo que se habló no dependa de la memoria de nadie. |
| [[Hacer el seguimiento]] | Que los retrasos y las decisiones pendientes se vean cada semana. |
| [[Meter un documento]] | Que todo lo que llega acabe en el mismo sitio y con la misma forma. |
| [[Entregar un documento]] | Que lo que sale fuera sea la última versión y tenga la forma de la casa. |
| [[Dar de alta]] | Que un proveedor, una familia o un departamento nuevos nazcan con la misma forma que los demás y enlazados donde toca. |
| [[Empezar un proyecto]] | Que todos los proyectos nazcan con los mismos documentos. |
| [[Pasar de fase]] | Que la fase de un proyecto diga la verdad, y que nadie empiece un prototipo sin planos. |
| [[Fabricar]] | Que una orden no empiece hasta que haya piezas, planos y decisiones. |
| [[Trabajar con imágenes]] | Que una captura de Mecánica le sirva también a quien no tiene su programa de 3D. |
