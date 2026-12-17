---
name: entregar-word
description: Saca en Word un documento del vault, listo para entregar. Úsala cuando pidan el Word de un documento, una versión para enviar o un entregable.
---

# Entregar en Word

## Pasos

1. Localiza el documento y mira su `version`.
2. Busca si hay propuestas aprobadas sin aplicar que le afecten. Si las hay, avisa antes de seguir.
3. Crea `entregables/<nombre>-v<versión>.docx`. Con `pandoc`, desde la carpeta del proyecto, para que encuentre las imágenes:

   ```
   pandoc "<documento>.md" -f gfm+yaml_metadata_block+wikilinks_title_after_pipe --lua-filter="../../.claude/skills/entregar-word/enlaces.lua" -o "../../entregables/<nombre>-v<versión>.docx" --reference-doc="../../material/CLING-diseno-base.docx"
   ```

   `--reference-doc` copia el estilo de un Word de la casa. Sirve cualquier otro. Si no hay `pandoc`, crea el Word con lo que tengas.
4. El filtro `enlaces.lua` deja en texto normal los enlaces `[[así]]`. Los diagramas de Mermaid no pasan al Word: cámbialos por una imagen o dilo.
5. Abre el resultado y comprueba títulos, tablas e imágenes.

## Reglas

- El Word se hace siempre desde el Markdown. Si hay que corregir algo, se corrige en el Markdown y se vuelve a sacar.
- Un Word ya entregado no se sobrescribe: versión nueva, fichero nuevo.
