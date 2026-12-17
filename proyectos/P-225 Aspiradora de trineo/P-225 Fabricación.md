---
tipo: fabricacion
proyecto: P-225
orden: OF-225-01
que_es: Primera serie
unidades: 50
empieza: 2027-02-18
acaba: 2027-04-15
estado: Sin poder empezar
piezas_que_faltan: 18
version: 1
---

# P-225 Fabricación

Proyecto: [[P-225 Aspiradora de trineo]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-225-01 | Primera serie | 50 | 18-02-2027 | 15-04-2027 | Sin poder empezar |

Las fechas son las de [[P-225 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 50 unidades | Faltan 18 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 5 con alguna muestra que no cumple: R-01, R-03, R-15, R-24, R-26 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 50 unidades. Pedirlas cuesta 1.707,80 €. La última llegaría en 60 días: conector de cuatro vías y otras 2, de [[Relés y Mandos Orvalle]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C22 Conector de cuatro vías | 150 | 0 | 150 | [[Relés y Mandos Orvalle]] | 60 | No |
| C23 Cable de red con clavija | 50 | 25 | 25 | [[Circuitos Valdemora]] | 60 | No |
| C29 Etiqueta de características | 50 | 0 | 50 | [[Imprenta Técnica Alameda]] | 60 | No |
| C19 Condensador electrolítico | 200 | 25 | 175 | [[Sondas Térmicas Retama]] | 45 | No |
| C24 Mazo de cables interno | 50 | 0 | 50 | [[Sondas Térmicas Retama]] | 45 | Sí |
| C30 Caja de cartón | 50 | 0 | 50 | [[Etiquetas Montelar]] | 15 | No |
| C01 Carcasa superior | 50 | 10 | 40 | [[Plásticos Noreste]] | 12 | Sí |
| C03 Tornillo M3 × 8 | 600 | 10 | 590 | [[Mecanizados Albariza]] | 12 | No |
| C05 Arandela dentada M4 | 400 | 0 | 400 | [[Mecanizados Albariza]] | 12 | Sí |
| C06 Muelle de retorno | 100 | 60 | 40 | [[Inyección Costa Brava Sur]] | 12 | Sí |
| C08 Eje de acero de 6 mm | 50 | 10 | 40 | [[Inyección Costa Brava Sur]] | 12 | Sí |
| C12 Placa de control | 50 | 0 | 50 | [[Transformadores Peñalara Baja]] | 12 | No |
| C13 Microcontrolador de 8 bits | 50 | 0 | 50 | [[Baterías Altamar]] | 12 | No |
| C04 Tornillo M4 × 12 | 400 | 60 | 340 | [[Muelles Cantizal]] | 7 | Sí |
| C28 Zumbador | 50 | 0 | 50 | [[Motores Sotogrís]] | 7 | No |
| C11 Pie de goma | 200 | 25 | 175 | [[Resortes Albariño]] | 5 | No |
| C26 Pulsador | 150 | 0 | 150 | [[Pulsadores Trigal]] | 5 | Sí |
| C14 Regulador de 5 V | 50 | 0 | 50 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-225 Piezas]].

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
| Consumo en marcha | Como máximo, 800 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

14 no conformidades vistas en recepción o en montaje, que han costado 5.751,81 €. Las causas que más salen son «plano con una cota antigua», «cambio sin avisar a compras» y «pieza recibida fuera de tolerancia», 3 veces cada una.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0210 | C16 | Montaje | Plano con una cota antigua | 27 | Cerrada |
| NC-0212 | C19 | Recepción | Plano con una cota antigua | 6 | Cerrada |
| NC-0213 | C21 | Montaje | Plano con una cota antigua | 14 | Cerrada |
| NC-0218 | C19 | Recepción | Cambio sin avisar a compras | 19 | Cerrada |
| NC-0220 | C28 | Montaje | Documento con dos versiones | 2 | Cerrada |
| NC-0221 | C04 | Recepción | Montaje sin seguir la instrucción | 21 | Cerrada |
| NC-0222 | C21 | Recepción | Equipo de medida sin calibrar | 22 | Abierta |
| NC-0223 | C15 | Recepción | Proveedor cambió el material | 38 | En curso |
| NC-0224 | C07 | Recepción | Proveedor cambió el material | 33 | Abierta |
| NC-0225 | C05 | Recepción | Pieza recibida fuera de tolerancia | 6 | En curso |
| NC-0226 | C30 | Recepción | Pieza recibida fuera de tolerancia | 22 | Cerrada |
| NC-0227 | C10 | Recepción | Cambio sin avisar a compras | 29 | En curso |
| NC-0228 | C01 | Recepción | Cambio sin avisar a compras | 42 | En curso |
| NC-0229 | C26 | Recepción | Pieza recibida fuera de tolerancia | 52 | Abierta |

Todas están en [[P-225 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
