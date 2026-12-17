---
tipo: fabricacion
proyecto: P-237
orden: OF-237-01
que_es: Primera serie
unidades: 100
empieza: 2027-03-09
acaba: 2027-04-26
estado: Sin poder empezar
piezas_que_faltan: 22
version: 1
---

# P-237 Fabricación

Proyecto: [[P-237 Secador de pelo]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-237-01 | Primera serie | 100 | 09-03-2027 | 26-04-2027 | Sin poder empezar |

Las fechas son las de [[P-237 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 22 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 2 con alguna muestra que no cumple: R-17, R-22 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 403,90 €. La última llegaría en 60 días: pie de goma y otra más, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C11 Pie de goma | 400 | 150 | 250 | [[Fundición Río Seco]] | 60 | No |
| C12 Placa de control | 100 | 60 | 40 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C02 Carcasa inferior | 100 | 0 | 100 | [[Aceros Montequinto]] | 45 | Sí |
| C18 Varistor | 100 | 60 | 40 | [[Sensores Altozano]] | 45 | No |
| C20 Resistencia de 1 % | 2.200 | 150 | 2.050 | [[Sensores Altozano]] | 45 | No |
| C27 LED indicador | 200 | 25 | 175 | [[Sensores Altozano]] | 45 | No |
| C01 Carcasa superior | 100 | 60 | 40 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C03 Tornillo M3 × 8 | 1.200 | 60 | 1.140 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C04 Tornillo M4 × 12 | 800 | 0 | 800 | [[Gomas Técnicas Arrabal]] | 30 | Sí |
| C10 Junta tórica | 200 | 0 | 200 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C30 Caja de cartón | 100 | 25 | 75 | [[Etiquetas Montelar]] | 15 | No |
| C09 Casquillo de bronce | 200 | 25 | 175 | [[Mecanizados Albariza]] | 12 | Sí |
| C19 Condensador electrolítico | 400 | 0 | 400 | [[Transformadores Peñalara Baja]] | 12 | Sí |
| C25 Sensor de temperatura | 200 | 150 | 50 | [[Transformadores Peñalara Baja]] | 12 | No |
| C16 Relé de 12 V | 100 | 60 | 40 | [[Motores Sotogrís]] | 7 | No |
| C24 Mazo de cables interno | 100 | 60 | 40 | [[Motores Sotogrís]] | 7 | No |
| C05 Arandela dentada M4 | 800 | 0 | 800 | [[Resortes Albariño]] | 5 | No |
| C13 Microcontrolador de 8 bits | 100 | 0 | 100 | [[Motores Pequeños Duero Alto]] | 5 | No |
| C14 Regulador de 5 V | 100 | 60 | 40 | [[Motores Pequeños Duero Alto]] | 5 | No |
| C17 Fusible térmico | 100 | 25 | 75 | [[Pulsadores Trigal]] | 5 | No |
| C26 Pulsador | 300 | 0 | 300 | [[Pulsadores Trigal]] | 5 | No |
| C21 Diodo rectificador | 400 | 0 | 400 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-237 Piezas]].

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
| Consumo en marcha | Como máximo, 2100 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

12 no conformidades vistas en recepción o en montaje, que han costado 5.465,52 €. La causa que más sale es «proveedor cambió el material», 3 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0325 | C28 | Montaje | Proveedor cambió el material | 45 | Cerrada |
| NC-0327 | C23 | Recepción | Pieza recibida fuera de tolerancia | 21 | Abierta |
| NC-0328 | C02 | Montaje | Pieza recibida fuera de tolerancia | 55 | Abierta |
| NC-0334 | C08 | Recepción | Documento con dos versiones | 28 | En curso |
| NC-0337 | C20 | Recepción | Montaje sin seguir la instrucción | 27 | En curso |
| NC-0338 | C26 | Recepción | Proveedor cambió el material | 51 | Cerrada |
| NC-0339 | C16 | Recepción | Proveedor cambió el material | 48 | Cerrada |
| NC-0340 | C04 | Recepción | Cambio sin avisar a compras | 9 | Abierta |
| NC-0341 | C28 | Montaje | Cambio sin avisar a compras | 38 | En curso |
| NC-0343 | C02 | Recepción | Plano con una cota antigua | 38 | En curso |
| NC-0345 | C28 | Recepción | Montaje sin seguir la instrucción | 47 | En curso |
| NC-0346 | C06 | Montaje | Documento con dos versiones | 5 | Cerrada |

Todas están en [[P-237 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
