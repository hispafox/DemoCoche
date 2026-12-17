---
name: nueva-ficha
description: Da de alta un proveedor, una familia de productos o un departamento, con su plantilla, sus enlaces y, si es un departamento, su agente. Úsala cuando quieran añadir un proveedor, abrir una familia o crear un departamento nuevo. Para un proyecto está nuevo-proyecto.
---

# Ficha nueva

## Antes de crear nada

1. Averigua qué quieren dar de alta: un proveedor, una familia o un departamento.
2. Busca si ya existe, también con un nombre parecido. Si existe, enséñalo y pregunta si es el mismo.
3. Pregunta de una vez lo que falte. Lo que nadie sepa se queda vacío.
4. Enseña la ficha y espera el visto bueno.

## Un proveedor

1. Crea `proveedores/<nombre>.md` desde `plantillas/Ficha de proveedor.md`: qué vende, plazo, pedido mínimo y de dónde salen los datos.
2. No rellenes a qué proyectos sirve. Eso lo pone la skill `panel`, leyendo las `Piezas`.
3. Si va a servir una pieza, eso cambia un documento del proyecto: ofrece la skill `proponer-cambio`.
4. No guardes nombres, teléfonos ni correos de personas.

## Una familia

1. Crea `familias/<nombre>.md` desde `plantillas/Ficha de familia.md`: qué comparten esos productos, un dibujo de cómo trabajan y la tabla de proyectos.
2. Un proyecto está en una sola familia. Di de cuál sale cada uno, y si alguna se queda vacía o con uno solo, dilo antes de seguir.
3. Con el visto bueno, cambia `familia` y el enlace en la ficha de cada proyecto, y pasa su fila de la tabla antigua a la nueva.
4. Enlázala en `Inicio`.

## Un departamento

1. Mira si otro departamento responde ya de algo de lo suyo. Si es así, pregunta quién se lo queda.
2. Crea `departamentos/<nombre>.md` desde `plantillas/Ficha de departamento.md`.
3. Crea su agente en `.claude/agents/<nombre>.md`, sin acentos ni espacios, con las mismas partes que `compras.md`: antes de contestar, qué miras, cómo contestas y reglas. Solo lee y no decide.
4. Crea `sistema/agentes/Agente <nombre>.md`, con la forma de los demás.
5. Enlázalo en `Inicio`, en `sistema/Agentes.md` y en la primera línea de `CLAUDE.md`.
6. Di que el agente nuevo se puede usar en la próxima conversación.

## Al terminar

Pon al día el panel con la skill `panel` y lee sus avisos: dice si queda un proveedor sin ficha, un proyecto fuera de su familia o un departamento sin agente.

## Reglas

- Si el dato sale de un documento, di de cuál.
- No borres una ficha antigua. Si una familia se queda vacía, pregunta qué se hace con ella.
