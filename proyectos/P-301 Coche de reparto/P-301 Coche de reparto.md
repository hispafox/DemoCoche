---
tipo: proyecto
proyecto: P-301
familia: Vehículos
fase: Prototipo
responsable: Mecánica
inicio: 2026-11-02
entrega: 2027-09-30
coste_objetivo: 6500
---

# P-301 Coche de reparto

Un vehículo eléctrico pequeño para repartir dentro de un recinto. Tiene cuatro ruedas y un motor en cada una.

![Foto de coche de reparto, hecha con IA](img/P-301-foto.jpg)

Familia: [[Vehículos]]

## Cómo va

![[P-301 Estado#Cómo va]]

Lo que está hecho, lo que falta y lo siguiente, en [[P-301 Estado]].

## Documentos

- [[P-301 Diseño base]]
- [[P-301 Diseño mecánico]]
- [[P-301 Electrónica de control]]
- [[P-301 Software de control]]
- [[P-301 Diagramas]]
- [[P-301 Requisitos]]
- [[P-301 Ensayos]]
- [[P-301 Piezas]]
- [[P-301 Hallazgos]]
- [[P-301 No conformidades]]
- [[P-301 Cambios de piezas]]
- [[P-301 Plan]]
- [[P-301 Fabricación]]
- [[P-301 Tareas]]
- [[P-301 Riesgos]]

## Reuniones

- [[P-301 Reunión 2026-11-02]]
- [[P-301 Reunión 2026-12-04]]
- [[P-301 Reunión 2026-12-11]]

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
