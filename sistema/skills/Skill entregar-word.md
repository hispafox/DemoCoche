---
tipo: skill
skill: entregar-word
grupo: Los documentos
---

# Skill entregar-word

Saca un documento en Word, con el estilo de la casa.

| | |
|---|---|
| Cuándo entra | Cuando pidan el Word de un documento, una versión para enviar o un entregable. |
| Qué lee | El documento y sus propuestas |
| Qué escribe | Un Word en `entregables/` |
| Quién la lleva cargada | Ningún agente. La usa Claude en la conversación |
| En qué procesos está | [[Entregar un documento]] |
| Qué viene después | Nada: aquí se acaba |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Mira la versión"] --> P1["2. Avisa si hay algo sin aplicar"] --> P2["3. Hace el Word"] --> P3["4. Lo comprueba"]
```

## Cómo se pide

```
Sácame en Word el diseño base de la tostadora de dos ranuras.
```

```
Sácame en Word el diseño base de la sandwichera.
```

## Qué tiene que salir

- El de la tostadora, con los dos esquemas.
- Con la sandwichera avisa: hay un cambio aprobado sin aplicar.

## Con qué probarla

La tostadora, para verlo bien. La sandwichera (P-211), para ver el aviso.

Demos: [[Demo 16 Sacar el Word]], [[Demo 61 Un cambio de principio a fin]] y [[Demo 65 Un proyecto que nace]].

## Si no sale bien

Necesita Pandoc para salir con el estilo de la casa.

## Lo que lee Claude

Este es el texto de `.claude/skills/entregar-word/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí. En la misma carpeta está también `enlaces.lua`.

> Saca en Word un documento del vault, listo para entregar. Úsala cuando pidan el Word de un documento, una versión para enviar o un entregable.

### Pasos

1. Localiza el documento y mira su `version`.
2. Busca si hay propuestas aprobadas sin aplicar que le afecten. Si las hay, avisa antes de seguir.
3. Crea `entregables/<nombre>-v<versión>.docx`. Con `pandoc`, desde la carpeta del proyecto, para que encuentre las imágenes:

   ```
   pandoc "<documento>.md" -f gfm+yaml_metadata_block+wikilinks_title_after_pipe --lua-filter="../../.claude/skills/entregar-word/enlaces.lua" -o "../../entregables/<nombre>-v<versión>.docx" --reference-doc="../../material/CLING-diseno-base.docx"
   ```

   `--reference-doc` copia el estilo de un Word de la casa. Sirve cualquier otro. Si no hay `pandoc`, crea el Word con lo que tengas.
4. El filtro `enlaces.lua` deja en texto normal los enlaces `[[así]]`. Los diagramas de Mermaid no pasan al Word: cámbialos por una imagen o dilo.
5. Abre el resultado y comprueba títulos, tablas e imágenes.

### Reglas

- El Word se hace siempre desde el Markdown. Si hay que corregir algo, se corrige en el Markdown y se vuelve a sacar.
- Un Word ya entregado no se sobrescribe: versión nueva, fichero nuevo.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
