---
tipo: sistema
---

# Agentes

Un agente es un especialista con su encargo. Aquí hay cinco, uno por departamento, y cada uno mira un cambio solo desde lo suyo.

| Agente | Departamento | Lo que mira primero |
|---|---|---|
| `mecanica` | [[Mecánica]] | La masa y si cabe |
| `electronica` | [[Electrónica]] | La corriente y las protecciones |
| `software` | [[Software]] | Los números fijos del programa |
| `calidad` | [[Calidad]] | Los requisitos del cliente y los de seguridad |
| `compras` | [[Compras]] | Las piezas y el coste |

Los cinco leen y opinan. Ninguno escribe en el vault ni decide.

## Cómo trabajan juntos

```mermaid
sequenceDiagram
    participant P as Tú
    participant C as Claude, con revisar-propuestas
    participant E as electronica
    participant S as software
    participant Q as calidad
    P->>C: Revisa la quinta rueda
    par A la vez y por separado
        C->>E: ¿Qué te afecta?
        C->>S: ¿Qué te afecta?
        C->>Q: ¿Qué te afecta?
    end
    E-->>C: La corriente y la placa
    S-->>C: El reparto entre ruedas
    Q-->>C: La masa y los ensayos
    C->>C: Comprueba los choques
    C-->>P: Tabla con la recomendación
    P->>C: Decido yo
```

Cada agente contesta sin saber lo que han dicho los demás. Así, si dos ven el mismo problema, es que está.

## Preguntarle a uno solo

```
Pregúntale a electronica si el coche aguanta una quinta rueda.
```

## Dónde funcionan

En Claude Code y en Cowork. En el chat normal no hay agentes: la skill `revisar-propuestas` hace el mismo recorrido, un departamento detrás de otro.

## Añadir un departamento

1. Crea su documento en `departamentos/`, con la misma forma que los demás.
2. Pídeselo a Claude:

```
Crea el agente de Logística igual que los otros cinco. Su documento es departamentos/Logística.md.
```
