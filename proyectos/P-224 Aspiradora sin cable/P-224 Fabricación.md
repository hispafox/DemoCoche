---
tipo: fabricacion
proyecto: P-224
orden: OF-224-01
que_es: Primera serie
unidades: 25
empieza: 2027-03-06
acaba: 2027-04-02
estado: Sin poder empezar
piezas_que_faltan: 16
version: 1
---

# P-224 Fabricación

Proyecto: [[P-224 Aspiradora sin cable]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-224-01 | Primera serie | 25 | 06-03-2027 | 02-04-2027 | Sin poder empezar |

Las fechas son las de [[P-224 Plan]]: empieza cuando acaba «Expediente técnico» y termina con «Primera serie».

## 2. ¿Se puede empezar?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| Las entregas anteriores del plan | 5 de 6 sin entregar | No |
| Las piezas para 25 unidades | Faltan 16 referencias de 30 | No |
| Los requisitos, cumplidos en todas las muestras | 4 con alguna muestra que no cumple: R-04, R-08, R-11, R-13 | No |
| Ningún hallazgo que bloquee | Ninguno | Sí |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para 25 unidades. Pedirlas cuesta 880,25 €. La última llegaría en 60 días: relé de 12 V, de [[Relés y Mandos Orvalle]].

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C16 Relé de 12 V | 25 | 0 | 25 | [[Relés y Mandos Orvalle]] | 60 | No |
| C21 Diodo rectificador | 100 | 0 | 100 | [[Sondas Térmicas Retama]] | 45 | No |
| C26 Pulsador | 75 | 60 | 15 | [[Sondas Térmicas Retama]] | 45 | No |
| C05 Arandela dentada M4 | 200 | 150 | 50 | [[Gomas Técnicas Arrabal]] | 30 | No |
| C09 Casquillo de bronce | 50 | 0 | 50 | [[Troqueles Sierra Parda]] | 30 | No |
| C06 Muelle de retorno | 50 | 0 | 50 | [[Plegados Río Tinto Viejo]] | 25 | Sí |
| C10 Junta tórica | 50 | 0 | 50 | [[Juntas y Retenes Olivar]] | 20 | Sí |
| C07 Soporte de chapa plegada | 50 | 25 | 25 | [[Mecanizados Albariza]] | 12 | Sí |
| C08 Eje de acero de 6 mm | 25 | 0 | 25 | [[Inyección Costa Brava Sur]] | 12 | No |
| C19 Condensador electrolítico | 100 | 0 | 100 | [[Motores Sotogrís]] | 7 | No |
| C03 Tornillo M3 × 8 | 300 | 0 | 300 | [[Tornillería Peñas Altas]] | 5 | Sí |
| C12 Placa de control | 25 | 0 | 25 | [[Cables Fontalba]] | 5 | No |
| C20 Resistencia de 1 % | 550 | 150 | 400 | [[Pulsadores Trigal]] | 5 | Sí |
| C27 LED indicador | 50 | 0 | 50 | [[Motores Pequeños Duero Alto]] | 5 | No |
| C28 Zumbador | 25 | 0 | 25 | [[Pulsadores Trigal]] | 5 | No |
| C17 Fusible térmico | 25 | 0 | 25 | [[Conectores Brisamar]] | 3 | No |

Los datos son los de [[P-224 Piezas]].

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

Son **11,0 minutos** por unidad, y el límite es de 12 (R-30). Las 25 unidades suman 4,6 horas de una persona. Los tiempos son una estimación: se miden con la primera serie.

## 5. Control final

Se hace en todas las unidades, antes de la caja.

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Par de apriete de los tornillos | Como mínimo, 1,2 N·m | R-06 |
| Continuidad de tierra | Como máximo, 0,1 Ω | R-16 |
| Aislamiento | Como mínimo, 7 MΩ | R-15 |
| Consumo en marcha | Como máximo, 400 W | R-13 |
| Consumo en reposo | Como máximo, 0,5 W | R-14 |
| Respuesta al pulsar | Como máximo, 150 ms | R-21 |
| Número de serie | Grabado y apuntado con su fecha | R-35 |

## 6. Lo que ya ha fallado

5 no conformidades vistas en recepción o en montaje, que han costado 1.670,94 €. La causa que más sale es «pieza recibida fuera de tolerancia», 2 veces.

| No conformidad | Pieza | Dónde se vio | Causa | Unidades | Estado |
|---|---|---|---|---|---|
| NC-0199 | C30 | Recepción | Cambio sin avisar a compras | 50 | Cerrada |
| NC-0202 | C01 | Recepción | Proveedor cambió el material | 45 | En curso |
| NC-0204 | C26 | Montaje | Error de cálculo | 10 | Cerrada |
| NC-0205 | C28 | Recepción | Pieza recibida fuera de tolerancia | 42 | Cerrada |
| NC-0207 | C26 | Recepción | Pieza recibida fuera de tolerancia | 35 | En curso |

Todas están en [[P-224 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
