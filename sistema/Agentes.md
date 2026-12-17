---
tipo: sistema
---

# Agentes

![Chat, skills y agentes: qué es cada cosa](img/chat-skills-agentes.svg)

Un agente es un especialista con su encargo. Hay nueve: seis miran los cambios desde su departamento y tres trabajan para todos. Cada uno tiene su ficha.

| Agente | De qué se encarga | Skills que lleva cargadas | Escribe |
|---|---|---|---|
| [[Agente mecanica\|mecanica]] | La masa, las medidas y si cabe. | consultar | No |
| [[Agente electronica\|electronica]] | La corriente, la tensión y las protecciones. | consultar | No |
| [[Agente software\|software]] | Los números fijos del programa y los avisos. | consultar | No |
| [[Agente calidad\|calidad]] | Los requisitos del cliente, los de seguridad y los ensayos. | consultar y riesgos | No |
| [[Agente compras\|compras]] | Las piezas, los proveedores, los plazos y el coste. | consultar | No |
| [[Agente fabricacion\|fabricacion]] | Las órdenes, el montaje y el control final. | consultar y preparar-fabricacion | No |
| [[Agente documentalista\|documentalista]] | Contestar lo que obliga a abrir muchos documentos, y decir qué falta. | consultar y completar-proyecto | No |
| [[Agente gestor\|gestor]] | El seguimiento: qué hay de nuevo, qué falta, qué va tarde y qué puede salir mal. | novedades, tareas, riesgos, informe-semanal, acta-reunion, estado-proyecto, pasar-de-fase y panel | Sí, donde dicen sus reglas |
| [[Agente delineante\|delineante]] | Planos, esquemas, diagramas e imágenes. | consultar, diagramas y imagenes | Sí, donde dicen sus reglas |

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

La skill dice **cómo** se hace una tarea. El agente es **quién** la hace: tiene un encargo, unos permisos y sus skills ya leídas. Por eso dos agentes pueden usar la misma skill, y `consultar` la usan ocho.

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
Crea el departamento de Logística y su agente, igual que los otros seis. Responde del embalaje, el almacén y el transporte.
```

## El recorrido completo

Quién llama a quién, qué escribe cada uno y dónde decide una persona: [[Flujo de skills y agentes]]. Con qué probar cada agente: [[Datos para probar]].
