---
tipo: fabricacion
proyecto: P-220
orden: OF-220-01
que_es: Primera serie
unidades: 100
empieza: 2027-02-07
acaba: 2027-04-24
estado: Sin poder empezar
piezas_que_faltan: 27
version: 1
---

# P-220 Fabricación

Proyecto: [[P-220 Deshidratador de alimentos]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-220-01 | Primera serie | 100 | 07-02-2027 | 24-04-2027 | Sin poder empezar |

Las fechas son las de [[P-220 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 3 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 27 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 3 con alguna muestra que no cumple: R-09, R-25, R-28 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.894,95 €. La última llegaría en 60 días: muelle de retorno y otras 2, de [[Fundición Río Seco]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C06 Muelle de retorno | 200 | 150 | 50 | [[Fundición Río Seco]] | 60 | No |
| C21 Diodo rectificador | 400 | 0 | 400 | [[Semiconductores Faro Azul]] | 60 | No |
| C23 Cable de red con clavija | 100 | 60 | 40 | [[Semiconductores Faro Azul]] | 60 | No |
| C12 Placa de control | 100 | 60 | 40 | [[Sondas Térmicas Retama]] | 45 | No |
| C14 Regulador de 5 V | 100 | 60 | 40 | [[Sondas Térmicas Retama]] | 45 | No |
| C19 Condensador electrolítico | 400 | 10 | 390 | [[Sensores Altozano]] | 45 | No |
| C07 Soporte de chapa plegada | 200 | 10 | 190 | [[Gomas Técnicas Arrabal]] | 30 | Sí |
| C10 Junta tórica | 200 | 0 | 200 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C04 Tornillo M4 × 12 | 800 | 150 | 650 | [[Plegados Río Tinto Viejo]] | 25 | No |
| C20 Resistencia de 1 % | 2.200 | 0 | 2.200 | [[Componentes Levadía]] | 25 | No |
| C25 Sensor de temperatura | 200 | 10 | 190 | [[Componentes Levadía]] | 25 | No |
| C02 Carcasa inferior | 100 | 60 | 40 | [[Estampados Valdelagua]] | 20 | Sí |
| C05 Arandela dentada M4 | 800 | 25 | 775 | [[Estampados Valdelagua]] | 20 | No |
| C17 Fusible térmico | 100 | 60 | 40 | [[Cableados Entrerríos]] | 15 | No |
| C18 Varistor | 100 | 10 | 90 | [[Cableados Entrerríos]] | 15 | No |
| C30 Caja de cartón | 100 | 60 | 40 | [[Etiquetas Montelar]] | 15 | No |
| C03 Tornillo M3 × 8 | 1.200 | 25 | 1.175 | [[Inyección Costa Brava Sur]] | 12 | Sí |
| C08 Eje de acero de 6 mm | 100 | 25 | 75 | [[Plásticos Noreste]] | 12 | No |
| C22 Conector de cuatro vías | 300 | 0 | 300 | [[Transformadores Peñalara Baja]] | 12 | Sí |
| C26 Pulsador | 300 | 0 | 300 | [[Transformadores Peñalara Baja]] | 12 | No |
| C09 Casquillo de bronce | 200 | 25 | 175 | [[Muelles Cantizal]] | 7 | No |
| C15 Regulador de 12 V | 100 | 60 | 40 | [[Motores Sotogrís]] | 7 | No |
| C28 Zumbador | 100 | 25 | 75 | [[Motores Sotogrís]] | 7 | No |
| C01 Carcasa superior | 100 | 0 | 100 | [[Resortes Albariño]] | 5 | No |
| C11 Pie de goma | 400 | 0 | 400 | [[Tornillería Peñas Altas]] | 5 | Sí |
| C16 Relé de 12 V | 100 | 60 | 40 | [[Pulsadores Trigal]] | 5 | Sí |
| C27 LED indicador | 200 | 10 | 190 | [[Cables Fontalba]] | 5 | Sí |

Los datos son los de [[P-220 Piezas]].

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
| Consumo en marcha | Como máximo, 350 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

4 no conformidades vistas en recepción o en montaje, que han costado 1.625,03 €. La causa que más sale es «plano con una cota antigua», 2 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0181 | C30 | Montaje | Plano con una cota antigua | 54 | En curso |
| NC-0182 | C26 | Recepción | Proveedor cambió el material | 47 | En curso |
| NC-0183 | C26 | Recepción | Pieza recibida fuera de tolerancia | 17 | Cerrada |
| NC-0184 | C19 | Montaje | Plano con una cota antigua | 16 | Cerrada |

Todas están en [[P-220 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
