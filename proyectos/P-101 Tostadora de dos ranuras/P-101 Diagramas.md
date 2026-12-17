---
tipo: diagramas
proyecto: P-101
---

# P-101 Diagramas

Proyecto: [[P-101 Tostadora de dos ranuras]]

## 1. Aspecto

![Foto de la tostadora, hecha con IA](img/P-101-foto.jpg)

![La tostadora por dentro, hecha con IA](img/P-101-por-dentro.jpg)

![Despiece de la tostadora, hecho con IA](img/P-101-despiece.jpg)

Imágenes inventadas, para hacerse una idea. No son fotos del producto.

## 2. Esquema eléctrico

![Esquema eléctrico de principio](img/esquema.png)

Está explicado en [[P-101 Diseño base]], sección 5. Responde [[Electrónica]].

## 3. Bloques

![Diagrama de bloques](img/bloques.png)

## 4. Reparto del calor

```mermaid
flowchart LR
    R1[Lateral R1<br/>225 W] --> A[Ranura A<br/>450 W]
    R2[Central R2<br/>450 W] --> A
    R2 --> B[Ranura B<br/>450 W]
    R3[Lateral R3<br/>225 W] --> B
```

El elemento central calienta una cara de cada rebanada. En monocara solo funciona él.

## 5. Estados del programa

```mermaid
stateDiagram-v2
    [*] --> Parada
    Parada --> Tostando: bajar el carro
    Tostando --> Aviso: se cumple el tiempo
    Tostando --> Parada: cancelar
    Aviso --> Parada: tres pitidos y sube el carro
    Tostando --> Parada: se bloquea el programa
```

Sin corriente en el electroimán, el carro sube. La tostadora nunca necesita energía para apagarse.

## 6. Un ciclo, paso a paso

```mermaid
sequenceDiagram
    actor U as Usuario
    participant S1 as Interruptor S1
    participant U3 as Control U3
    participant L1 as Electroimán L1
    participant K1 as Relé K1
    U->>S1: Baja el carro
    S1->>U3: Llega tensión
    U3->>L1: Sujeta el carro
    alt Dos caras
        U3->>K1: Conecta los laterales
    else Una cara
        U3->>K1: Los deja apagados
    end
    Note over U3: Cuenta entre 60 y 240 s
    U3-->>U: Tres pitidos
    U3->>L1: Suelta
    L1->>S1: Sube el carro y corta fase y neutro
```

## 7. Las cuatro barreras contra el fuego

```mermaid
flowchart TD
    A[El tiempo se acaba] --> Z[Se corta la corriente]
    B[El programa no deja pasar de 240 s] --> Z
    C[Si el programa se bloquea,<br/>el vigilante lo reinicia y suelta el carro] --> Z
    D[Si todo falla, salta el fusible térmico F1] --> Z
```

Están en [[P-101 Diseño base]], sección 7.2.

## 8. Montaje

```mermaid
flowchart TD
    P[Tostadora de dos ranuras] --> G1[Cuerpo] --> L1["Carcasa, chasis y bandeja"]
    P --> G2[Carro] --> L2["Carro, muelle, pestillo y electroimán L1"]
    P --> G3[Calor] --> L3["Elementos R1, R2 y R3"]
    P --> G4[Potencia] --> L4["Cable X1, interruptor S1, fusible F1, varistor VR1 y relé K1"]
    P --> G5[Control] --> L5["Placa con U1, U2 y U3, mandos, zumbador y LED"]
```

Las referencias son las de [[P-101 Diseño base]], sección 9.

## 9. En números

```mermaid
pie showData title En qué se va el coste de las piezas (€)
    "Cuerpo" : 3.06
    "Mecanismo" : 4.24
    "Control" : 6.14
    "Potencia" : 4.49
    "Tornillos, etiqueta y caja" : 1.15
```

Las piezas suman 19,08 € por unidad, contando la cantidad de cada una. La lista está en [[P-101 Piezas]].

```mermaid
pie showData title Cómo van los ensayos
    "Cumple" : 28
    "No cumple" : 4
    "Pendiente" : 55
```

Son 87 ensayos. El detalle, en [[P-101 Ensayos]].
