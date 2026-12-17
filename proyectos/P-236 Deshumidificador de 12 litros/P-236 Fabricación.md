---
tipo: fabricacion
proyecto: P-236
orden: OF-236-01
que_es: Primera serie
unidades: 50
empieza: 2027-02-21
acaba: 2027-05-01
estado: Sin poder empezar
piezas_que_faltan: 23
version: 1
---

# P-236 Fabricación

Proyecto: [[P-236 Deshumidificador de 12 litros]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-236-01 | Primera serie | 50 | 21-02-2027 | 01-05-2027 | Sin poder empezar |

Las fechas son las de [[P-236 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 3 de 6 sin entregar | No |
| Las piezas para 50 unidades | Faltan 23 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 1 con alguna muestra que no cumple: R-12 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 50 unidades. Pedirlas cuesta 3.231,40 €. La última llegaría en 60 días: soporte de chapa plegada y otras 6, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C07 Soporte de chapa plegada | 100 | 25 | 75 | [[Fundición Río Seco]] | 60 | No |
| C09 Casquillo de bronce | 100 | 60 | 40 | [[Fundición Río Seco]] | 60 | No |
| C17 Fusible térmico | 50 | 10 | 40 | [[Semiconductores Faro Azul]] | 60 | No |
| C20 Resistencia de 1 % | 1.100 | 150 | 950 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C26 Pulsador | 150 | 0 | 150 | [[Circuitos Valdemora]] | 60 | No |
| C29 Etiqueta de características | 50 | 25 | 25 | [[Imprenta Técnica Alameda]] | 60 | No |
| C30 Caja de cartón | 50 | 0 | 50 | [[Imprenta Técnica Alameda]] | 60 | No |
| C08 Eje de acero de 6 mm | 50 | 0 | 50 | [[Aceros Montequinto]] | 45 | Sí |
| C22 Conector de cuatro vías | 150 | 60 | 90 | [[Sensores Altozano]] | 45 | No |
| C25 Sensor de temperatura | 100 | 0 | 100 | [[Sondas Térmicas Retama]] | 45 | No |
| C06 Muelle de retorno | 100 | 0 | 100 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C01 Carcasa superior | 50 | 0 | 50 | [[Juntas y Retenes Olivar]] | 20 | Sí |
| C24 Mazo de cables interno | 50 | 10 | 40 | [[Placas Nordeste]] | 20 | Sí |
| C12 Placa de control | 50 | 0 | 50 | [[Cableados Entrerríos]] | 15 | No |
| C19 Condensador electrolítico | 200 | 150 | 50 | [[Cableados Entrerríos]] | 15 | No |
| C03 Tornillo M3 × 8 | 600 | 0 | 600 | [[Plásticos Noreste]] | 12 | No |
| C05 Arandela dentada M4 | 400 | 60 | 340 | [[Plásticos Noreste]] | 12 | No |
| C10 Junta tórica | 100 | 0 | 100 | [[Mecanizados Albariza]] | 12 | No |
| C28 Zumbador | 50 | 10 | 40 | [[Transformadores Peñalara Baja]] | 12 | No |
| C04 Tornillo M4 × 12 | 400 | 10 | 390 | [[Muelles Cantizal]] | 7 | No |
| C11 Pie de goma | 200 | 25 | 175 | [[Tornillería Peñas Altas]] | 5 | No |
| C18 Varistor | 50 | 25 | 25 | [[Pulsadores Trigal]] | 5 | No |
| C16 Relé de 12 V | 50 | 25 | 25 | [[Conectores Brisamar]] | 3 | Sí |

Los datos son los de [[P-236 Piezas]].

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
| Consumo en marcha | Como máximo, 220 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

1 no conformidades vistas en recepción o en montaje, que han costado 851,30 €. La causa que más sale es «proveedor cambió el material», 1 vez.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0323 | C12 | Montaje | Proveedor cambió el material | 27 | Cerrada |

Todas están en [[P-236 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
