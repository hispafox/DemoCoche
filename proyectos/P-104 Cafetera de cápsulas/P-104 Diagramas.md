---
tipo: diagramas
proyecto: P-104
---

# P-104 Diagramas

Proyecto: [[P-104 Cafetera de cápsulas]]

## 1. Aspecto

![Foto de cafetera de cápsulas, hecha con IA](img/P-104-foto.jpg)

Imagen inventada, para hacerse una idea. No es una foto del producto.

![Despiece de cafetera de cápsulas, hecho con IA](img/P-104-despiece.jpg)

El despiece da una idea del orden de montaje. Las piezas que valen son las de [[P-104 Piezas]].

## 2. Esquema eléctrico

![Esquema eléctrico de principio](img/P-104-esquema.svg)

La corriente entra por el fusible térmico y llega a la carga a través del relé. La fuente da 12 V y 5 V al control, que lee los pulsadores y los sensores y manda sobre el relé. Responde [[Electrónica]].

## 3. Por dónde pasa el trabajo

```mermaid
flowchart LR
    B0[Depósito de agua] --> B1[Bomba] --> B2[Calentador] --> B3[Cápsula y taza]
    S[Sensores] -.-> M[Control]
    M -.-> B1
```

## 4. Montaje

```mermaid
flowchart TD
    P[Cafetera de cápsulas]
    P --> G0[Cuerpo]
    G0 --> L0["C01 Carcasa superior<br/>C02 Carcasa inferior<br/>C10 Junta tórica<br/>C11 Pie de goma"]
    P --> G1[Mecanismo]
    G1 --> L1["C06 Muelle de retorno<br/>C07 Soporte de chapa<br/>C08 Eje de acero<br/>C09 Casquillo de bronce"]
    P --> G2[Control]
    G2 --> L2["C12 Placa de control<br/>C13 Microcontrolador<br/>C25 Sensor de temperatura<br/>C26 Pulsador"]
    P --> G3[Potencia]
    G3 --> L3["C23 Cable de red<br/>C17 Fusible térmico<br/>C18 Varistor<br/>C16 Relé"]
    P --> G4[Unión y caja]
    G4 --> L4["C03 y C04 Tornillos<br/>C05 Arandela dentada<br/>C29 Etiqueta<br/>C30 Caja de cartón"]
```

Se monta en este orden: cuerpo de abajo, mecanismo, potencia, control y cuerpo de arriba. Las referencias son las de [[P-104 Piezas]].

## 5. Estados del programa

```mermaid
stateDiagram-v2
    [*] --> Comprobacion: se enchufa
    Comprobacion --> Preparado: sensores bien
    Comprobacion --> Aviso: falla un sensor
    Preparado --> EnMarcha: pulsar marcha
    EnMarcha --> Preparado: acaba o se pulsa parar
    EnMarcha --> Aviso: temperatura alta o bloqueo
    Aviso --> Preparado: se resuelve y se pulsa
    state "Comprobación" as Comprobacion
    state "En marcha" as EnMarcha
```

En «Aviso», la potencia está siempre cortada. Responde [[Software]].

## 6. Arranque, paso a paso

```mermaid
sequenceDiagram
    actor U as Usuario
    participant C as Control
    participant S as Sensores
    participant R as Relé
    U->>C: Pulsa marcha
    C->>S: ¿Temperatura?
    S-->>C: Dentro de lo normal
    C->>R: Da potencia
    loop Mientras funciona
        C->>S: ¿Temperatura?
        S-->>C: Valor
    end
    C->>R: Corta la potencia
    C-->>U: Luz y pitido
```

## 7. De qué se comprueba cada cosa

```mermaid
flowchart LR
    R[Requisitos] --> D[Diseño base] --> Z[Piezas]
    R --> E[Ensayos]
    E -- no cumple --> N[No conformidades] --> X[Cambios de piezas] --> Z
    E -- dudas --> H[Hallazgos] --> D
```

[[P-104 Requisitos]] · [[P-104 Diseño base]] · [[P-104 Piezas]] · [[P-104 Ensayos]] · [[P-104 Hallazgos]] · [[P-104 No conformidades]] · [[P-104 Cambios de piezas]]

## 8. En números

```mermaid
pie showData title En qué se va el coste de las piezas (€)
    "Cuerpo" : 9.63
    "Mecanismo" : 12.99
    "Control" : 20.26
    "Potencia" : 11.87
    "Tornillos, etiqueta y caja" : 3.00
```

Las piezas suman 57,75 € por unidad, contando la cantidad de cada una. La lista está en [[P-104 Piezas]].

```mermaid
pie showData title Cómo van los ensayos
    "Cumple" : 75
    "No cumple" : 12
```

Son 87 ensayos. El detalle, en [[P-104 Ensayos]].
