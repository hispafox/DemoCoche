---
tipo: diagramas
proyecto: P-301
---

# P-301 Diagramas

Proyecto: [[P-301 Coche de reparto]]

Las fotos están hechas con IA, para hacerse una idea. Los planos y los esquemas llevan los datos de los documentos y la versión a la que corresponden.

## 1. Aspecto

![El coche de reparto](img/P-301-foto.jpg)

## 2. Planta

![Plano de planta, versión 1](img/P-301-plano-planta-v1.svg)

Cuatro ruedas, numeradas como en [[P-301 Diseño mecánico]], sección 2. La batería va en el centro, debajo del suelo de carga.

## 3. Alzado

![Alzado lateral, versión 1](img/P-301-plano-alzado-v1.svg)

Mide 2.600 mm de largo y 1.750 mm de alto.

## 4. Chasis

![El chasis sin carrocería](img/P-301-chasis.jpg)

![El coche visto por debajo, con cuatro ruedas](img/P-301-por-debajo-4-ruedas.jpg)

## 5. Esquema de potencia y señal

![Esquema de potencia y señal, versión 2](img/P-301-esquema-v2.svg)

La corriente sale de la batería, pasa por la parada de emergencia y el fusible general de 50 A, y la placa la reparte entre los cuatro motores. Las señales van por el bus CAN. Responde [[Electrónica]].

## 6. Placa de control

![La placa, con sus cuatro salidas ocupadas](img/P-301-plano-placa-v1.svg)

![Foto de la placa](img/P-301-placa-de-control.jpg)

## 7. Motor de rueda

![El motor de rueda en el banco](img/P-301-motor-de-rueda.jpg)

500 W, 10,4 A a 48 V. Se entrega sin conector.

## 8. Carga en cada rueda

```mermaid
flowchart TD
    T[500 kg a plena carga] --> A[Rueda 1<br/>125 kg]
    T --> B[Rueda 2<br/>125 kg]
    T --> C[Rueda 3<br/>125 kg, medidos 131]
    T --> D[Rueda 4<br/>125 kg]
```

El límite es de 140 kg por rueda (P-301-R03). El reparto igual es una cuenta: en la báscula, la rueda 3 dio 131 kg.

## 9. Estados del programa

```mermaid
stateDiagram-v2
    [*] --> Comprobacion: encender desde el cuadro
    Comprobacion --> Listo: los cuatro motores contestan
    Comprobacion --> Parado: falta alguno
    Listo --> Marcha: pisar el pedal
    Marcha --> Patinaje: una rueda gira un 15 % más
    Patinaje --> Marcha: se iguala
    Marcha --> Listo: soltar el pedal
    Marcha --> Parado: un motor no contesta
    Marcha --> Parado: se pierde la señal del pedal
    Parado --> Comprobacion: apagar y encender
    state "Comprobación" as Comprobacion
```

Sale de [[P-301 Software de control]], secciones 1, 4 y 5.

## 10. Una rueda patina

```mermaid
sequenceDiagram
    participant R as Sensores de rueda
    participant S as Software
    participant M as Motor que patina
    loop Todo el rato
        R->>S: Velocidad de las cuatro ruedas
        S->>S: Compara cada una con la media
    end
    R->>S: La rueda 3 gira un 18 % más
    S->>M: Baja la potencia, antes de 100 ms
    R->>S: Velocidades iguales
    S->>M: Vuelve a dar potencia
```

El límite del 15 % está en [[P-301 Software de control]], sección 4, y los 100 ms, en P-301-R07. El 18 % es un ejemplo.

## 11. Montaje

```mermaid
flowchart TD
    P[Coche de reparto] --> A[Chasis] --> A1["C05 Chasis<br/>C03 Anclajes<br/>C04 Amortiguadores"]
    P --> B[Ruedas y frenos] --> B1["C01 Ruedas<br/>C02 Motores<br/>C12 Discos<br/>C29 Sensores"]
    P --> C[Energía] --> C1["C14 Batería<br/>C16 Fusible<br/>C25 Cable<br/>C28 Parada"]
    P --> D[Control] --> D1["C18 Placa<br/>C19 Caja<br/>C20 Cuadro<br/>C11 Pedal"]
    P --> E[Carrocería] --> E1["C08 Cabina<br/>C07 Caja de carga<br/>C06 Suelo<br/>C09 Asiento"]
    P --> F[Luces y avisos] --> F1["C21 Faros<br/>C22 Pilotos<br/>C23 Intermitentes<br/>C24 Claxon"]
```

## 12. Ensayos

![Ensayo del suelo de carga](img/P-301-suelo-de-carga.jpg)

![Frenada en mojado, todavía pendiente](img/P-301-frenada-en-mojado.jpg)

![El coche en la rampa del almacén](img/P-301-rampa.jpg)

Los resultados están en [[P-301 Ensayos]]. Las imágenes enseñan cómo son los ensayos, no un resultado.
