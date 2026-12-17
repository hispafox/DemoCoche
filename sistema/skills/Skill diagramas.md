---
tipo: skill
skill: diagramas
grupo: Imágenes y diagramas
---

# Skill diagramas

Dibuja lo que está escrito, y lo pone al día cuando cambia.

| | |
|---|---|
| Cuándo entra | Cuando pidan un diagrama, un esquema, un plano o un gráfico, o cuando un cambio deje alguno viejo. |
| Qué lee | Los documentos de los que salen los datos |
| Qué escribe | `Diagramas` y los SVG de `img/` |
| Quién la lleva cargada | [[Agente delineante\|delineante]] |
| En qué procesos está | [[Trabajar con imágenes]] |
| Qué viene después | Nada: aquí se acaba |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Elige el tipo de diagrama"] --> P1["2. Busca los datos"] --> P2["3. Lo dibuja"] --> P3["4. Comprueba cada número"]
```

## Cómo se pide

```
Hazme un diagrama de lo que hace el coche cuando un motor deja de contestar.
```

## Qué tiene que salir

- Una secuencia corta, con el requisito R08 y el ensayo E-12.

## Con qué probarla

Los `Diagramas` de los 47 proyectos. El más completo, [[P-301 Diagramas]].

Demos: [[Demo 45 Un diagrama desde un documento]], [[Demo 46 Un gráfico con los datos]], [[Demo 47 Planos que se quedan viejos]] y [[Demo 48 Una infografía para Dirección]].

## Si no sale bien

Si un dibujo no se ve en Obsidian, pide que lo corrija: suele ser un paréntesis o unas comillas en un rótulo.

## Lo que lee Claude

Este es el texto de `.claude/skills/diagramas/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Dibuja y pone al día los diagramas técnicos de un proyecto a partir de sus documentos, como bloques, esquemas eléctricos, estados del programa, secuencias, montaje, planos o gráficos con sus datos. Úsala cuando pidan un diagrama, un esquema, un plano o un gráfico, o cuando un cambio deje alguno viejo.

Un diagrama enseña lo que ya está escrito. Cada número y cada nombre salen de un documento.

### Qué diagrama hace falta

| Quieren ver… | Diagrama | Cómo |
|---|---|---|
| Qué partes hay y qué las une | Bloques | Mermaid, `flowchart` |
| Cómo se conecta | Esquema eléctrico | SVG |
| Cómo se comporta el programa | Estados | Mermaid, `stateDiagram-v2` |
| Quién habla con quién, y en qué orden | Secuencia | Mermaid, `sequenceDiagram` |
| De qué está hecho y en qué orden se monta | Árbol de montaje | Mermaid, `flowchart TD` |
| Dónde va cada cosa, con medidas | Plano de planta o alzado | SVG |
| Fechas | Plan | Mermaid, `gantt` |
| Cantidades | Tarta o barras | Mermaid, `pie` o `xychart-beta` |
| Una idea para quien no es técnico | Infografía | SVG, con pocas palabras |

### Pasos

1. Busca los datos con la skill `consultar` y apunta de qué documento y sección sale cada uno.
2. Dibújalo. Los de Mermaid van dentro de `<código> Diagramas.md`. Los SVG, en `img/`, con la versión en el nombre, y enlazados desde ahí.
3. Debajo, escribe una o dos frases con lo que enseña y el documento del que sale.
4. Compruébalo: cuenta las piezas y lee cada número contra el documento.

### Poner al día

Cuando cambia un documento, mira qué diagramas usan ese dato. Los de Mermaid se corrigen. De los SVG se hace uno nuevo, con la versión siguiente, y se cambia el enlace.

### Reglas

- Como mucho, una docena de cajas. Si hacen falta más, son dos diagramas.
- Los rótulos llevan el nombre que usan los documentos, con su referencia.
- Lo que está propuesto y sin aprobar se dibuja aparte, y lo dice el título.
- Los esquemas eléctricos llevan escrito que son de formación y no valen para fabricar.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
