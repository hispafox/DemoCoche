---
tipo: sistema
---

# Agentes

![Chat, skills y agentes: qué es cada cosa](img/chat-skills-agentes.svg)

Un agente es un especialista con su encargo. Hay ocho: cinco miran los cambios desde su departamento y tres trabajan para todos.

| Agente | De qué se encarga | Skills en las que se apoya | Escribe |
|---|---|---|---|
| `mecanica` | Lo que le toca a [[Mecánica]]: la masa y si cabe | consultar | No |
| `electronica` | Lo que le toca a [[Electrónica]]: la corriente y las protecciones | consultar | No |
| `software` | Lo que le toca a [[Software]]: los números fijos del programa | consultar | No |
| `calidad` | Lo que le toca a [[Calidad]]: los requisitos del cliente y los de seguridad | consultar y riesgos | No |
| `compras` | Lo que le toca a [[Compras]]: las piezas, los proveedores y el coste | consultar | No |
| `documentalista` | Contestar consultas que obligan a leer mucho, y mirar qué documentación falta | consultar y completar-proyecto | No |
| `gestor` | El seguimiento: novedades, tareas, riesgos, informes y actas | novedades, tareas, riesgos, informe-semanal y acta-reunion | Tareas, riesgos, informes y actas |
| `delineante` | Planos, esquemas, diagramas e imágenes | consultar, diagramas e imagenes | Diagramas e imágenes |

Ninguno decide.

## Un agente y sus skills

```mermaid
flowchart LR
    T[Pídele al gestor el informe<br/>de la familia Café y bebidas] --> G((gestor))
    G --> N[novedades]
    G --> A[tareas]
    G --> R[riesgos]
    N & A & R --> I[informe-semanal]
    I --> D[Un informe]
```

La skill dice **cómo** se hace una tarea. El agente es **quién** la hace: tiene un encargo, unos permisos y sus skills ya leídas. Por eso dos agentes pueden usar la misma skill, y `consultar` la usan siete.

## Una skill que reparte el trabajo

También pasa al revés. La skill `revisar-propuestas` llama a varios agentes:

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

Cada agente contesta sin saber lo que han dicho los demás. Si dos ven el mismo problema por separado, merece la pena mirarlo.

## Cómo se les pide

```
Pregúntale a electronica si el coche aguanta una quinta rueda.
```

```
Pídele al documentalista qué requisitos del coche no tienen ensayo.
```

```
Pídele al gestor el informe semanal de la familia Limpieza.
```

## Dónde funcionan

En Claude Code, al abrir esta carpeta. En el chat normal no hay agentes: las skills hacen el mismo recorrido, un departamento detrás de otro.

## Añadir un agente

```
Crea el departamento de Logística y su agente, igual que los otros cinco. Responde del embalaje, el almacén y el transporte.
```
