---
tipo: proceso
---

# Fabricar

Que una orden no empiece hasta que haya piezas, planos y decisiones.

| | |
|---|---|
| Quién | Fabricación, con Compras y Calidad |
| Skills | [[Skills#preparar-fabricacion\|preparar-fabricacion]] |
| Qué queda escrito | El documento de fabricación del producto, con su orden |

```mermaid
flowchart LR
    A[¿Podemos<br/>fabricar 50?] --> B{¿Hay piezas<br/>y está todo<br/>decidido?}
    B -- No --> C[Compras pide<br/>lo que falta]
    C --> B
    B -- Sí --> D[Orden<br/>en marcha]
    D --> E[Montaje]
    E --> F{¿Pasa el<br/>control final?}
    F -- Sí --> G[Caja]
    F -- No --> H[No<br/>conformidad]
```

## Paso a paso

1. Se pregunta si se puede fabricar una cantidad. Claude cuenta las piezas y dice cuál tarda más.
2. Compras pide lo que falta.
3. Una persona de Fabricación pone la orden en marcha.
4. Se monta siguiendo los pasos del documento, con lo que se mira en cada uno.
5. Cada unidad pasa el control final. Lo que no pasa se apunta como no conformidad.
6. Al cerrar la orden se apuntan los minutos de verdad, y la siguiente ya no se estima.

## Cómo se pide

```
¿Podemos fabricar 50 cafeteras de cápsulas?
```

```
Prepara el documento de fabricación de la tostadora, para una primera serie de 25.
```

Todos los procesos: [[Procesos]].
