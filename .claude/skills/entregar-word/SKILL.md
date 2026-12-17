---
name: entregar-word
description: Saca en Word un documento del vault, listo para entregar. Úsala cuando pidan el Word de un documento, una versión para enviar o un entregable.
---

# Entregar en Word

## Pasos

1. Localiza el documento y mira su `version`.
2. Busca si hay propuestas aprobadas sin aplicar que le afecten. Si las hay, avisa antes de seguir.
3. Crea `entregables/<nombre>-v<versión>.docx`. Con `pandoc`, desde la carpeta del documento, para que encuentre las imágenes. Si está en `cambios/` o en `reuniones/`, las rutas llevan un `../` más:

   ```
   pandoc "<documento>.md" -f gfm+yaml_metadata_block+wikilinks_title_after_pipe --lua-filter="../../.claude/skills/entregar-word/enlaces.lua" -o "../../entregables/<nombre>-v<versión>.docx" --reference-doc="../../material/CLING-diseno-base.docx"
   ```

   `--reference-doc` copia el estilo de un Word de la casa. Sirve cualquier otro que lleve al menos una tabla con cuadrícula: de ahí salen los bordes de las tablas. Si no hay `pandoc`, crea el Word con lo que tengas.
4. El filtro `enlaces.lua` deja en texto normal los enlaces `[[así]]`, copia lo incrustado de otros documentos y pone los bordes y la cabecera de las tablas. Si avisa de que no encuentra algo incrustado, corrígelo antes de entregar. Los diagramas de Mermaid no pasan al Word: cámbialos por una imagen o dilo.
5. Abre el resultado y comprueba títulos, tablas e imágenes.

## Reglas

- El Word se hace siempre desde el Markdown. Si hay que corregir algo, se corrige en el Markdown y se vuelve a sacar.
- Un Word ya entregado no se sobrescribe: versión nueva, fichero nuevo.
