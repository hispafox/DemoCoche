---
name: nuevo-proyecto
description: Crea en el vault un proyecto nuevo, con su ficha, sus documentos y sus tareas. Úsala cuando quieran empezar un proyecto o un producto nuevo, o meter en el vault uno que ya existe.
---

# Proyecto nuevo

## Pasos

1. Pregunta de una vez lo que falte: qué es, para quién, qué departamentos entran, cuándo se entrega y cuánto puede costar.
2. Propón el código: el siguiente libre. Los P-1xx y los P-2xx son electrodomésticos, y los P-3xx, vehículos.
3. Crea `proyectos/<código> <nombre>/`, con su ficha desde `plantillas/Proyecto.md`. Empieza en la fase Idea, salvo que digan otra cosa.
4. Si traen documentos, pásalos con la skill `importar-documento`. Si no, crea uno por departamento desde `plantillas/Documento.md`, con las secciones que le pegan y lo que se sabe hasta ahora.
5. Crea `<código> Requisitos.md`. Cada requisito lleva su número, se puede comprobar y dice de dónde sale.
6. Crea también `Ensayos`, `Piezas`, `Hallazgos`, `No conformidades` y `Cambios de piezas`, con la misma tabla que tienen en otro proyecto y sin filas.
7. Crea `<código> Plan.md`, `<código> Tareas.md` y `<código> Riesgos.md` desde sus plantillas. En las tareas va lo que ha quedado por definir.
8. Enlaza el proyecto en su familia, en `familias/`, y añade a la ficha el diagrama de quién depende de quién. Si la familia no existe, o hace falta un proveedor o un departamento que no está, créalo con la skill `nueva-ficha`.
9. Crea `<código> Diagramas.md` con la skill `diagramas`: al menos los bloques, los estados y el montaje.
10. Comprueba el resultado con la skill `completar-proyecto`.
11. Pon al día el panel con la skill `panel`.

## Reglas

- Lo que no se sabe se escribe como «a definir por» y el departamento. No se rellena.
- Enseña la ficha antes de crear el resto. Si nadie puede contestar, sigue y deja escrito lo que has supuesto.
