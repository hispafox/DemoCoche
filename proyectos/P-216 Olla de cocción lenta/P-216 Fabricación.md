---
tipo: fabricacion
proyecto: P-216
orden: OF-216-01
que_es: Primera serie
unidades: 100
empieza: 2027-03-01
acaba: 2027-03-28
estado: Sin poder empezar
piezas_que_faltan: 20
version: 1
---

# P-216 Fabricación

Proyecto: [[P-216 Olla de cocción lenta]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-216-01 | Primera serie | 100 | 01-03-2027 | 28-03-2027 | Sin poder empezar |

Las fechas son las de [[P-216 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 20 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 3 con alguna muestra que no cumple: R-04, R-11, R-15 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.746,75 €. La última llegaría en 60 días: resistencia de 1 % y otras 2, de [[Circuitos Valdemora]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C20 Resistencia de 1 % | 2.200 | 10 | 2.190 | [[Circuitos Valdemora]] | 60 | No |
| C24 Mazo de cables interno | 100 | 25 | 75 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C26 Pulsador | 300 | 150 | 150 | [[Relés y Mandos Orvalle]] | 60 | No |
| C30 Caja de cartón | 100 | 60 | 40 | [[Cartonajes del Henar]] | 30 | Sí |
| C29 Etiqueta de características | 100 | 25 | 75 | [[Embalajes Las Tres Cruces]] | 25 | No |
| C05 Arandela dentada M4 | 800 | 10 | 790 | [[Estampados Valdelagua]] | 20 | Sí |
| C21 Diodo rectificador | 400 | 0 | 400 | [[Placas Nordeste]] | 20 | No |
| C13 Microcontrolador de 8 bits | 100 | 25 | 75 | [[Cableados Entrerríos]] | 15 | No |
| C02 Carcasa inferior | 100 | 0 | 100 | [[Chapas del Guadalmedina]] | 12 | No |
| C03 Tornillo M3 × 8 | 1.200 | 25 | 1.175 | [[Chapas del Guadalmedina]] | 12 | Sí |
| C07 Soporte de chapa plegada | 200 | 0 | 200 | [[Inyección Costa Brava Sur]] | 12 | No |
| C09 Casquillo de bronce | 200 | 0 | 200 | [[Plásticos Noreste]] | 12 | No |
| C10 Junta tórica | 200 | 0 | 200 | [[Mecanizados Albariza]] | 12 | No |
| C19 Condensador electrolítico | 400 | 150 | 250 | [[Transformadores Peñalara Baja]] | 12 | No |
| C06 Muelle de retorno | 200 | 0 | 200 | [[Muelles Cantizal]] | 7 | No |
| C12 Placa de control | 100 | 25 | 75 | [[Motores Sotogrís]] | 7 | No |
| C27 LED indicador | 200 | 25 | 175 | [[Motores Sotogrís]] | 7 | Sí |
| C04 Tornillo M4 × 12 | 800 | 0 | 800 | [[Tornillería Peñas Altas]] | 5 | No |
| C18 Varistor | 100 | 60 | 40 | [[Cables Fontalba]] | 5 | No |
| C22 Conector de cuatro vías | 300 | 0 | 300 | [[Pulsadores Trigal]] | 5 | Sí |

Los datos son los de [[P-216 Piezas]].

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
| Consumo en marcha | Como máximo, 280 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

10 no conformidades vistas en recepción o en montaje, que han costado 5.621,40 €. La causa que más sale es «plano con una cota antigua», 4 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0148 | C05 | Recepción | Montaje sin seguir la instrucción | 40 | Abierta |
| NC-0149 | C07 | Montaje | Montaje sin seguir la instrucción | 2 | Abierta |
| NC-0151 | C05 | Montaje | Plano con una cota antigua | 40 | En curso |
| NC-0154 | C11 | Recepción | Montaje sin seguir la instrucción | 45 | Cerrada |
| NC-0157 | C15 | Recepción | Plano con una cota antigua | 36 | Cerrada |
| NC-0158 | C25 | Recepción | Plano con una cota antigua | 60 | En curso |
| NC-0160 | C11 | Recepción | Pieza recibida fuera de tolerancia | 47 | Cerrada |
| NC-0161 | C01 | Montaje | Equipo de medida sin calibrar | 38 | Cerrada |
| NC-0162 | C18 | Recepción | Plano con una cota antigua | 10 | Cerrada |
| NC-0163 | C26 | Recepción | Proveedor cambió el material | 5 | Cerrada |

Todas están en [[P-216 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
