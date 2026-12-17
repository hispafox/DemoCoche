---
tipo: fabricacion
proyecto: P-202
orden: OF-202-01
que_es: Primera serie
unidades: 100
empieza: 2027-02-09
acaba: 2027-03-31
estado: Sin poder empezar
piezas_que_faltan: 23
version: 1
---

# P-202 Fabricación

Proyecto: [[P-202 Hervidor de agua de 1,7 litros]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-202-01 | Primera serie | 100 | 09-02-2027 | 31-03-2027 | Sin poder empezar |

Las fechas son las de [[P-202 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 5 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 23 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 3 con alguna muestra que no cumple: R-10, R-19, R-22 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.055,90 €. La última llegaría en 60 días: regulador de 12 V, de [[Semiconductores Faro Azul]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C15 Regulador de 12 V | 100 | 0 | 100 | [[Semiconductores Faro Azul]] | 60 | Sí |
| C20 Resistencia de 1 % | 2.200 | 1.200 | 1.000 | [[Sensores Altozano]] | 45 | No |
| C25 Sensor de temperatura | 200 | 60 | 140 | [[Sensores Altozano]] | 45 | No |
| C28 Zumbador | 100 | 0 | 100 | [[Sensores Altozano]] | 45 | No |
| C05 Arandela dentada M4 | 800 | 60 | 740 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C07 Soporte de chapa plegada | 200 | 25 | 175 | [[Troqueles Sierra Parda]] | 30 | No |
| C21 Diodo rectificador | 400 | 150 | 250 | [[Electrónica Tresmares]] | 30 | No |
| C23 Cable de red con clavija | 100 | 60 | 40 | [[Electrónica Tresmares]] | 30 | No |
| C02 Carcasa inferior | 100 | 0 | 100 | [[Plegados Río Tinto Viejo]] | 25 | No |
| C04 Tornillo M4 × 12 | 800 | 60 | 740 | [[Plegados Río Tinto Viejo]] | 25 | No |
| C12 Placa de control | 100 | 25 | 75 | [[Componentes Levadía]] | 25 | Sí |
| C30 Caja de cartón | 100 | 25 | 75 | [[Embalajes Las Tres Cruces]] | 25 | Sí |
| C06 Muelle de retorno | 200 | 60 | 140 | [[Estampados Valdelagua]] | 20 | Sí |
| C09 Casquillo de bronce | 200 | 0 | 200 | [[Estampados Valdelagua]] | 20 | No |
| C19 Condensador electrolítico | 400 | 10 | 390 | [[Placas Nordeste]] | 20 | No |
| C03 Tornillo M3 × 8 | 1.200 | 150 | 1.050 | [[Plásticos Noreste]] | 12 | No |
| C10 Junta tórica | 200 | 0 | 200 | [[Inyección Costa Brava Sur]] | 12 | No |
| C17 Fusible térmico | 100 | 0 | 100 | [[Transformadores Peñalara Baja]] | 12 | Sí |
| C01 Carcasa superior | 100 | 0 | 100 | [[Muelles Cantizal]] | 7 | No |
| C18 Varistor | 100 | 0 | 100 | [[Motores Sotogrís]] | 7 | No |
| C16 Relé de 12 V | 100 | 10 | 90 | [[Cables Fontalba]] | 5 | No |
| C27 LED indicador | 200 | 0 | 200 | [[Cables Fontalba]] | 5 | No |
| C13 Microcontrolador de 8 bits | 100 | 10 | 90 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-202 Piezas]].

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
| Consumo en marcha | Como máximo, 2200 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

9 no conformidades vistas en recepción o en montaje, que han costado 4.463,63 €. Las causas que más salen son «pieza recibida fuera de tolerancia» y «equipo de medida sin calibrar», 2 veces cada una.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0005 | C25 | Recepción | Pieza recibida fuera de tolerancia | 26 | Cerrada |
| NC-0008 | C15 | Montaje | Error de cálculo | 18 | Cerrada |
| NC-0009 | C25 | Montaje | Cambio sin avisar a compras | 16 | Cerrada |
| NC-0010 | C19 | Montaje | Equipo de medida sin calibrar | 4 | En curso |
| NC-0016 | C24 | Recepción | Montaje sin seguir la instrucción | 11 | Cerrada |
| NC-0017 | C05 | Recepción | Equipo de medida sin calibrar | 30 | En curso |
| NC-0021 | C28 | Montaje | Proveedor cambió el material | 44 | Cerrada |
| NC-0022 | C14 | Montaje | Pieza recibida fuera de tolerancia | 12 | En curso |
| NC-0023 | C18 | Recepción | Plano con una cota antigua | 53 | En curso |

Todas están en [[P-202 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
