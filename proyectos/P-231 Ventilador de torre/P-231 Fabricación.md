---
tipo: fabricacion
proyecto: P-231
orden: OF-231-01
que_es: Primera serie
unidades: 100
empieza: 2027-02-11
acaba: 2027-03-26
estado: Sin poder empezar
piezas_que_faltan: 19
version: 1
---

# P-231 Fabricación

Proyecto: [[P-231 Ventilador de torre]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-231-01 | Primera serie | 100 | 11-02-2027 | 26-03-2027 | Sin poder empezar |

Las fechas son las de [[P-231 Plan]]: empieza cuando acaba «Informe de ensayos» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 4 de 6 sin entregar | No |
| Las piezas para 100 unidades | Faltan 19 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 4 con alguna muestra que no cumple: R-03, R-25, R-30, R-31 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 100 unidades. Pedirlas cuesta 1.340,10 €. La última llegaría en 45 días: sensor de temperatura y otra más, de [[Sensores Altozano]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C25 Sensor de temperatura | 200 | 0 | 200 | [[Sensores Altozano]] | 45 | No |
| C26 Pulsador | 300 | 10 | 290 | [[Sensores Altozano]] | 45 | Sí |
| C01 Carcasa superior | 100 | 0 | 100 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C03 Tornillo M3 × 8 | 1.200 | 0 | 1.200 | [[Troqueles Sierra Parda]] | 30 | No |
| C04 Tornillo M4 × 12 | 800 | 500 | 300 | [[Troqueles Sierra Parda]] | 30 | No |
| C05 Arandela dentada M4 | 800 | 25 | 775 | [[Troqueles Sierra Parda]] | 30 | No |
| C14 Regulador de 5 V | 100 | 60 | 40 | [[Electrónica Tresmares]] | 30 | No |
| C29 Etiqueta de características | 100 | 0 | 100 | [[Cartonajes del Henar]] | 30 | No |
| C20 Resistencia de 1 % | 2.200 | 60 | 2.140 | [[Componentes Levadía]] | 25 | Sí |
| C24 Mazo de cables interno | 100 | 0 | 100 | [[Componentes Levadía]] | 25 | No |
| C11 Pie de goma | 400 | 10 | 390 | [[Juntas y Retenes Olivar]] | 20 | No |
| C22 Conector de cuatro vías | 300 | 0 | 300 | [[Cableados Entrerríos]] | 15 | No |
| C07 Soporte de chapa plegada | 200 | 10 | 190 | [[Inyección Costa Brava Sur]] | 12 | Sí |
| C09 Casquillo de bronce | 200 | 0 | 200 | [[Mecanizados Albariza]] | 12 | Sí |
| C06 Muelle de retorno | 200 | 0 | 200 | [[Muelles Cantizal]] | 7 | No |
| C15 Regulador de 12 V | 100 | 0 | 100 | [[Motores Sotogrís]] | 7 | No |
| C19 Condensador electrolítico | 400 | 10 | 390 | [[Cables Fontalba]] | 5 | Sí |
| C27 LED indicador | 200 | 60 | 140 | [[Pulsadores Trigal]] | 5 | Sí |
| C12 Placa de control | 100 | 25 | 75 | [[Conectores Brisamar]] | 3 | Sí |

Los datos son los de [[P-231 Piezas]].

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
| Consumo en marcha | Como máximo, 45 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

8 no conformidades vistas en recepción o en montaje, que han costado 4.117,21 €. La causa que más sale es «cambio sin avisar a compras», 3 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0267 | C15 | Montaje | Cambio sin avisar a compras | 19 | Cerrada |
| NC-0269 | C10 | Recepción | Cambio sin avisar a compras | 12 | Cerrada |
| NC-0270 | C07 | Recepción | Cambio sin avisar a compras | 60 | Cerrada |
| NC-0271 | C23 | Recepción | Proveedor cambió el material | 3 | Cerrada |
| NC-0273 | C25 | Recepción | Documento con dos versiones | 14 | En curso |
| NC-0275 | C16 | Recepción | Pieza recibida fuera de tolerancia | 47 | Cerrada |
| NC-0279 | C18 | Recepción | Equipo de medida sin calibrar | 48 | Cerrada |
| NC-0280 | C21 | Recepción | Documento con dos versiones | 22 | Abierta |

Todas están en [[P-231 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
