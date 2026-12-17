---
tipo: familia
proyectos: 6
---

# Tostar y asar

Dan calor seco y cercano. Comparten las resistencias, el corte por temperatura y el cuidado con lo que se toca.

## Cómo trabajan

```mermaid
flowchart LR
    R[Red] --> K[Relé] --> C[Resistencias] --> A[Alimento]
    C --> T[Sensor de temperatura] --> M[Control] --> K
    C --> F[Fusible térmico]
    F -. corta .-> R
```

## Proyectos

| | Proyecto | Fase | Consumo máx. (W) | Masa máx. (kg) | Ruido máx. (dB) | Coste máx. (€) |
|---|---|---|---|---|---|---|
| ![[P-101-foto.jpg\|110]] | [[P-101 Tostadora de dos ranuras]] | Diseño | 900 | 1,8 | 55 | 18 |
| ![[P-201-foto.jpg\|110]] | [[P-201 Tostadora de cuatro ranuras]] | Diseño | 1600 | 2,6 | 55 | 27 |
| ![[P-211-foto.jpg\|110]] | [[P-211 Sandwichera]] | Diseño | 750 | 1,6 | 40 | 14 |
| ![[P-212-foto.jpg\|110]] | [[P-212 Gofrera]] | Prototipo | 1000 | 2,2 | 40 | 18 |
| ![[P-213-foto.jpg\|110]] | [[P-213 Plancha de asar]] | Idea | 2000 | 3 | 42 | 25 |
| ![[P-214-foto.jpg\|110]] | [[P-214 Horno de sobremesa de 30 litros]] | Diseño | 1800 | 9,4 | 48 | 69 |

Los valores son los topes de los requisitos de cada proyecto.
