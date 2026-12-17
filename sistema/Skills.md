---
tipo: sistema
---

# Skills

Una skill guarda los pasos de una tarea para que salga igual la pida quien la pida. Claude lee siempre su descripción y, cuando la pregunta encaja, sigue los pasos. No hace falta acordarse del nombre: se pregunta como se habla.

Están en `.claude/skills/`, una carpeta por skill. Obsidian no enseña las carpetas que empiezan por punto, así que para verlas abre la carpeta con VS Code o con el explorador.

| Si quieres… | Skill | Escribe en el vault |
|---|---|---|
| Saber un dato, un porqué o quién lo decidió | [[#consultar]] | No |
| Ponerte al día | [[#novedades]] | No |
| Ver, apuntar o cerrar tareas | [[#tareas]] | La lista de tareas |
| Pedir un cambio | [[#proponer-cambio]] | Una propuesta nueva |
| Saber qué hacer con las propuestas | [[#revisar-propuestas]] | El apartado «Revisión» |
| Pasar a los documentos algo ya decidido | [[#aplicar-cambio]] | Los documentos, las tareas y la propuesta |
| Saber cómo va todo | [[#informe-semanal]] | Un informe en `informes/` |
| Ver qué puede salir mal | [[#riesgos]] | La lista de riesgos, con tu visto bueno |
| Pasar una reunión a limpio | [[#acta-reunion]] | Un acta, tareas y propuestas |
| Meter un Word, un PDF o un Excel | [[#importar-documento]] | El original y su Markdown |
| Sacar un Word | [[#entregar-word]] | Un fichero en `entregables/` |
| Saber qué documentación falta | [[#completar-proyecto]] | Lo que digas que se complete |
| Empezar un proyecto | [[#nuevo-proyecto]] | La carpeta entera |
| Guardar, entender o comparar imágenes | [[#imagenes]] | La imagen y su descripción |
| Ver algo dibujado | [[#diagramas]] | El diagrama |

## Cómo se encadenan

```mermaid
flowchart LR
    CO[consultar] -. quiero cambiarlo .-> PR[proponer-cambio]
    AC[acta-reunion] --> PR
    AC --> TA[tareas]
    PR --> RE[revisar-propuestas]
    RE --> AP[aplicar-cambio]
    AP --> TA
    AP --> EN[entregar-word]
    AP --> NO[novedades]
    AP --> DI[diagramas]
    IM --> IG[imagenes]
    TA --> IN[informe-semanal]
    RI[riesgos] --> IN
    NU[nuevo-proyecto] --> CP[completar-proyecto]
    IM[importar-documento] --> CO
```

Cada flecha es un paso de alguno de los [[Procesos]].

# Consultar y ponerse al día

## consultar

Dice dónde se busca cada cosa y cómo se contesta: la respuesta, de dónde sale y lo que conviene saber. Así, la misma pregunta tiene la misma respuesta, la haga quien la haga.

```
¿Qué fusible lleva el coche?
```

```
¿Por qué la velocidad máxima es de 25 km/h?
```

## novedades

Cuenta lo que ya vale, lo que está propuesto y las tareas de quien pregunta.

```
Soy de Electrónica. ¿Qué ha cambiado en el coche y qué me toca?
```

## tareas

Cuando una se cierra, mira si otra la estaba esperando.

```
¿Qué tiene pendiente Compras en el coche?
```

```
La T-02 de la tostadora ya está hecha.
```

# Cambiar algo

## proponer-cambio

Escribe la idea en la carpeta `cambios` del proyecto. Los documentos se quedan como están.

```
Quiero proponer que el coche lleve una luz de marcha atrás. Soy de Calidad.
```

## revisar-propuestas

Pregunta a los departamentos a los que les afecta, comprueba los choques y recomienda. Aquí trabajan los [[Agentes]].

```
Revisa las propuestas del coche.
```

## aplicar-cambio

Necesita una decisión con nombre. Enseña todo lo que va a cambiar antes de tocarlo, sube la versión del documento y apunta las tareas.

```
Soy Marta Ruiz, de Dirección. Apruebo la quinta rueda del coche. El cliente acepta 340 kg en vacío. Aplícala.
```

# Llevar los proyectos

## informe-semanal

Primero lo que hay que decidir, después lo que se retrasa, y lo que va bien en una línea.

```
Prepárame el informe semanal de la familia Limpieza.
```

## riesgos

Los busca en las piezas, el plan, los ensayos y las propuestas.

```
¿Qué nos puede parar el segundo prototipo del coche?
```

## acta-reunion

Separa lo que se decidió, lo que hay que hacer, lo que se pide y lo que quedó en duda.

```
Haz el acta con estas notas de la reunión del coche.
```

# Los documentos

## importar-documento

Guarda el original en `material/`, lo pasa a Markdown y comprueba que no se ha perdido nada.

```
Mete este Word en el proyecto del coche. Es de Mecánica.
```

## entregar-word

Sale con el estilo de la casa y con la versión en el nombre.

```
Sácame en Word el diseño base de la tostadora.
```

## completar-proyecto

Compara el proyecto con lo que tienen todos y dice quién puede dar lo que falta.

```
¿Está completa la documentación del coche?
```

## nuevo-proyecto

Crea la ficha, los documentos de cada departamento, el plan, las tareas y los riesgos.

```
Empezamos un proyecto nuevo: un remolque para el coche de reparto.
```

# Imágenes y diagramas

## imagenes

Guarda una captura con su descripción, contesta sobre lo que se ve y compara dos versiones.

```
Guarda esta captura en el coche. Es del chasis, versión 2, de Mecánica.
```

```
Compara las dos fotos del coche por debajo y dime qué ha cambiado.
```

## diagramas

Dibuja a partir de los documentos: bloques, esquemas, estados, secuencias, montaje, planos y gráficos. Y los pone al día cuando algo cambia.

```
Hazme un diagrama de cómo frena el coche cuando un motor deja de contestar.
```

# Cambiar una skill

Si una skill no hace lo que esperas, corrige la skill. Arreglarlo en la conversación vale para una vez.

```
Cuando uses novedades, pon las tareas lo primero. Cámbialo en la skill.
```
