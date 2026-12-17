---
name: preparar-fabricacion
description: Comprueba si se puede fabricar una tirada de un producto y prepara su documento de fabricación, con la orden, las piezas que faltan, los pasos de montaje y el control final. Úsala cuando pregunten si podemos fabricar unas unidades, qué piezas faltan, cuánto se tarda en montar, o pidan abrir, cambiar o cerrar una orden.
---

# Preparar la fabricación

## ¿Podemos fabricar N unidades?

1. Averigua el producto y las unidades. Pregunta lo que falte.
2. En `Piezas`, multiplica «Cantidad» por las unidades y resta «En almacén». Lo que no llegue es lo que falta.
3. Calcula lo que cuesta pedirlo y cuál llega la última. Si una pieza no tiene precio o proveedor, dilo aparte y no la sumes.
4. Mira en `Plan` las entregas anteriores, en `Ensayos` las muestras que no cumplen y en `Hallazgos` lo que bloquea.
5. Mira en `cambios/` si hay una propuesta sin decidir que cambie piezas o montaje. Fabricar antes de decidirla deja piezas sin usar.
6. Calcula las horas con los minutos por unidad de `Fabricación`. Si nadie los ha medido, dilo.

Contesta en la primera frase: sí, no, o no se puede saber porque falta un dato, y cuál. Después, lo que falta, empezando por lo que más tarda. No escribas nada.

## Preparar el documento

Cuando pidan abrir una orden o preparar el documento:

1. Crea `<código> Fabricación.md` desde `plantillas/Orden de fabricación.md`, o abre el que haya.
2. El número de orden es `OF-<número del proyecto>-<orden>`: `OF-301-02`. No se reutiliza.
3. Los pasos de montaje salen del apartado «Montaje» de `Diagramas`. Cada uno lleva sus piezas y lo que se mira antes de seguir.
4. El control final sale de `Requisitos`, con su número.
5. Rellena la cabecera: con ella se hace la lista de órdenes de `Gestión`.
6. Enlázalo en la ficha y apunta las piezas que faltan como tarea de Compras.

## Estados de una orden

`Planificada`, `Sin poder empezar`, `En marcha`, `Parada` y `Terminada`. Para pasar a `En marcha` hace falta que lo diga una persona, con su nombre.

## Reglas

- Las existencias de `Piezas` no se cambian con esta skill.
- Un tiempo de montaje estimado se llama estimado.
- Si cambia un paso o una comprobación, sube `version` y añade la fila en «Historial».
