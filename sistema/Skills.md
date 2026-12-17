---
tipo: sistema
---

# Skills

Una skill guarda los pasos de una tarea para que salga igual la pida quien la pida. Claude lee siempre su descripción y, cuando la pregunta encaja, sigue los pasos. No hace falta acordarse del nombre: se pregunta como se habla.

Hay 20. Cada una tiene su ficha, con lo que lee, lo que escribe, cómo se pide y con qué se prueba. Los ficheros de verdad están en `.claude/skills/`, una carpeta por skill, y Obsidian no enseña las carpetas que empiezan por punto.

## Preguntar y ponerse al día

| Skill | Qué hace | Qué escribe |
|---|---|---|
| [[Skill consultar\|consultar]] | Contesta un dato con su documento y su sección. | Nada |
| [[Skill estado-proyecto\|estado-proyecto]] | Cuenta cómo está un proyecto: lo hecho, lo que falta y lo siguiente. | Nada |
| [[Skill novedades\|novedades]] | Dice qué ha cambiado y qué le toca a quien pregunta. | Nada |

## Cambiar algo

| Skill | Qué hace | Qué escribe |
|---|---|---|
| [[Skill proponer-cambio\|proponer-cambio]] | Escribe una idea aparte, sin tocar el documento que vale. | Una propuesta en `cambios/` |
| [[Skill revisar-propuestas\|revisar-propuestas]] | Pregunta a los departamentos, comprueba los choques y recomienda. | El apartado «Revisión» de cada propuesta |
| [[Skill aplicar-cambio\|aplicar-cambio]] | Pasa a los documentos lo que ya ha decidido una persona. | Los documentos, su versión y su historial, las tareas y la propuesta |

## Llevar los proyectos

| Skill | Qué hace | Qué escribe |
|---|---|---|
| [[Skill tareas\|tareas]] | Enseña, apunta y cierra tareas. | La lista de tareas del proyecto |
| [[Skill riesgos\|riesgos]] | Busca qué puede salir mal y lo apunta si le dices que sí. | La lista de riesgos |
| [[Skill informe-semanal\|informe-semanal]] | Una página para decidir: lo que espera, lo que va tarde y lo que vence. | Un informe en `informes/` |
| [[Skill acta-reunion\|acta-reunion]] | Separa decisiones, tareas, cambios que se piden y dudas. | El acta, en `reuniones/` del proyecto |
| [[Skill pasar-de-fase\|pasar-de-fase]] | Comprueba si un proyecto puede pasar a la fase siguiente. | La fase, si una persona lo decide |
| [[Skill preparar-fabricacion\|preparar-fabricacion]] | Dice si se puede fabricar una tirada, y prepara su orden. | El documento de fabricación, si lo pides |
| [[Skill panel\|panel]] | Rehace el panel, Gestión, las tareas de todos y los Estados. | `Panel.html`, `Gestión`, `Tareas de todos` y los `Estado` |

## Los documentos

| Skill | Qué hace | Qué escribe |
|---|---|---|
| [[Skill importar-documento\|importar-documento]] | Guarda el original, lo pasa a Markdown y comprueba que no falta nada. | El original en `material/` y su Markdown |
| [[Skill entregar-word\|entregar-word]] | Saca un documento en Word, con el estilo de la casa. | Un Word en `entregables/` |
| [[Skill completar-proyecto\|completar-proyecto]] | Dice qué documentación falta y quién la puede dar. | Lo que digas que se complete |
| [[Skill nuevo-proyecto\|nuevo-proyecto]] | Crea la carpeta de un proyecto con todos sus documentos. | La carpeta entera |
| [[Skill nueva-ficha\|nueva-ficha]] | Da de alta un proveedor, una familia o un departamento. | La ficha, sus enlaces y, si es un departamento, su agente |

## Imágenes y diagramas

| Skill | Qué hace | Qué escribe |
|---|---|---|
| [[Skill imagenes\|imagenes]] | Guarda, describe y compara imágenes. | La imagen en `img/` y su texto en `Diagramas` |
| [[Skill diagramas\|diagramas]] | Dibuja lo que está escrito, y lo pone al día cuando cambia. | `Diagramas` y los SVG de `img/` |

## Las que vienen de fuera

`docx`, `pdf` y `xlsx` saben abrir y crear ficheros de Word, PDF y Excel. No las hemos hecho nosotros: llevan su licencia, Apache 2.0, dentro de la carpeta. [[Skill importar-documento|importar-documento]] y [[Skill entregar-word|entregar-word]] dicen cómo se trabaja aquí, y esas tres son la herramienta.

## Cómo se pasan el trabajo

Está dibujado en [[Flujo de skills y agentes]]. Los datos para probarlas, en [[Datos para probar]].

## Cambiar una skill

Si una skill no hace lo que esperas, corrige la skill. Arreglarlo en la conversación vale para una vez.

```
Cuando uses novedades, pon las tareas lo primero. Cámbialo en la skill.
```

## Una por una

### consultar

Contesta un dato con su documento y su sección. [[Skill consultar|Su ficha]].

```
¿Qué fusible general lleva el coche?
```

### estado-proyecto

Cuenta cómo está un proyecto: lo hecho, lo que falta y lo siguiente. [[Skill estado-proyecto|Su ficha]].

```
¿Cómo va el coche?
```

### novedades

Dice qué ha cambiado y qué le toca a quien pregunta. [[Skill novedades|Su ficha]].

```
Soy de Electrónica. ¿Qué ha cambiado en el coche y qué me toca?
```

### proponer-cambio

Escribe una idea aparte, sin tocar el documento que vale. [[Skill proponer-cambio|Su ficha]].

```
Quiero proponer que el coche lleve una luz de marcha atrás. Soy de Calidad.
```

### revisar-propuestas

Pregunta a los departamentos, comprueba los choques y recomienda. [[Skill revisar-propuestas|Su ficha]].

```
Revisa las propuestas de la tostadora de dos ranuras.
```

### aplicar-cambio

Pasa a los documentos lo que ya ha decidido una persona. [[Skill aplicar-cambio|Su ficha]].

```
Soy Marta Ruiz, de Dirección. Apruebo el regulador de 12 V de la cafetera de cápsulas. Aplícalo.
```

### tareas

Enseña, apunta y cierra tareas. [[Skill tareas|Su ficha]].

```
¿Qué tiene pendiente Compras en el coche?
```

### riesgos

Busca qué puede salir mal y lo apunta si le dices que sí. [[Skill riesgos|Su ficha]].

```
¿Qué nos puede parar el segundo prototipo del coche?
```

### informe-semanal

Una página para decidir: lo que espera, lo que va tarde y lo que vence. [[Skill informe-semanal|Su ficha]].

```
Prepárame el informe semanal de la familia Café y bebidas.
```

### acta-reunion

Separa decisiones, tareas, cambios que se piden y dudas. [[Skill acta-reunion|Su ficha]].

```
Haz el acta con las notas de demos/ficheros/Notas reunión de la tostadora.txt.
```

### pasar-de-fase

Comprueba si un proyecto puede pasar a la fase siguiente. [[Skill pasar-de-fase|Su ficha]].

```
¿Qué le falta al coche para pasar a Validación?
```

### preparar-fabricacion

Dice si se puede fabricar una tirada, y prepara su orden. [[Skill preparar-fabricacion|Su ficha]].

```
¿Podemos fabricar 50 cafeteras de cápsulas?
```

### panel

Rehace el panel, Gestión, las tareas de todos y los Estados. [[Skill panel|Su ficha]].

```
Pon al día el panel.
```

### importar-documento

Guarda el original, lo pasa a Markdown y comprueba que no falta nada. [[Skill importar-documento|Su ficha]].

```
Mete en el proyecto del coche el Excel demos/ficheros/Ofertas de motores del coche.xlsx. Es de Compras.
```

### entregar-word

Saca un documento en Word, con el estilo de la casa. [[Skill entregar-word|Su ficha]].

```
Sácame en Word el diseño base de la tostadora de dos ranuras.
```

### completar-proyecto

Dice qué documentación falta y quién la puede dar. [[Skill completar-proyecto|Su ficha]].

```
¿Está completa la documentación del coche?
```

### nuevo-proyecto

Crea la carpeta de un proyecto con todos sus documentos. [[Skill nuevo-proyecto|Su ficha]].

```
Empieza un proyecto con el encargo de demos/ficheros/Encargo del remolque.txt.
```

### nueva-ficha

Da de alta un proveedor, una familia o un departamento. [[Skill nueva-ficha|Su ficha]].

```
Da de alta a Motores Alcaraván como proveedor, con los datos de demos/ficheros/Ofertas de motores del coche.xlsx.
```

### imagenes

Guarda, describe y compara imágenes. [[Skill imagenes|Su ficha]].

```
Guarda en el coche la captura demos/ficheros/Captura del chasis.jpg. Es del chasis, versión 2, de Mecánica.
```

### diagramas

Dibuja lo que está escrito, y lo pone al día cuando cambia. [[Skill diagramas|Su ficha]].

```
Hazme un diagrama de lo que hace el coche cuando un motor deja de contestar.
```
