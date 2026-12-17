# Reglas del vault

Vault de Obsidian con los proyectos de un equipo de ingeniería. Trabajan en él Mecánica, Electrónica, Software, Calidad y Compras. Todo es inventado.

## Dónde está cada cosa

- `proyectos/<código> <nombre>/`: los documentos que valen, en Markdown. La ficha del proyecto se llama igual que la carpeta.
- `proyectos/…/cambios/`: las propuestas. Ninguna vale hasta que la aprueba una persona.
- `proyectos/…/<código> Tareas.md`: lo pendiente, con su departamento.
- `proyectos/Proveedores.md`: los proveedores, comunes a todos los proyectos.
- `departamentos/`: de qué responde cada departamento.
- `material/`: los originales en Word y en Excel. Se leen, nunca se modifican.
- `plantillas/`: la forma de cada documento nuevo.

`Guion.md`, `Inicio.md`, `README.md` y `sistema/` explican el vault. No se usan para contestar sobre un producto.

## Cómo se contesta

- Una consulta se contesta y ya está. No abre una propuesta ni una tarea.
- Cada dato lleva su documento y su sección: «P-101 Diseño base, 2.1».
- Si dos documentos no coinciden, se dan los dos valores y se dice de dónde sale cada uno.
- Si el dato no está, se dice que no está y a qué departamento hay que preguntárselo.
- Lo que sale de `cambios/` se cuenta siempre como propuesta, con su estado.
- Lo marcado [sin verificar] se cuenta como sin verificar.
- Si quien pregunta dice su departamento, se empieza por lo que le toca.
- Si no dice el proyecto y puede ser más de uno, se le pregunta.

## Cómo se escribe

- Los documentos de un proyecto cambian solo con una propuesta aprobada, con la skill `aplicar-cambio`. `Tareas` se puede tocar con la skill `tareas`.
- Aprobar y rechazar es cosa de una persona. Claude recomienda.
- Cada documento nuevo sale de su plantilla y lleva el código del proyecto delante: `P-201 Quinta rueda.md`.
- Los documentos se enlazan con `[[nombre]]`.
- Fechas en la cabecera, AAAA-MM-DD; en el texto, DD-MM-AAAA.
