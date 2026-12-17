---
tipo: cuadro
---

# Cuadro de mando

Los 46 electrodomésticos y el coche, a 17-12-2026. Las cuentas salen de los documentos de cada proyecto; las de plazos, piezas y calidad son de los 46 electrodomésticos.

| | |
|---|---|
| Proyectos | 47 |
| Entregas con la fecha pasada | 32 |
| Entregas que vencen en siete días | 17 |
| Ensayos hechos que no cumplen | 207 de 2910 |
| Hallazgos que bloquean, sin cerrar | 14 |
| No conformidades | 427, que han costado 183.342 € |
| Piezas críticas sin existencias | 112 |

## En qué fase están

```mermaid
pie showData title Proyectos por fase
    "Producción" : 15
    "Prototipo" : 14
    "Diseño" : 11
    "Validación" : 6
    "Idea" : 1
```

## Quién tiene entregas con la fecha pasada

```mermaid
xychart-beta horizontal
    title "Entregas con la fecha pasada"
    x-axis ["Calidad", "Mecánica", "Electrónica", "Software", "Compras"]
    y-axis "Entregas" 0 --> 10
    bar [9, 9, 6, 5, 3]
```

## De qué vienen las no conformidades

```mermaid
xychart-beta horizontal
    title "No conformidades por causa"
    x-axis ["Pieza recibida fuera de tolerancia", "Plano con una cota antigua", "Cambio sin avisar a compras", "Proveedor cambió el material", "Documento con dos versiones", "Montaje sin seguir la instrucción", "Error de cálculo", "Equipo de medida sin calibrar"]
    y-axis "Casos" 0 --> 102
    bar [92, 78, 60, 59, 51, 51, 18, 18]
```

```mermaid
xychart-beta horizontal
    title "Lo que han costado, por causa"
    x-axis ["Pieza recibida fuera de tolerancia", "Plano con una cota antigua", "Proveedor cambió el material", "Montaje sin seguir la instrucción", "Cambio sin avisar a compras", "Documento con dos versiones", "Error de cálculo", "Equipo de medida sin calibrar"]
    y-axis "Euros" 0 --> 46165
    bar [41968, 31957, 26168, 24482, 24303, 20052, 7951, 6461]
```

## Cómo van los ensayos

```mermaid
pie showData title Resultado de los ensayos
    "Cumple" : 2703
    "No cumple" : 207
    "Pendiente" : 1211
```

## De qué proveedores dependemos

```mermaid
xychart-beta horizontal
    title "Piezas críticas sin existencias, por proveedor"
    x-axis ["Relés y Mandos Orvalle", "Pulsadores Trigal", "Plásticos Noreste", "Electrónica Tresmares", "Transformadores Peñalara Baja", "Cableados Entrerríos", "Componentes Levadía", "Circuitos Valdemora"]
    y-axis "Piezas" 0 --> 10
    bar [9, 8, 7, 6, 6, 5, 5, 5]
```

La ficha de cada uno dice a qué proyectos deja parados: [[Relés y Mandos Orvalle]] · [[Pulsadores Trigal]] · [[Plásticos Noreste]] · [[Electrónica Tresmares]] · [[Transformadores Peñalara Baja]] · [[Cableados Entrerríos]] · [[Componentes Levadía]] · [[Circuitos Valdemora]].

## Lo que vence en siete días

| Fecha | Proyecto | Entrega | Responsable |
|---|---|---|---|
| 17-12-2026 | [[P-103 Batidora de vaso]] | Prototipo montado | Software |
| 18-12-2026 | [[P-104 Cafetera de cápsulas]] | Planos para prototipo | Electrónica |
| 18-12-2026 | [[P-204 Cafetera exprés manual]] | Prototipo montado | Electrónica |
| 18-12-2026 | [[P-229 Centro de planchado]] | Prototipo montado | Software |
| 18-12-2026 | [[P-239 Cepillo de dientes eléctrico]] | Planos para prototipo | Software |
| 19-12-2026 | [[P-212 Gofrera]] | Prototipo montado | Software |
| 19-12-2026 | [[P-232 Ventilador de techo]] | Prototipo montado | Calidad |
| 19-12-2026 | [[P-233 Calefactor cerámico]] | Planos para prototipo | Calidad |
| 20-12-2026 | [[P-209 Exprimidor eléctrico]] | Prototipo montado | Calidad |
| 20-12-2026 | [[P-228 Plancha de vapor]] | Prototipo montado | Compras |
| 21-12-2026 | [[P-106 Purificador de aire]] | Planos para prototipo | Software |
| 22-12-2026 | [[P-220 Deshidratador de alimentos]] | Prototipo montado | Software |
| 23-12-2026 | [[P-230 Cepillo de vapor para ropa]] | Planos para prototipo | Software |
| 24-12-2026 | [[P-105 Placa de inducción portátil]] | Prototipo montado | Calidad |
| 24-12-2026 | [[P-219 Envasadora al vacío]] | Prototipo montado | Mecánica |
| 24-12-2026 | [[P-237 Secador de pelo]] | Planos para prototipo | Mecánica |
| 24-12-2026 | [[P-239 Cepillo de dientes eléctrico]] | Prototipo montado | Compras |

## Para ponerlo al día

```
Pon al día el cuadro de mando con la fecha de hoy.
```

Lo hace el agente `gestor`, con la skill [[Skills#informe-semanal|informe-semanal]].
