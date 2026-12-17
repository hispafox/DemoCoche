---
name: importar-documento
description: Pasa a Markdown un documento de Word, PDF o Excel y lo coloca en su proyecto, guardando el original. Úsala cuando traigan un documento nuevo, quieran meterlo en el vault o pidan convertirlo a Markdown.
---

# Importar un documento

## Pasos

1. Copia el original a `material/`, con su nombre. No se modifica nunca.
2. Averigua de qué proyecto es y de qué departamento. Si no está claro, pregunta.
3. Conviértelo:
   - Word: con `pandoc`, si está instalado: `pandoc "<original>" -t gfm --wrap=none --extract-media="<carpeta>" -o "<salida>.md"`.
   - PDF y otros formatos: con `markitdown`, si está instalado.
   - Excel: una tabla por hoja, en un documento por hoja. Si una hoja mezcla proyectos, un documento por proyecto.
   - Si no hay ninguna herramienta, lee el original y escribe el Markdown tú.
4. Las imágenes se tratan con la skill `imagenes`: van a la carpeta `img`, con su nombre y su descripción, y se enlazan en su sitio.
5. Ponle la cabecera de `plantillas/Documento.md`, con `original: material/<fichero>`, `version: 1` y la tabla «Historial» al final. Cambia `tipo` por lo que sea el documento: diseño, ofertas, hoja de datos…
6. Enlázalo en la ficha del proyecto.
7. Si nombra a un proveedor que no tiene ficha, dilo y ofrece la skill `nueva-ficha`.

## Comprueba la conversión

- Que están todas las secciones, todas las tablas y todas las imágenes. Cuéntalas en los dos.
- En un Excel, que cada hoja tiene las mismas filas.
- Tres datos al azar, iguales que en el original.

Di el resultado con números: «12 secciones de 12, 15 tablas de 15».

## Reglas

- El contenido no se corrige ni se resume. Si ves un error, dilo aparte.
- Si algo no se ha podido pasar, dilo y di dónde está.
