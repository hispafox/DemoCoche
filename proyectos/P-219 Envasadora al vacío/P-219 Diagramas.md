---
tipo: diagramas
proyecto: P-219
---

# P-219 Diagramas

Proyecto: [[P-219 Envasadora al vacío]]

## 1. Aspecto

![Foto de envasadora al vacío, hecha con IA](img/P-219-foto.jpg)

Imagen inventada, para hacerse una idea. No es una foto del producto.

![Despiece de envasadora al vacío, hecho con IA](img/P-219-despiece.jpg)

El despiece da una idea del orden de montaje. Las piezas que valen son las de [[P-219 Piezas]].

## 2. Esquema eléctrico

![Esquema eléctrico de principio](img/P-219-esquema.svg)

La corriente entra por el fusible térmico y llega a la carga a través del relé. La fuente da 12 V y 5 V al control, que lee los pulsadores y los sensores y manda sobre el relé. Responde [[Electrónica]].

## 3. Por dónde pasa el trabajo

```mermaid
flowchart LR
    B0[Bomba de vacío] --> B1[Sensor de presión] --> B2[Banda de sellado] --> B3[Bolsa]
    S[Sensores] -.-> M[Control]
    M -.-> B1
```

## 4. Montaje

```mermaid
flowchart TD
    P[Envasadora al vacío]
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

Se monta en este orden: cuerpo de abajo, mecanismo, potencia, control y cuerpo de arriba. Las referencias son las de [[P-219 Piezas]].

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

[[P-219 Requisitos]] · [[P-219 Diseño base]] · [[P-219 Piezas]] · [[P-219 Ensayos]] · [[P-219 Hallazgos]] · [[P-219 No conformidades]] · [[P-219 Cambios de piezas]]

## 8. En números

```mermaid
pie showData title En qué se va el coste de las piezas (€)
    "Cuerpo" : 5.09
    "Mecanismo" : 7.39
    "Control" : 9.49
    "Potencia" : 7.07
    "Tornillos, etiqueta y caja" : 1.88
```

Las piezas suman 30,92 € por unidad, contando la cantidad de cada una. La lista está en [[P-219 Piezas]].

```mermaid
pie showData title Cómo van los ensayos
    "Cumple" : 16
    "No cumple" : 2
    "Pendiente" : 58
```

Son 76 ensayos. El detalle, en [[P-219 Ensayos]].
