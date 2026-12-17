---
tipo: fabricacion
proyecto: P-204
orden: OF-204-01
que_es: Primera serie
unidades: 50
empieza: 2027-03-02
acaba: 2027-04-01
estado: Sin poder empezar
piezas_que_faltan: 25
version: 1
---

# P-204 Fabricación

Proyecto: [[P-204 Cafetera exprés manual]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-204-01 | Primera serie | 50 | 02-03-2027 | 01-04-2027 | Sin poder empezar |

Las fechas son las de [[P-204 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 50 unidades | Faltan 25 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 5 con alguna muestra que no cumple: R-03, R-04, R-14, R-18, R-19 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 50 unidades. Pedirlas cuesta 2.828,25 €. La última llegaría en 60 días: eje de acero de 6 mm y otras 5, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C08 Eje de acero de 6 mm | 50 | 25 | 25 | [[Fundición Río Seco]] | 60 | No |
| C09 Casquillo de bronce | 100 | 0 | 100 | [[Fundición Río Seco]] | 60 | No |
| C12 Placa de control | 50 | 25 | 25 | [[Circuitos Valdemora]] | 60 | No |
| C14 Regulador de 5 V | 50 | 0 | 50 | [[Semiconductores Faro Azul]] | 60 | No |
| C24 Mazo de cables interno | 50 | 0 | 50 | [[Relés y Mandos Orvalle]] | 60 | No |
| C29 Etiqueta de características | 50 | 10 | 40 | [[Imprenta Técnica Alameda]] | 60 | No |
| C02 Carcasa inferior | 50 | 0 | 50 | [[Aceros Montequinto]] | 45 | No |
| C10 Junta tórica | 100 | 60 | 40 | [[Troqueles Sierra Parda]] | 30 | No |
| C17 Fusible térmico | 50 | 0 | 50 | [[Electrónica Tresmares]] | 30 | No |
| C30 Caja de cartón | 50 | 10 | 40 | [[Cartonajes del Henar]] | 30 | No |
| C28 Zumbador | 50 | 0 | 50 | [[Componentes Levadía]] | 25 | No |
| C05 Arandela dentada M4 | 400 | 0 | 400 | [[Estampados Valdelagua]] | 20 | No |
| C06 Muelle de retorno | 100 | 10 | 90 | [[Juntas y Retenes Olivar]] | 20 | No |
| C07 Soporte de chapa plegada | 100 | 0 | 100 | [[Estampados Valdelagua]] | 20 | No |
| C21 Diodo rectificador | 200 | 0 | 200 | [[Placas Nordeste]] | 20 | No |
| C16 Relé de 12 V | 50 | 0 | 50 | [[Cableados Entrerríos]] | 15 | No |
| C23 Cable de red con clavija | 50 | 0 | 50 | [[Cableados Entrerríos]] | 15 | No |
| C04 Tornillo M4 × 12 | 400 | 0 | 400 | [[Inyección Costa Brava Sur]] | 12 | Sí |
| C19 Condensador electrolítico | 200 | 0 | 200 | [[Baterías Altamar]] | 12 | No |
| C20 Resistencia de 1 % | 1.100 | 150 | 950 | [[Baterías Altamar]] | 12 | No |
| C27 LED indicador | 100 | 0 | 100 | [[Motores Sotogrís]] | 7 | No |
| C01 Carcasa superior | 50 | 10 | 40 | [[Resortes Albariño]] | 5 | No |
| C11 Pie de goma | 200 | 60 | 140 | [[Tornillería Peñas Altas]] | 5 | No |
| C22 Conector de cuatro vías | 150 | 0 | 150 | [[Pulsadores Trigal]] | 5 | Sí |
| C25 Sensor de temperatura | 100 | 0 | 100 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-204 Piezas]].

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

Son **11,0 minutos** por unidad, y el límite es de 12 (R-30). Las 50 unidades suman 9,2 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 1,2 N·m | R-06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | R-16 |
| Aislamiento | Como mínimo, 7 MΩ | R-15 |
| Consumo en marcha | Como máximo, 1450 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

10 no conformidades vistas en recepción o en montaje, que han costado 4.868,18 €. La causa que más sale es «pieza recibida fuera de tolerancia», 4 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0037 | C26 | Recepción | Pieza recibida fuera de tolerancia | 34 | Abierta |
| NC-0038 | C15 | Montaje | Pieza recibida fuera de tolerancia | 9 | Cerrada |
| NC-0039 | C25 | Montaje | Plano con una cota antigua | 32 | Abierta |
| NC-0040 | C29 | Recepción | Pieza recibida fuera de tolerancia | 42 | Abierta |
| NC-0042 | C08 | Montaje | Montaje sin seguir la instrucción | 52 | Cerrada |
| NC-0043 | C25 | Recepción | Plano con una cota antigua | 51 | Cerrada |
| NC-0045 | C07 | Recepción | Plano con una cota antigua | 27 | En curso |
| NC-0047 | C30 | Recepción | Pieza recibida fuera de tolerancia | 22 | Abierta |
| NC-0048 | C18 | Recepción | Equipo de medida sin calibrar | 16 | Cerrada |
| NC-0049 | C28 | Recepción | Cambio sin avisar a compras | 42 | Cerrada |

Todas están en [[P-204 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
