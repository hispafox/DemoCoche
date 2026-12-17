---
name: nueva-ficha
description: Da de alta un proveedor, una familia de productos o un departamento, con su plantilla, sus enlaces y, si es un departamento, su agente. Úsala cuando quieran añadir un proveedor, abrir una familia o crear un departamento nuevo. Para un proyecto está nuevo-proyecto.
---

# Ficha nueva

## Antes de crear nada

1. Averigua qué quieren dar de alta: un proveedor, una familia o un departamento.
2. Busca si ya existe, también sin acentos, con una palabra de menos o con una errata. Si hay uno parecido, enséñalo y pregunta si es el mismo.
3. Pregunta de una vez lo que falte. Lo que nadie sepa se queda vacío.
4. Enseña la ficha y espera el visto bueno.

## Un proveedor

1. Crea `proveedores/<nombre>.md` desde `plantillas/Ficha de proveedor.md`: qué vende, sus condiciones y de dónde salen los datos. El precio de una pieza no va aquí: va en las `Piezas` del proyecto.
2. No rellenes a qué proyectos sirve. Eso lo pone la skill `panel`, leyendo las `Piezas`.
3. Si va a servir una pieza, eso cambia un documento del proyecto: ofrece la skill `proponer-cambio`.
4. No guardes nombres, teléfonos ni correos de personas.
5. No hace falta enlazarla: sale sola en la lista de proveedores.

## Una familia

1. Propón el nombre y los proyectos que entran, con el motivo de cada uno y el documento que lo dice. Si uno es dudoso, pregúntalo.
2. Crea `familias/<nombre>.md` desde `plantillas/Ficha de familia.md`: qué comparten esos productos, un dibujo de cómo trabajan y la tabla de proyectos.
3. Un proyecto está en una sola familia. Di de cuál sale cada uno. Si alguna se queda vacía o con uno solo, pregunta antes de seguir qué se hace con ella: dejarla, cambiarle el nombre, juntarla con otra o quitarla. Si la quitan, borra su ficha y cambia los enlaces que iban a ella.
4. Con el visto bueno, cambia `familia` y el enlace en la ficha de cada proyecto, y pasa su fila de la tabla antigua a la nueva.
5. Enlázala en `Inicio`.

## Un departamento

1. Mira si otro departamento responde ya de algo de lo suyo. Si es así, pregunta quién se lo queda.
2. Crea `departamentos/<nombre>.md` desde `plantillas/Ficha de departamento.md`. Propón qué mira y a quién avisa, y di que es una propuesta tuya.
3. Crea su agente en `.claude/agents/<nombre>.md`, sin acentos ni espacios, con las mismas partes que `compras.md`: antes de contestar, qué miras, cómo contestas y reglas. Solo lee y no decide.
4. Crea `sistema/agentes/Agente <nombre>.md`, con la forma de los demás, también «Cómo se le pide» y «Qué tiene que salir».
5. Enlázalo en `Inicio` y en `sistema/Agentes.md`, y añádelo en `CLAUDE.md` a la frase que nombra los departamentos. Corrige también las cuentas que ya no valgan en esos ficheros y en `README.md`, como «nueve agentes». Si lleva skills cargadas, añádelo a la tabla de `sistema/Flujo de skills y agentes.md` y a la ficha de cada una, en `sistema/skills/`.
6. Di que el agente nuevo se puede usar en la próxima conversación.

## Al terminar

Pon al día el panel con la skill `panel` y lee sus avisos: dice si queda un proveedor sin ficha, un proyecto fuera de su familia, una familia vacía o un departamento sin agente.

## Reglas

- Si el dato sale de un documento, di de cuál.
- No borres una ficha antigua sin que te lo digan.
