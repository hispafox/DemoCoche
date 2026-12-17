---
name: revisar-propuestas
description: Compara las propuestas de cambio con los documentos que valen y recomienda qué hacer con cada una, para que decida una persona. Úsala cuando pidan revisar propuestas o sugerencias, o preguntar a los departamentos por un cambio.
---

# Revisar propuestas

Junta lo que opina cada departamento y deja la decisión preparada.

## Pasos

1. Reúne las propuestas con `estado: propuesta`. Si piden una, solo esa.
2. De cada una, decide a qué departamentos les afecta. Calidad entra siempre, y Fabricación, si cambia una pieza o el montaje.
3. Pregunta a esos departamentos:
   - Si puedes lanzar agentes, lanza a la vez los de `.claude/agents/`. A cada uno dale la ruta de la propuesta y la carpeta del proyecto, y nada de lo que opinan los demás.
   - Si no puedes, ponte en el sitio de cada departamento, uno detrás de otro, con su documento de `departamentos/`.
4. Comprueba tú los choques que encuentren: abre el documento y la sección que citan.
5. Mira si dos propuestas se tocan entre sí, o si gastan el mismo margen. Si es así, se deciden juntas.
6. Mira en `Tareas` si ya hay algo en marcha que conteste a lo que falta.
7. Escribe en cada propuesta el apartado `## Revisión`, con la fecha, lo que dice cada departamento y tu recomendación. Cambia el estado a `revisada`.

## Cómo se entrega

Una tabla con una fila por propuesta:

| Propuesta | Choca con | Afecta a | Recomendación |
|---|---|---|---|

La recomendación es una de estas tres:

- **Adelante:** no choca con nada, o el choque tiene arreglo y se dice cuál.
- **Falta un dato:** con ese dato se podría decidir. Di cuál y quién lo tiene.
- **Descartar:** choca con algo que no se puede mover, o no resuelve ningún problema del producto.

Al final, pregunta quién decide.

## Reglas

- Aprobar y rechazar es cosa de una persona. No pongas `aprobada` ni `rechazada` si no te lo dice alguien con su nombre.
- Un choque con un requisito del cliente o de seguridad se pone el primero.
- Si dos departamentos no están de acuerdo, se cuentan las dos opiniones.
