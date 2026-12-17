---
tipo: proceso
---

# Consultar un dato

Que cualquiera pueda preguntar y reciba la misma respuesta, sin molestar a nadie y sin abrir una petición.

| | |
|---|---|
| Quién | Cualquiera |
| Skills | [[Skills#consultar\|consultar]] |
| Qué queda escrito | Nada. Preguntar no deja rastro |

```mermaid
flowchart LR
    A[Pregunta] --> B{¿De qué<br/>proyecto?}
    B --> C[Documento<br/>que toca]
    C --> D{¿Está?}
    D -- Sí --> E[Respuesta<br/>y su sitio]
    D -- No --> F[Quién lo<br/>puede dar]
    E -. quiero cambiarlo .-> G[Proceso<br/>de cambio]
```

## Paso a paso

1. Se pregunta como se habla, en el chat o en Claude Code.
2. Claude busca en el documento que toca y mira si hay una propuesta que lo cambie.
3. Contesta con el dato y con su sitio. Si no está, dice quién lo puede dar.
4. Si después de la respuesta quieres cambiar algo, empieza el proceso [[Cambiar un producto]].

Todos los procesos: [[Procesos]].
