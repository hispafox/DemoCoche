---
tipo: skill
skill: imagenes
grupo: Imágenes y diagramas
---

# Skill imagenes

Guarda, describe y compara imágenes.

| | |
|---|---|
| Cuándo entra | Cuando traigan una imagen o una captura, pregunten qué se ve en ella, o quieran saber qué ha cambiado entre dos versiones. |
| Qué lee | La imagen y los documentos |
| Qué escribe | La imagen en `img/` y su texto en `Diagramas` |
| Quién la lleva cargada | [[Agente delineante\|delineante]] |
| En qué procesos está | [[Trabajar con imágenes]] |
| Qué viene después | [[Skill proponer-cambio\|proponer-cambio]] y [[Skill diagramas\|diagramas]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Mira la imagen"] --> P1["2. La guarda con su nombre"] --> P2["3. Escribe qué se ve"] --> P3["4. Busca lo que no cuadra"]
```

## Cómo se pide

```
Guarda en el coche la captura demos/ficheros/Captura del chasis.jpg. Es del chasis, versión 2, de Mecánica.
```

```
Compara las dos fotos del coche por debajo y dime qué ha cambiado.
```

## Qué tiene que salir

- Ve un quinto anclaje que no está en el diseño.
- Entre las dos fotos, una quinta rueda, que es una propuesta sin decidir.

## Con qué probarla

La captura del chasis, las dos fotos del coche por debajo y una foto por producto.

Demos: [[Demo 42 Qué se ve en una foto]], [[Demo 43 De cuatro a cinco ruedas]] y [[Demo 44 Guardar una captura de 3D]].

## Si no sale bien

Si da medidas a ojo, revisa el apartado «Contestar sobre una imagen».

## Lo que lee Claude

Este es el texto de `.claude/skills/imagenes/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Guarda, describe y compara imágenes de un proyecto, como capturas de un modelo 3D, fotos de un prototipo o planos. Úsala cuando traigan una imagen o una captura, pregunten qué se ve en ella, o quieran saber qué ha cambiado entre dos versiones.

Una captura que nadie describe solo la entiende quien la hizo. Aquí se guarda con su texto, para que se pueda buscar y preguntar por ella.

### Guardar

1. Averigua de qué proyecto es, de qué departamento y de qué versión. Pregunta lo que falte.
2. Guárdala en `proyectos/<proyecto>/img/` con este nombre: `<código>-<qué es>-v<versión>`, con la misma extensión que traía. Sin espacios ni acentos: `P-301-chasis-v2.jpg`.
3. Mírala y escribe su texto: qué es, desde dónde está vista, qué piezas se reconocen y qué medidas o rótulos se leen.
4. Ponla en `<código> Diagramas.md`, en su apartado, con el texto debajo.

### Comparar dos

1. Abre las dos y recorre lo mismo en cada una: piezas, cantidad, posición, medidas y rótulos.
2. Entrega una tabla: qué, antes, después.
3. Busca en los documentos lo que depende de cada diferencia y di si ya está recogido. Si una captura enseña algo que los documentos no dicen, es una propuesta: ofrece la skill `proponer-cambio`.

### Contestar sobre una imagen

Di lo que se ve y lo que pone en los documentos, por separado. Una medida se toma del documento o de una cota escrita. A ojo no se mide.

### Reglas

- Una imagen no demuestra un dato. Si contradice a un documento, se dicen las dos cosas.
- Las hechas con IA llevan escrito «hecha con IA». Sirven para hacerse una idea.
- La imagen de una versión anterior se queda. La nueva lleva su número.
- Nada de personas, matrículas ni marcas de otros.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
