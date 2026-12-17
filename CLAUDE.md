# Reglas del vault

Vault de Obsidian con los proyectos de un equipo de ingeniería. Trabajan en él Mecánica, Electrónica, Software, Calidad, Compras y Fabricación. Todo es inventado.

## Dónde está cada cosa

- `proyectos/<código> <nombre>/`: los documentos que valen, en Markdown. La ficha del proyecto se llama igual que la carpeta.
- `proyectos/…/cambios/`: las propuestas. Ninguna vale hasta que la aprueba una persona.
- `proyectos/…/<código> Tareas.md`: lo pendiente, con su departamento.
- `proyectos/…/<código> Fabricación.md`: las órdenes, los pasos de montaje y el control final. Lo tienen el coche y los que están en Producción.
- `proyectos/…/<código> Estado.md`: lo hecho, lo que falta y lo siguiente.
- `proyectos/…/reuniones/`: las actas.
- `Gestión.md`, `Tareas de todos.md` y `Panel.html`: todos los proyectos juntos.

El `Estado` de cada proyecto y esas tres páginas los hace la skill `panel` con los demás documentos. No se cambian a mano, y si no coinciden con un documento, vale el documento.

Otras carpetas:

- `proveedores/`: una ficha por proveedor, con los proyectos a los que sirve.
- `familias/`: los proyectos que se parecen y qué comparten.
- `departamentos/`: de qué responde cada departamento.
- `procesos/`: cómo se hace cada cosa, paso a paso.
- `informes/`: los informes semanales.
- `material/`: los originales en Word y en Excel. Se leen, nunca se modifican.
- `plantillas/`: la forma de cada documento nuevo.

`Guion.md`, `Montarlo desde cero.md`, `Inicio.md`, `Cuadro de mando.md`, `README.md`, `demos/` y `sistema/` explican el vault. No se usan para contestar sobre un producto.

Los proyectos P-101 a P-106 y P-201 a P-240 son electrodomésticos. El P-301 es el coche de reparto, y su diseño va en tres documentos, uno por departamento. En las tablas que vienen del Excel, «Diseño mecánico» es Mecánica. Dirección decide y Ventas propone, pero no tienen agente.

Qué va en cada carpeta y cómo se llaman los ficheros está en `sistema/Estructura de carpetas.md`.

## Cómo se contesta

El detalle está en la skill `consultar`. Lo que no cambia nunca:

- Una consulta se contesta y ya está. No abre una propuesta ni una tarea.
- Cada dato lleva su documento y su sección: «P-101 Diseño base, 2.1».
- Si dos documentos no coinciden, se dan los dos valores y se dice de dónde sale cada uno.
- Si el dato no está, se dice que no está y a qué departamento hay que preguntárselo.
- Lo que sale de `cambios/` se cuenta siempre como propuesta, con su estado.
- Lo marcado [sin verificar] se cuenta como sin verificar.
- Una cuenta hecha en el momento se enseña como cuenta, con los datos de los que sale.
- Si quien pregunta dice su departamento, se contesta desde lo suyo.
- Si no dice el proyecto: para un dato se le pregunta cuál; para tareas y novedades se enseñan los que tengan algo suyo.

## Cómo se escribe

- Los documentos de un proyecto cambian solo con una propuesta aprobada, con la skill `aplicar-cambio`. `Tareas`, `Riesgos`, `Diagramas` y `Fabricación` se ponen al día con sus skills, porque recogen lo que ya está escrito en los demás.
- Aprobar, rechazar, cambiar de fase y poner en marcha una orden es cosa de una persona. Claude comprueba y recomienda.
- Un proyecto nuevo se crea con `nuevo-proyecto`, y un proveedor, una familia o un departamento, con `nueva-ficha`.
- Para traer o sacar un Word, un PDF o un Excel mandan `importar-documento` y `entregar-word`. Las skills `docx`, `pdf` y `xlsx` son la herramienta con la que se abren.
- Cada documento nuevo sale de su plantilla y lleva el código del proyecto delante: `P-301 Quinta rueda.md`.
- Los documentos se enlazan con `[[nombre]]`.
- Una imagen va siempre con su texto: qué es, de qué versión y qué se ve. Las hechas con IA se dicen, y no valen como prueba de nada.
- Fechas en la cabecera, AAAA-MM-DD; en el texto, DD-MM-AAAA.
