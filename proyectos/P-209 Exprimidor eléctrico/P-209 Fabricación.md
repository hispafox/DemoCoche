---
tipo: fabricacion
proyecto: P-209
orden: OF-209-01
que_es: Primera serie
unidades: 100
empieza: 2027-03-04
acaba: 2027-03-28
estado: Sin poder empezar
piezas_que_faltan: 18
version: 1
---

# P-209 Fabricación

Proyecto: [[P-209 Exprimidor eléctrico]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-209-01 | Primera serie | 100 | 04-03-2027 | 28-03-2027 | Sin poder empezar |

Las fechas son las de [[P-209 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 5 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 18 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 2 con alguna muestra que no cumple: R-15, R-29 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 481,10 €. La última llegaría en 60 días: microcontrolador de 8 bits y otra más, de [[Relés y Mandos Orvalle]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C13 Microcontrolador de 8 bits | 100 | 25 | 75 | [[Relés y Mandos Orvalle]] | 60 | No |
| C18 Varistor | 100 | 0 | 100 | [[Semiconductores Faro Azul]] | 60 | No |
| C11 Pie de goma | 400 | 150 | 250 | [[Aceros Montequinto]] | 45 | No |
| C28 Zumbador | 100 | 10 | 90 | [[Sensores Altozano]] | 45 | No |
| C07 Soporte de chapa plegada | 200 | 25 | 175 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C21 Diodo rectificador | 400 | 0 | 400 | [[Electrónica Tresmares]] | 30 | Sí |
| C27 LED indicador | 200 | 60 | 140 | [[Componentes Levadía]] | 25 | No |
| C05 Arandela dentada M4 | 800 | 25 | 775 | [[Estampados Valdelagua]] | 20 | No |
| C14 Regulador de 5 V | 100 | 60 | 40 | [[Cableados Entrerríos]] | 15 | Sí |
| C03 Tornillo M3 × 8 | 1.200 | 150 | 1.050 | [[Inyección Costa Brava Sur]] | 12 | No |
| C04 Tornillo M4 × 12 | 800 | 10 | 790 | [[Chapas del Guadalmedina]] | 12 | No |
| C09 Casquillo de bronce | 200 | 150 | 50 | [[Chapas del Guadalmedina]] | 12 | No |
| C06 Muelle de retorno | 200 | 0 | 200 | [[Muelles Cantizal]] | 7 | No |
| C08 Eje de acero de 6 mm | 100 | 60 | 40 | [[Resortes Albariño]] | 5 | No |
| C19 Condensador electrolítico | 400 | 10 | 390 | [[Cables Fontalba]] | 5 | No |
| C22 Conector de cuatro vías | 300 | 0 | 300 | [[Cables Fontalba]] | 5 | No |
| C25 Sensor de temperatura | 200 | 10 | 190 | [[Pulsadores Trigal]] | 5 | No |
| C20 Resistencia de 1 % | 2.200 | 1.200 | 1.000 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-209 Piezas]].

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

Son **11,0 minutos** por unidad, y el límite es de 12 (R-30). Las 100 unidades suman 18,3 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 1,2 N·m | R-06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | R-16 |
| Aislamiento | Como mínimo, 7 MΩ | R-15 |
| Consumo en marcha | Como máximo, 85 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

12 no conformidades vistas en recepción o en montaje, que han costado 5.091,36 €. La causa que más sale es «cambio sin avisar a compras», 5 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0096 | C07 | Montaje | Cambio sin avisar a compras | 11 | En curso |
| NC-0097 | C19 | Recepción | Documento con dos versiones | 56 | Cerrada |
| NC-0098 | C12 | Recepción | Montaje sin seguir la instrucción | 4 | Cerrada |
| NC-0100 | C19 | Recepción | Cambio sin avisar a compras | 48 | Cerrada |
| NC-0101 | C21 | Recepción | Plano con una cota antigua | 29 | Cerrada |
| NC-0102 | C19 | Recepción | Documento con dos versiones | 20 | En curso |
| NC-0103 | C14 | Montaje | Cambio sin avisar a compras | 42 | Cerrada |
| NC-0105 | C27 | Montaje | Cambio sin avisar a compras | 14 | Cerrada |
| NC-0108 | C30 | Recepción | Plano con una cota antigua | 8 | En curso |
| NC-0110 | C14 | Montaje | Cambio sin avisar a compras | 22 | Cerrada |
| NC-0112 | C18 | Montaje | Montaje sin seguir la instrucción | 46 | Cerrada |
| NC-0114 | C18 | Montaje | Documento con dos versiones | 10 | Cerrada |

Todas están en [[P-209 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
