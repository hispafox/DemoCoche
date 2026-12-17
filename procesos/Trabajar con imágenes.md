---
tipo: proceso
---

# Trabajar con imágenes

Que una captura de Mecánica le sirva también a quien no tiene su programa de 3D.

| | |
|---|---|
| Quién | Quien tiene la imagen |
| Skills | [[Skills#imagenes\|imagenes]] y [[Skills#diagramas\|diagramas]] |
| Qué queda escrito | La imagen con su versión, y su descripción en `Diagramas` |

```mermaid
flowchart LR
    A[Captura o foto] --> B[Se guarda con<br/>nombre y versión]
    B --> C[Se describe<br/>lo que se ve]
    C --> D[Se compara con<br/>la versión anterior]
    D --> E{¿Enseña algo que<br/>no está escrito?}
    E -- Sí --> F[Proceso<br/>de cambio]
    E -- No --> G[Lista para<br/>preguntar]
```

## Paso a paso

1. Mecánica saca una captura de su modelo y dice de qué versión es.
2. Claude la guarda y escribe lo que se ve.
3. Si hay una versión anterior, las compara.
4. Si la captura enseña algo que los documentos no dicen, empieza el proceso [[Cambiar un producto]].
5. Desde ese momento, cualquiera pregunta por ella sin abrir el programa de 3D.

Todos los procesos: [[Procesos]].
