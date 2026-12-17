---
tipo: sistema
---

# Skills

Una skill guarda los pasos de una tarea para que salga igual la pida quien la pida. Claude lee siempre su descripción y, cuando la pregunta encaja, sigue los pasos. No hace falta acordarse del nombre: se pregunta como se habla.

Están en `.claude/skills/`, una carpeta por skill. Obsidian no enseña las carpetas que empiezan por punto, así que para verlas abre la carpeta con VS Code o con el explorador.

| Si quieres… | Skill | Escribe en el vault |
|---|---|---|
| Ponerte al día | [[#novedades]] | No |
| Ver o apuntar tareas | [[#tareas]] | Solo la lista de tareas |
| Pedir un cambio | [[#proponer-cambio]] | Una propuesta nueva |
| Saber qué hacer con las propuestas | [[#revisar-propuestas]] | El apartado «Revisión» |
| Pasar a los documentos algo ya decidido | [[#aplicar-cambio]] | Sí |
| Meter un Word, un PDF o un Excel | [[#importar-documento]] | Sí |
| Sacar un Word | [[#entregar-word]] | Un fichero en `entregables/` |
| Empezar un proyecto | [[#nuevo-proyecto]] | Sí |

> [!info] Consultar no tiene skill
> Para saber un dato basta con preguntar. Las reglas de cómo se contesta están en `CLAUDE.md`.

## novedades

Cuenta lo que ya vale, lo que está propuesto y las tareas de quien pregunta.

```
Soy de Electrónica. ¿Qué ha cambiado en el coche y qué me toca?
```

## tareas

Enseña, apunta y cierra tareas. Cuando una se cierra, mira si otra la estaba esperando.

```
¿Qué tiene pendiente Compras en todos los proyectos?
```

```
La T-02 de la tostadora ya está hecha.
```

## proponer-cambio

Escribe la propuesta en la carpeta `cambios` del proyecto. Los documentos se quedan como están.

```
Quiero proponer que el coche lleve una luz de marcha atrás. Soy de Calidad.
```

## revisar-propuestas

Pregunta a los departamentos a los que les afecta, comprueba los choques y recomienda. Aquí trabajan los [[Agentes]].

```
Revisa las propuestas de la tostadora.
```

## aplicar-cambio

Necesita una decisión con nombre. Enseña todo lo que va a cambiar antes de tocarlo, sube la versión del documento y apunta las tareas.

```
Soy Marta, de Dirección. Apruebo la quinta rueda del coche. Aplícala.
```

## importar-documento

Guarda el original en `material/`, lo pasa a Markdown y comprueba que no se ha perdido nada.

```
Mete este Word en el proyecto del coche. Es de Mecánica.
```

## entregar-word

Saca el Word con el estilo de la casa y con la versión en el nombre.

```
Sácame en Word el diseño base de la tostadora.
```

## nuevo-proyecto

Crea la carpeta, la ficha, los documentos de cada departamento y las tareas.

```
Empezamos un proyecto nuevo: un remolque para el coche de reparto.
```

## Cambiar una skill

Si una skill no hace lo que esperas, corrige la skill. Arreglarlo en la conversación vale para una vez.

```
Cuando uses novedades, pon las tareas lo primero. Cámbialo en la skill.
```
