---
tipo: familia
proyectos: 7
---

# Cocinar

Cocinan en un recipiente o en una cavidad cerrada. Comparten la medida de temperatura y los tiempos largos.

## Cómo trabajan

```mermaid
flowchart LR
    U[Receta o programa] --> M[Control] --> P[Calor]
    P --> V[Recipiente] --> T[Sensor de temperatura] --> M
    M --> X[Aviso al acabar]
```

## Proyectos

| | Proyecto | Fase | Consumo máx. (W) | Masa máx. (kg) | Ruido máx. (dB) | Coste máx. (€) |
|---|---|---|---|---|---|---|
| ![[P-102-foto.jpg\|110]] | [[P-102 Freidora de aire de 4 litros]] | Prototipo | 1500 | 4,5 | 62 | 46 |
| ![[P-105-foto.jpg\|110]] | [[P-105 Placa de inducción portátil]] | Diseño | 2000 | 2,9 | 50 | 58 |
| ![[P-215-foto.jpg\|110]] | [[P-215 Microondas de 23 litros]] | Producción | 1250 | 12,5 | 56 | 71 |
| ![[P-216-foto.jpg\|110]] | [[P-216 Olla de cocción lenta]] | Producción | 280 | 4,1 | 35 | 29 |
| ![[P-217-foto.jpg\|110]] | [[P-217 Arrocera]] | Validación | 700 | 2,7 | 38 | 21 |
| ![[P-218-foto.jpg\|110]] | [[P-218 Yogurtera]] | Validación | 25 | 1,5 | 30 | 15 |
| ![[P-221-foto.jpg\|110]] | [[P-221 Panificadora]] | Diseño | 600 | 5,6 | 54 | 52 |

Los valores son los topes de los requisitos de cada proyecto.
