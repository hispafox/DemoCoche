---
tipo: fabricacion
proyecto: P-215
orden: OF-215-01
que_es: Primera serie
unidades: 50
empieza: 2027-03-03
acaba: 2027-04-23
estado: Sin poder empezar
piezas_que_faltan: 17
version: 1
---

# P-215 Fabricación

Proyecto: [[P-215 Microondas de 23 litros]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-215-01 | Primera serie | 50 | 03-03-2027 | 23-04-2027 | Sin poder empezar |

Las fechas son las de [[P-215 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 3 de 6 sin entregar | No |
| Las piezas para 50 unidades | Faltan 17 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 3 con alguna muestra que no cumple: R-01, R-07, R-10 | No |
| Ningún hallazgo que bloquee | 1 sin cerrar: H-08 | No |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 50 unidades. Pedirlas cuesta 1.271,20 €. La última llegaría en 60 días: microcontrolador de 8 bits y otras 2, de [[Circuitos Valdemora]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C13 Microcontrolador de 8 bits | 50 | 10 | 40 | [[Circuitos Valdemora]] | 60 | No |
| C18 Varistor | 50 | 0 | 50 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C20 Resistencia de 1 % | 1.100 | 150 | 950 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C19 Condensador electrolítico | 200 | 0 | 200 | [[Sondas Térmicas Retama]] | 45 | No |
| C17 Fusible térmico | 50 | 0 | 50 | [[Electrónica Tresmares]] | 30 | No |
| C23 Cable de red con clavija | 50 | 0 | 50 | [[Electrónica Tresmares]] | 30 | Sí |
| C26 Pulsador | 150 | 60 | 90 | [[Electrónica Tresmares]] | 30 | No |
| C29 Etiqueta de características | 50 | 0 | 50 | [[Embalajes Las Tres Cruces]] | 25 | No |
| C03 Tornillo M3 × 8 | 600 | 0 | 600 | [[Estampados Valdelagua]] | 20 | No |
| C10 Junta tórica | 100 | 60 | 40 | [[Estampados Valdelagua]] | 20 | No |
| C02 Carcasa inferior | 50 | 0 | 50 | [[Mecanizados Albariza]] | 12 | No |
| C06 Muelle de retorno | 100 | 0 | 100 | [[Mecanizados Albariza]] | 12 | Sí |
| C08 Eje de acero de 6 mm | 50 | 0 | 50 | [[Mecanizados Albariza]] | 12 | No |
| C22 Conector de cuatro vías | 150 | 60 | 90 | [[Transformadores Peñalara Baja]] | 12 | No |
| C07 Soporte de chapa plegada | 100 | 0 | 100 | [[Muelles Cantizal]] | 7 | No |
| C15 Regulador de 12 V | 50 | 10 | 40 | [[Motores Sotogrís]] | 7 | Sí |
| C21 Diodo rectificador | 200 | 0 | 200 | [[Motores Sotogrís]] | 7 | No |

Los datos son los de [[P-215 Piezas]].

## 4. Pasos de montaje

```mermaid
flowchart LR
    A[1 · Cuerpo<br/>de abajo] --> B[2 · Mecanismo] --> C[3 · Potencia] --> D[4 · Control] --> E[5 · Cuerpo<br/>de arriba] --> F[Control<br/>final] --> G[Caja]
```

| Paso | Qué se hace | Piezas | Minutos | Qué se mira antes de seguir |
|---|---|---|---|---|
| 1 | Cuerpo de abajo, con sus pies y su junta | C02, C10, C11 | 16,0 | La junta, sin pellizcar |
| 2 | Muelles, soportes y eje | C06, C07, C08, C09 | 22,5 | El mecanismo se mueve sin rozar |
| 3 | Cable de red, fusible térmico, varistor y relé | C23, C17, C18, C16 | 18,0 | La tierra, atornillada con su arandela |
| 4 | Placa, sensores y pulsadores | C12, C25, C26, C27, C28 | 18,0 | Los conectores, con el seguro puesto |
| 5 | Cuerpo de arriba y tornillos | C01, C03, C04, C05 | 9,0 | El par de apriete |

Son **83,5 minutos** por unidad, y el límite es de 90 (R-30). Las 50 unidades suman 69,6 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 8 N·m | R-06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | R-16 |
| Aislamiento | Como mínimo, 7 MΩ | R-15 |
| Consumo en marcha | Como máximo, 1250 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

4 no conformidades vistas en recepción o en montaje, que han costado 2.069,45 €. La causa que más sale es «proveedor cambió el material», 2 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0138 | C14 | Recepción | Cambio sin avisar a compras | 26 | En curso |
| NC-0139 | C06 | Recepción | Pieza recibida fuera de tolerancia | 21 | Cerrada |
| NC-0140 | C17 | Recepción | Proveedor cambió el material | 32 | Abierta |
| NC-0141 | C30 | Recepción | Proveedor cambió el material | 21 | Cerrada |

Todas están en [[P-215 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
