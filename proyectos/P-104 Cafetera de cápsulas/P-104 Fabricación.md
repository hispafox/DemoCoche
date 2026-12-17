---
tipo: fabricacion
proyecto: P-104
orden: OF-104-01
que_es: Primera serie
unidades: 50
empieza: 2027-02-06
acaba: 2027-03-04
estado: Sin poder empezar
piezas_que_faltan: 23
version: 1
---

# P-104 Fabricación

Proyecto: [[P-104 Cafetera de cápsulas]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-104-01 | Primera serie | 50 | 06-02-2027 | 04-03-2027 | Sin poder empezar |

Las fechas son las de [[P-104 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 6 de 6 sin entregar | No |
| Las piezas para 50 unidades | Faltan 23 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 10 con alguna muestra que no cumple: P-104-R01, P-104-R04, P-104-R10, P-104-R12, P-104-R15, P-104-R19, P-104-R23, P-104-R29, P-104-R33, P-104-R34 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 50 unidades. Pedirlas cuesta 1.457,40 €. La última llegaría en 45 días: regulador de 12 V y otras 3, de [[Relés y Mandos Orvalle]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C15 Regulador de 12 V | 50 | 0 | 50 | [[Relés y Mandos Orvalle]] | 45 | Sí |
| C20 Resistencia de 1 % | 1.100 | 0 | 1.100 | [[Relés y Mandos Orvalle]] | 45 | No |
| C22 Conector de cuatro vías | 150 | 120 | 30 | [[Relés y Mandos Orvalle]] | 45 | No |
| C26 Pulsador | 150 | 0 | 150 | [[Relés y Mandos Orvalle]] | 45 | Sí |
| C07 Soporte de chapa plegada | 100 | 0 | 100 | [[Fundición Río Seco]] | 30 | Sí |
| C08 Eje de acero de 6 mm | 50 | 5 | 45 | [[Fundición Río Seco]] | 30 | No |
| C09 Casquillo de bronce | 100 | 0 | 100 | [[Fundición Río Seco]] | 30 | Sí |
| C10 Junta tórica | 100 | 50 | 50 | [[Fundición Río Seco]] | 30 | No |
| C16 Relé de 12 V | 50 | 5 | 45 | [[Circuitos Valdemora]] | 30 | No |
| C29 Etiqueta de características | 50 | 5 | 45 | [[Etiquetas Montelar]] | 20 | No |
| C13 Microcontrolador de 8 bits | 50 | 0 | 50 | [[Electrónica Tresmares]] | 15 | No |
| C14 Regulador de 5 V | 50 | 0 | 50 | [[Componentes Levadía]] | 15 | No |
| C19 Condensador electrolítico | 200 | 20 | 180 | [[Electrónica Tresmares]] | 15 | No |
| C21 Diodo rectificador | 200 | 20 | 180 | [[Componentes Levadía]] | 15 | No |
| C24 Mazo de cables interno | 50 | 0 | 50 | [[Componentes Levadía]] | 15 | No |
| C03 Tornillo M3 × 8 | 600 | 5 | 595 | [[Muelles Cantizal]] | 10 | No |
| C04 Tornillo M4 × 12 | 400 | 50 | 350 | [[Tornillería Peñas Altas]] | 10 | No |
| C06 Muelle de retorno | 100 | 50 | 50 | [[Tornillería Peñas Altas]] | 10 | No |
| C05 Arandela dentada M4 | 400 | 0 | 400 | [[Chapas del Guadalmedina]] | 7 | No |
| C11 Pie de goma | 200 | 20 | 180 | [[Chapas del Guadalmedina]] | 7 | No |
| C18 Varistor | 50 | 0 | 50 | [[Cables Fontalba]] | 7 | No |
| C25 Sensor de temperatura | 100 | 20 | 80 | [[Sensores Altozano]] | 7 | No |
| C28 Zumbador | 50 | 20 | 30 | [[Cables Fontalba]] | 7 | No |

Los datos son los de [[P-104 Piezas]].

## 4. Pasos de montaje

```mermaid
flowchart LR
    A[1 · Cuerpo<br/>de abajo] --> B[2 · Mecanismo] --> C[3 · Potencia] --> D[4 · Control] --> E[5 · Cuerpo<br/>de arriba] --> F[Control<br/>final] --> G[Caja]
```

| Paso | Qué se hace | Piezas | Minutos | Qué se mira antes de seguir |
|---|---|---|---|---|
| 1 | Cuerpo de abajo, con sus pies y su junta | C02, C10, C11 | 2,0 | La junta, sin pellizcar |
| 2 | Muelles, soportes y eje | C06, C07, C08, C09 | 3,0 | El mecanismo se mueve sin rozar |
| 3 | Cable de red, fusible térmico, varistor y relé | C23, C17, C18, C16 | 2,5 | La tierra, atornillada con su arandela |
| 4 | Placa, sensores y pulsadores | C12, C25, C26, C27, C28 | 2,5 | Los conectores, con el seguro puesto |
| 5 | Cuerpo de arriba y tornillos | C01, C03, C04, C05 | 1,0 | El par de apriete |

Son **11,0 minutos** por unidad, y el límite es de 12 (P-104-R30). Las 50 unidades suman 9,2 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 1,2 N·m | P-104-R06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | P-104-R16 |
| Aislamiento | Como mínimo, 7 MΩ | P-104-R15 |
| Consumo en marcha | Como máximo, 1350 W | P-104-R13 |
| Consumo en reposo | Como máximo, 0,5 W | P-104-R14 |
| Respuesta al pulsar | Como máximo, 150 ms | P-104-R21 |
| Número de serie | Grabado y apuntado con su fecha | P-104-R35 |

## 6. Lo que ya ha fallado

6 no conformidades vistas en recepción o en montaje, que han costado 1.818,31 €. Las causas que más salen son «pieza recibida fuera de tolerancia» y «cambio sin avisar a compras», 2 veces cada una.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-030 | C12 | Montaje | Proveedor cambió el material | 10 | Abierta |
| NC-031 | C17 | Montaje | Pieza recibida fuera de tolerancia | 36 | En curso |
| NC-032 | C28 | Montaje | Cambio sin avisar a compras | 39 | Cerrada |
| NC-033 | C23 | Recepción | Plano con una cota antigua | 14 | En curso |
| NC-034 | C19 | Recepción | Cambio sin avisar a compras | 9 | Cerrada |
| NC-035 | C14 | Recepción | Pieza recibida fuera de tolerancia | 7 | En curso |

Todas están en [[P-104 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
