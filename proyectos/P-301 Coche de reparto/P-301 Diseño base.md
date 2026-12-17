---
tipo: diseño
proyecto: P-301
departamento: Todos
version: 1
---

# P-301 Diseño base

Proyecto: [[P-301 Coche de reparto]]

## 1. Objeto

Un vehículo eléctrico pequeño para repartir dentro de un recinto. Documento inventado para formación.

El coche es más grande que un electrodoméstico, y su diseño va en tres documentos. Cada departamento lleva el suyo, con su versión:

- [[P-301 Diseño mecánico]]
- [[P-301 Electrónica de control]]
- [[P-301 Software de control]]

## 2. Datos principales

Se leen de sus documentos, así que están siempre al día.

![[P-301 Diseño mecánico#1. Medidas y masas]]

![[P-301 Electrónica de control#4. Consumos]]

## 3. Cómo funciona

```mermaid
flowchart LR
    Pedal --> S[Software<br/>reparte la potencia]
    B[Batería] --> F[Fusible general] --> P[Placa de control]
    S --> P --> M[Un motor en cada rueda]
    M -- velocidad de cada rueda --> S
```

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 07-12-2026 | Documento de partida | |
