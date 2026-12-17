---
tipo: proyecto
proyecto: P-201
fase: Diseño
inicio: 2026-11-02
entrega: 2027-09-30
coste_objetivo: 6500
---

# P-201 Coche de reparto

Un vehículo eléctrico pequeño para repartir dentro de un recinto. Tiene cuatro ruedas y un motor en cada una.

## Documentos

- [[P-201 Diseño mecánico]], de [[Mecánica]]
- [[P-201 Electrónica de control]], de [[Electrónica]]
- [[P-201 Software de control]], de [[Software]]
- [[P-201 Requisitos]]
- [[P-201 Tareas]]

## Quién depende de quién

```mermaid
flowchart LR
    M[Mecánica<br/>ruedas, masa y chasis] --> E[Electrónica<br/>batería, fusible y placa]
    E --> S[Software<br/>reparto de potencia y avisos]
    M --> S
    M --> Q[Calidad<br/>frenada y autonomía]
    E --> Q
    S --> Q
    M --> C[Compras<br/>motores y ruedas]
    E --> C
```

Un cambio en las ruedas lo notan todos. En este proyecto, preguntar qué ha cambiado ahorra mucho trabajo.
