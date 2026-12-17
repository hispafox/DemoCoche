---
tipo: fabricacion
proyecto: P-203
orden: OF-203-01
que_es: Primera serie
unidades: 100
empieza: 2027-03-09
acaba: 2027-04-08
estado: Sin poder empezar
piezas_que_faltan: 21
version: 1
---

# P-203 Fabricación

Proyecto: [[P-203 Cafetera de goteo]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-203-01 | Primera serie | 100 | 09-03-2027 | 08-04-2027 | Sin poder empezar |

Las fechas son las de [[P-203 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 21 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 5 con alguna muestra que no cumple: R-05, R-11, R-22, R-23, R-27 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.297,75 €. La última llegaría en 60 días: arandela dentada M4 y otras 3, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C05 Arandela dentada M4 | 800 | 0 | 800 | [[Fundición Río Seco]] | 60 | No |
| C16 Relé de 12 V | 100 | 60 | 40 | [[Semiconductores Faro Azul]] | 60 | No |
| C22 Conector de cuatro vías | 300 | 10 | 290 | [[Relés y Mandos Orvalle]] | 60 | No |
| C24 Mazo de cables interno | 100 | 25 | 75 | [[Circuitos Valdemora]] | 60 | No |
| C08 Eje de acero de 6 mm | 100 | 0 | 100 | [[Plegados Río Tinto Viejo]] | 25 | No |
| C30 Caja de cartón | 100 | 25 | 75 | [[Embalajes Las Tres Cruces]] | 25 | No |
| C02 Carcasa inferior | 100 | 0 | 100 | [[Juntas y Retenes Olivar]] | 20 | No |
| C03 Tornillo M3 × 8 | 1.200 | 0 | 1.200 | [[Estampados Valdelagua]] | 20 | No |
| C11 Pie de goma | 400 | 0 | 400 | [[Estampados Valdelagua]] | 20 | No |
| C13 Microcontrolador de 8 bits | 100 | 0 | 100 | [[Placas Nordeste]] | 20 | No |
| C23 Cable de red con clavija | 100 | 10 | 90 | [[Placas Nordeste]] | 20 | No |
| C28 Zumbador | 100 | 25 | 75 | [[Cableados Entrerríos]] | 15 | No |
| C01 Carcasa superior | 100 | 0 | 100 | [[Plásticos Noreste]] | 12 | Sí |
| C04 Tornillo M4 × 12 | 800 | 10 | 790 | [[Mecanizados Albariza]] | 12 | No |
| C07 Soporte de chapa plegada | 200 | 25 | 175 | [[Mecanizados Albariza]] | 12 | No |
| C10 Junta tórica | 200 | 60 | 140 | [[Inyección Costa Brava Sur]] | 12 | No |
| C15 Regulador de 12 V | 100 | 10 | 90 | [[Transformadores Peñalara Baja]] | 12 | Sí |
| C19 Condensador electrolítico | 400 | 0 | 400 | [[Cables Fontalba]] | 5 | No |
| C20 Resistencia de 1 % | 2.200 | 500 | 1.700 | [[Motores Pequeños Duero Alto]] | 5 | No |
| C27 LED indicador | 200 | 0 | 200 | [[Cables Fontalba]] | 5 | No |
| C12 Placa de control | 100 | 0 | 100 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-203 Piezas]].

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
| Consumo en marcha | Como máximo, 900 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

7 no conformidades vistas en recepción o en montaje, que han costado 2.678,66 €. La causa que más sale es «pieza recibida fuera de tolerancia», 2 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0024 | C22 | Recepción | Pieza recibida fuera de tolerancia | 12 | Abierta |
| NC-0026 | C07 | Montaje | Documento con dos versiones | 44 | En curso |
| NC-0027 | C16 | Montaje | Cambio sin avisar a compras | 58 | Cerrada |
| NC-0029 | C15 | Recepción | Pieza recibida fuera de tolerancia | 16 | Cerrada |
| NC-0030 | C29 | Montaje | Montaje sin seguir la instrucción | 20 | Cerrada |
| NC-0032 | C17 | Recepción | Proveedor cambió el material | 52 | Cerrada |
| NC-0034 | C28 | Montaje | Error de cálculo | 4 | Abierta |

Todas están en [[P-203 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
