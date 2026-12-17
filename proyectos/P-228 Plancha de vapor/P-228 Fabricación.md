---
tipo: fabricacion
proyecto: P-228
orden: OF-228-01
que_es: Primera serie
unidades: 100
empieza: 2027-02-24
acaba: 2027-04-12
estado: Sin poder empezar
piezas_que_faltan: 20
version: 1
---

# P-228 Fabricación

Proyecto: [[P-228 Plancha de vapor]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-228-01 | Primera serie | 100 | 24-02-2027 | 12-04-2027 | Sin poder empezar |

Las fechas son las de [[P-228 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 5 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 20 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 7 con alguna muestra que no cumple: R-02, R-05, R-08, R-17, R-24, R-28, R-29 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.176,95 €. La última llegaría en 60 días: resistencia de 1 % y otra más, de [[Relés y Mandos Orvalle]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C20 Resistencia de 1 % | 2.200 | 150 | 2.050 | [[Relés y Mandos Orvalle]] | 60 | Sí |
| C26 Pulsador | 300 | 10 | 290 | [[Circuitos Valdemora]] | 60 | No |
| C01 Carcasa superior | 100 | 0 | 100 | [[Aceros Montequinto]] | 45 | No |
| C18 Varistor | 100 | 60 | 40 | [[Electrónica Tresmares]] | 30 | No |
| C23 Cable de red con clavija | 100 | 25 | 75 | [[Electrónica Tresmares]] | 30 | No |
| C07 Soporte de chapa plegada | 200 | 0 | 200 | [[Plegados Río Tinto Viejo]] | 25 | No |
| C14 Regulador de 5 V | 100 | 60 | 40 | [[Componentes Levadía]] | 25 | Sí |
| C21 Diodo rectificador | 400 | 10 | 390 | [[Componentes Levadía]] | 25 | No |
| C22 Conector de cuatro vías | 300 | 10 | 290 | [[Componentes Levadía]] | 25 | No |
| C02 Carcasa inferior | 100 | 10 | 90 | [[Estampados Valdelagua]] | 20 | Sí |
| C03 Tornillo M3 × 8 | 1.200 | 0 | 1.200 | [[Inyección Costa Brava Sur]] | 12 | No |
| C08 Eje de acero de 6 mm | 100 | 0 | 100 | [[Plásticos Noreste]] | 12 | No |
| C25 Sensor de temperatura | 200 | 150 | 50 | [[Transformadores Peñalara Baja]] | 12 | No |
| C10 Junta tórica | 200 | 0 | 200 | [[Muelles Cantizal]] | 7 | No |
| C05 Arandela dentada M4 | 800 | 0 | 800 | [[Resortes Albariño]] | 5 | No |
| C09 Casquillo de bronce | 200 | 10 | 190 | [[Tornillería Peñas Altas]] | 5 | No |
| C17 Fusible térmico | 100 | 0 | 100 | [[Motores Pequeños Duero Alto]] | 5 | Sí |
| C24 Mazo de cables interno | 100 | 10 | 90 | [[Motores Pequeños Duero Alto]] | 5 | No |
| C28 Zumbador | 100 | 0 | 100 | [[Cables Fontalba]] | 5 | No |
| C27 LED indicador | 200 | 0 | 200 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-228 Piezas]].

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
| Consumo en marcha | Como máximo, 2400 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

5 no conformidades vistas en recepción o en montaje, que han costado 2.146,64 €. La causa que más sale es «proveedor cambió el material», 2 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0247 | C21 | Montaje | Cambio sin avisar a compras | 51 | Cerrada |
| NC-0248 | C01 | Recepción | Proveedor cambió el material | 14 | En curso |
| NC-0252 | C24 | Recepción | Documento con dos versiones | 31 | Cerrada |
| NC-0253 | C01 | Montaje | Pieza recibida fuera de tolerancia | 11 | En curso |
| NC-0254 | C10 | Recepción | Proveedor cambió el material | 50 | Cerrada |

Todas están en [[P-228 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
