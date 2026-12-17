---
tipo: fabricacion
proyecto: P-207
orden: OF-207-01
que_es: Primera serie
unidades: 25
empieza: 2027-02-12
acaba: 2027-04-10
estado: Sin poder empezar
piezas_que_faltan: 14
version: 1
---

# P-207 Fabricación

Proyecto: [[P-207 Robot de cocina]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-207-01 | Primera serie | 25 | 12-02-2027 | 10-04-2027 | Sin poder empezar |

Las fechas son las de [[P-207 Plan]]: empieza cuando acaba «Informe de ensayos» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 25 unidades | Faltan 14 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 5 con alguna muestra que no cumple: R-17, R-22, R-28, R-29, R-34 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 25 unidades. Pedirlas cuesta 2.146,85 €. La última llegaría en 60 días: eje de acero de 6 mm y otras 3, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C08 Eje de acero de 6 mm | 25 | 0 | 25 | [[Fundición Río Seco]] | 60 | Sí |
| C20 Resistencia de 1 % | 550 | 150 | 400 | [[Relés y Mandos Orvalle]] | 60 | No |
| C25 Sensor de temperatura | 50 | 10 | 40 | [[Relés y Mandos Orvalle]] | 60 | No |
| C26 Pulsador | 75 | 25 | 50 | [[Circuitos Valdemora]] | 60 | No |
| C03 Tornillo M3 × 8 | 300 | 0 | 300 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C04 Tornillo M4 × 12 | 200 | 60 | 140 | [[Troqueles Sierra Parda]] | 30 | No |
| C19 Condensador electrolítico | 100 | 0 | 100 | [[Componentes Levadía]] | 25 | Sí |
| C29 Etiqueta de características | 25 | 0 | 25 | [[Embalajes Las Tres Cruces]] | 25 | No |
| C07 Soporte de chapa plegada | 50 | 0 | 50 | [[Estampados Valdelagua]] | 20 | No |
| C30 Caja de cartón | 25 | 10 | 15 | [[Etiquetas Montelar]] | 15 | Sí |
| C09 Casquillo de bronce | 50 | 0 | 50 | [[Chapas del Guadalmedina]] | 12 | Sí |
| C24 Mazo de cables interno | 25 | 0 | 25 | [[Motores Sotogrís]] | 7 | Sí |
| C13 Microcontrolador de 8 bits | 25 | 10 | 15 | [[Pulsadores Trigal]] | 5 | Sí |
| C14 Regulador de 5 V | 25 | 10 | 15 | [[Cables Fontalba]] | 5 | Sí |

Los datos son los de [[P-207 Piezas]].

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

Son **83,5 minutos** por unidad, y el límite es de 90 (R-30). Las 25 unidades suman 34,8 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 8 N·m | R-06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | R-16 |
| Aislamiento | Como mínimo, 7 MΩ | R-15 |
| Consumo en marcha | Como máximo, 1500 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

10 no conformidades vistas en recepción o en montaje, que han costado 4.428,90 €. La causa que más sale es «proveedor cambió el material», 3 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0070 | C27 | Recepción | Montaje sin seguir la instrucción | 11 | En curso |
| NC-0071 | C08 | Montaje | Montaje sin seguir la instrucción | 9 | Cerrada |
| NC-0073 | C16 | Recepción | Plano con una cota antigua | 31 | Cerrada |
| NC-0074 | C06 | Recepción | Proveedor cambió el material | 25 | En curso |
| NC-0076 | C19 | Montaje | Cambio sin avisar a compras | 55 | Cerrada |
| NC-0077 | C21 | Montaje | Proveedor cambió el material | 28 | Cerrada |
| NC-0080 | C07 | Montaje | Equipo de medida sin calibrar | 30 | En curso |
| NC-0084 | C02 | Recepción | Proveedor cambió el material | 7 | Cerrada |
| NC-0085 | C25 | Recepción | Error de cálculo | 58 | En curso |
| NC-0088 | C10 | Recepción | Pieza recibida fuera de tolerancia | 45 | Cerrada |

Todas están en [[P-207 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
