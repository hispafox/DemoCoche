---
tipo: diseño
proyecto: P-301
departamento: Electrónica
version: 2
---

# P-301 Electrónica de control

Proyecto: [[P-301 Coche de reparto]]

## 1. Cómo está montada

```mermaid
flowchart LR
    B[Batería<br/>48 V, 100 Ah] --> F[Fusible general<br/>50 A] --> P[Placa de control]
    P --> M1[Motor 1]
    P --> M2[Motor 2]
    P --> M3[Motor 3]
    P --> M4[Motor 4]
```

## 2. Alimentación

| Dato | Valor |
|---|---|
| Tensión | 48 V |
| Capacidad de la batería | 100 Ah |
| Fusible general | 50 A |

## 3. Placa de control

![La placa, con sus cuatro salidas ocupadas](img/P-301-plano-placa-v1.svg)

- Tiene cuatro salidas de motor, M1 a M4, y las cuatro están ocupadas.
- Cada salida aguanta 15 A.
- Mide 160 × 100 mm, lo justo para la caja que deja Mecánica.
- Los motores, los frenos y el cuadro se hablan por un bus CAN.

## 4. Consumos

![Esquema de potencia y señal, versión 2](img/P-301-esquema-v2.svg)

| Qué consume | Potencia | Corriente a 48 V |
|---|---|---|
| Un motor | 500 W | 10,4 A |
| Los cuatro motores | 2.000 W | 41,7 A |
| Control y luces | 96 W | 2,0 A |
| Total | 2.096 W | 43,7 A |

El consumo medio en reparto se estima en 900 W. Con los 4.800 Wh de la batería salen unas 5,3 horas.

## 5. Puntos abiertos

- Medir el consumo medio en un recorrido de verdad.
- Elegir el conector de la batería.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 02-12-2026 | Documento de partida | |
| 2 | 10-12-2026 | El fusible general pasa de 40 A a 50 A (sección 2) | [[P-301 Fusible general de 50 A]] |
