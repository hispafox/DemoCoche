---
tipo: departamento
---

# Fabricación

![Fabricación. Imagen hecha con IA](img/fabricacion.jpg)

## De qué responde

Las órdenes de fabricación, los pasos y los tiempos de montaje, y el control final de cada unidad.

## Qué mira cuando llega un cambio

- Si cambia el orden de montaje o hace falta un útil que no hay.
- Cuántos minutos suma y si el total sigue dentro del límite.
- Qué órdenes están abiertas o planificadas, y qué piezas ya compradas se quedarían sin usar.
- Qué hay que añadir al control final.

## A quién avisa

A [[Compras]] cuando faltan piezas para una orden, y a [[Calidad]] cuando una unidad no pasa el control final.

## Con qué trabaja

Con el documento de fabricación de cada producto: [[P-301 Fabricación]] es el del coche. La lista de órdenes está en [[Gestión]].

En los requisitos que vienen del Excel, el tiempo de montaje y la tornillería están a nombre de [[Compras]]. Compras los negocia y Fabricación los cumple en el taller.

## Su agente

```
Pregúntale a fabricacion si podemos montar ya el segundo prototipo del coche.
```

Cómo trabaja, en [[Agente fabricacion]].
