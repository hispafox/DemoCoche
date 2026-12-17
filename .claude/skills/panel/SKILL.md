---
name: panel
description: Pone al día el panel con todos los proyectos, en Panel.html, la página Gestión, la de Tareas de todos y el Estado de cada proyecto, a partir de los documentos del vault. Úsala cuando pidan actualizar, refrescar o rehacer el panel o el dashboard, o ver todos los proyectos, las tareas de todos o las órdenes juntas.
---

# Panel

`Panel.html`, `Gestión.md`, `Tareas de todos.md` y el `<código> Estado.md` de cada proyecto se hacen con un programa que lee los documentos. No se escriben a mano. El mismo programa pone al día a qué proyectos sirve cada proveedor, y la fase de cada proyecto en la tabla de su familia.

## Pasos

1. Desde la carpeta del vault, ejecuta:

   ```
   python .claude/skills/panel/panel.py
   ```

   Si `python` no responde, prueba con `py` o con `python3`. No necesita instalar nada más. Usa la fecha de hoy; para ver otro día, añade `--fecha AAAA-MM-DD`.
2. Lee lo que escribe: los proyectos, las entregas, las tareas y las órdenes que ha contado, y los avisos.
3. Cuenta qué ha cambiado desde la última vez. El programa lo dice comparando con el panel anterior.
4. Si hay avisos, enséñalos: son documentos que no ha podido leer, entregas que faltan en un plan, proveedores sin ficha, proyectos fuera de su familia, familias vacías o departamentos sin agente.
5. Di que se abre con doble clic en `Panel.html`, y que si ya estaba abierto basta con recargarlo.

## Si no hay Python

Dilo. Puedes poner al día `Gestión.md` leyendo los documentos, pero el panel se queda con la fecha que tenía.

## Cambiar el panel

En la carpeta de esta skill, `panel.py` lee los documentos y hace las cuentas, `panel.js` dibuja los gráficos y `panel.css` pone los colores. Si piden un gráfico nuevo, se añade ahí y se vuelve a ejecutar.

## Reglas

- El panel enseña lo que dicen los documentos. Si un dato está mal, se corrige en su documento y se vuelve a ejecutar.
- No cambies a mano `Panel.html`, `Gestión.md`, `Tareas de todos.md` ni los `Estado`: la próxima vez se pierde.
- El panel lleva la fecha y la hora en que se hizo.
