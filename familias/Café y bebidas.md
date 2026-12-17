---
tipo: familia
proyectos: 4
---

# Café y bebidas

Mueven y calientan agua. Comparten depósitos, bombas, calentadores y la lucha contra el goteo.

## Cómo trabajan

```mermaid
flowchart LR
    D[Depósito] --> B[Bomba o tubo calentado] --> C[Calentador] --> F[Café] --> T[Taza o jarra]
    C --> S[Sensor de temperatura] --> M[Control] --> B
    D -. vacío .-> M
```

## Proyectos

| | Proyecto | Fase | Consumo máx. (W) | Masa máx. (kg) | Ruido máx. (dB) | Coste máx. (€) |
|---|---|---|---|---|---|---|
| ![[P-104-foto.jpg\|110]] | [[P-104 Cafetera de cápsulas]] | Producción | 1350 | 3,1 | 60 | 52 |
| ![[P-202-foto.jpg\|110]] | [[P-202 Hervidor de agua de 1,7 litros]] | Producción | 2200 | 1,3 | 68 | 15 |
| ![[P-203-foto.jpg\|110]] | [[P-203 Cafetera de goteo]] | Producción | 900 | 2,1 | 58 | 22 |
| ![[P-204-foto.jpg\|110]] | [[P-204 Cafetera exprés manual]] | Producción | 1450 | 4,8 | 66 | 74 |

Los valores son los topes de los requisitos de cada proyecto.
