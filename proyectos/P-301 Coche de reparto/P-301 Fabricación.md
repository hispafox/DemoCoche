---
tipo: fabricacion
proyecto: P-301
orden: OF-301-02
que_es: Segundo prototipo
unidades: 1
empieza: 2027-01-29
acaba: 2027-03-31
estado: Sin poder empezar
piezas_que_faltan: 6
version: 1
---

# P-301 Fabricación

Proyecto: [[P-301 Coche de reparto]] · Responde [[Fabricación]]

## 1. Órdenes

| Orden | Qué es | Unidades | Empieza | Acaba | Estado |
|---|---|---|---|---|---|
| OF-301-01 | Primer prototipo | 1 | 13-11-2026 | 04-12-2026 | Terminada |
| OF-301-02 | Segundo prototipo | 1 | 29-01-2027 | 31-03-2027 | Sin poder empezar |
| OF-301-03 | Primera serie | A definir por Compras | 30-06-2027 | 30-09-2027 | Planificada |

Las fechas son las de [[P-301 Plan]].

```mermaid
flowchart LR
    A[OF-301-01<br/>Primer prototipo<br/>terminada] --> B[OF-301-02<br/>Segundo prototipo<br/>faltan piezas] --> C[Expediente<br/>técnico] --> D[OF-301-03<br/>Primera serie]
```

## 2. ¿Se puede empezar el segundo prototipo?

| Qué tiene que estar | Cómo está | ¿Vale? |
|---|---|---|
| El modelo 3D del chasis, cerrado | Pendiente, para el 15-01-2027 | No |
| Las piezas para una unidad | Faltan 6 referencias de 32 | No |
| Los motores, con proveedor | Sin oferta. Se esperan para el 22-12-2026 | No |
| Las propuestas que cambian el montaje, decididas | La [[P-301 Quinta rueda\|quinta rueda]] y la [[P-301 Batería de 120 Ah\|batería de 120 Ah]] están sin decidir | No |
| Ningún hallazgo que bloquee | Uno sin cerrar, H-05: los motores no tienen precio | No |

## 3. Piezas que faltan

Cuenta a 17-12-2026, para una unidad. Las que tienen precio suman 1.322,40 €; faltan por sumar los cuatro motores.

| Pieza | Hacen falta | En almacén | Faltan | Proveedor | Plazo (días) | Crítica |
|---|---|---|---|---|---|---|
| C01 Rueda de 400 mm con neumático | 4 | 0 | 4 | [[Ruedas Guadalhorce]] | 20 | Sí |
| C02 Motor de rueda de 500 W | 4 | 0 | 4 | Sin proveedor | Sin plazo | Sí |
| C03 Anclaje de rueda | 4 | 2 | 2 | [[Mecanizados Albariza]] | 15 | Sí |
| C07 Caja de carga con puerta | 1 | 0 | 1 | [[Chapas del Guadalmedina]] | 25 | No |
| C08 Cabina | 1 | 0 | 1 | [[Plásticos Noreste]] | 35 | No |
| C27 Conector de potencia | 6 | 0 | 6 | [[Conectores Brisamar]] | 30 | Sí |

Si se aprueba la quinta rueda, hacen falta también un motor, una rueda y un anclaje más. Los datos son los de [[P-301 Piezas]].

## 4. Pasos de montaje

```mermaid
flowchart LR
    A[1 · Chasis] --> B[2 · Ruedas<br/>y frenos] --> C[3 · Energía] --> D[4 · Control] --> E[5 · Carrocería] --> F[6 · Luces<br/>y avisos] --> G[Control<br/>final]
```

| Paso | Qué se hace | Piezas | Horas | Qué se mira antes de seguir |
|---|---|---|---|---|
| 1 | Chasis, con los anclajes y los amortiguadores | C05, C03, C04 | Sin medir | Los cuatro anclajes, a la misma altura |
| 2 | Ruedas con su motor, frenos y sensores | C01, C02, C12, C13, C29 | Sin medir | Cada rueda gira libre y el freno la para |
| 3 | Batería, fusible, cable de potencia y parada de emergencia | C14, C16, C17, C25, C27, C28 | Sin medir | La parada de emergencia corta la batería |
| 4 | Placa en su caja, cuadro y pedal | C18, C19, C20, C11, C26 | Sin medir | Los cuatro motores contestan |
| 5 | Suelo, cabina, caja de carga, asiento, volante y espejos | C06, C08, C07, C09, C10, C30 | Sin medir | La puerta de la caja cierra |
| 6 | Luces y claxon | C21, C22, C23, C24 | Sin medir | Todas encienden desde el cuadro |

En el primer prototipo no se apuntaron las horas. Se miden en el segundo: es la tarea T-08.

## 5. Control final

| Qué se comprueba | Tiene que dar | Requisito |
|---|---|---|
| Masa en vacío | 330 kg como máximo | P-301-R01 |
| Corriente a plena potencia | 50 A como máximo | P-301-R04 |
| Velocidad en llano | 25 km/h como máximo | P-301-R06 |
| Frenada desde 25 km/h, a plena carga | Menos de 6 m | P-301-R09 |
| Un motor deja de contestar | El coche se para | P-301-R08 |

El primer prototipo los pasó todos. Los resultados están en [[P-301 Ensayos]].

## 6. Lo que ya ha fallado

| No conformidad | Pieza | Causa | Unidades | Estado |
|---|---|---|---|---|
| NC-01 | C03 | Plano con una cota antigua | 4 | Cerrada |
| NC-02 | C18 | Documento con dos versiones | 1 | Cerrada |
| NC-03 | C12 | Cambio sin avisar a compras | 2 | Abierta |

Son las que se vieron en recepción o en montaje. Todas están en [[P-301 No conformidades]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 17-12-2026 | Documento de partida | |
