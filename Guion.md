---
tipo: guion
---

# Guion

Dos sesiones, con las [[Demos]] como cantera: cada apartado dice cuáles le van. En la primera se pregunta y en la segunda se decide. Los tiempos son orientativos: si el grupo trae un caso suyo, manda el caso.

## Antes de empezar

- [ ] La carpeta `DemoCoche`, abierta en Obsidian y en Claude Code.
- [ ] En Drive, las carpetas del coche y de la tostadora, con `departamentos` y `plantillas`, y el proyecto de Claude creado. Los pasos están en [[Cómo se usa]].
- [ ] La pregunta del fusible, probada en el chat. Si Drive no lee el Markdown, la primera parte se hace con los Word de `material/`.

---

## Sesión 1 · Preguntar y enterarse

Jueves 17 de diciembre, de 15:00 a 17:30.

| Hora | Min | Qué se hace |
|---|---|---|
| 15:00 | 15 | Cómo trabaja el grupo |
| 15:15 | 20 | El vault |
| 15:35 | 35 | Preguntar un dato |
| 16:10 | 10 | Pausa |
| 16:20 | 30 | El coche cambia |
| 16:50 | 25 | Lo mismo, con una skill |
| 17:15 | 15 | Qué sirve y qué no |

### Cómo trabaja el grupo

Tres preguntas al grupo, y se apuntan las respuestas a la vista de todos:

- ¿Dónde está el documento que vale?
- ¿Cómo te enteras de que otro departamento ha cambiado algo?
- ¿Quién decide si un cambio entra?

Lo que salga se usa el resto de la tarde en lugar del ejemplo, siempre que no lleve datos reales.

### El vault

Se enseña en Obsidian, sin Claude todavía:

1. [[Inicio]], con los proyectos y las propuestas por decidir.
2. [[P-101 Diseño base]], y al lado su Word de `material/`. Es el mismo documento. En el Markdown se ven las tablas y los dos esquemas.
3. [[P-301 Diagramas]], con los planos, el esquema y las fotos del coche.
4. La vista de grafo y el [[Cuadro de mando]].

### Preguntar un dato

En el chat, con la carpeta de Drive. Cada uno, desde su cuenta.

| Pregunta | Lo que tiene que salir |
|---|---|
| ¿Cuántos vatios consume la tostadora? | 900 W con las dos caras y 450 W con una. Diseño base, 2.1 |
| ¿Qué cable de red lleva la tostadora? | Dos valores: 3 × 0,75 mm² en el diseño (8.3 y 9) y 3 × 1,5 mm² en el escandallo (1) |
| ¿A qué temperatura salta el fusible térmico? | No está decidido. El escandallo usa 216 °C de manera provisional |
| ¿Cuántas ruedas lleva el coche? | Cuatro. Hay una propuesta de poner una quinta, sin decidir |
| ¿De qué color es el coche? | Sin decidir: solo hay una propuesta, y no dice cuál |

Son las demos [[Demo 01 Un dato y su sitio]], [[Demo 02 Dos documentos que no coinciden]] y [[Demo 03 Lo que no está decidido]]. Si sobra tiempo, [[Demo 05 Por qué es así]].

La segunda y la tercera pregunta son las que dan juego: los documentos no siempre coinciden y no todo está decidido. Claude lo dice porque las reglas se lo piden.

### El coche cambia

Se empieza por las imágenes, sin explicar nada: [[Demo 45 De cuatro a cinco ruedas]]. Cuando alguien lo ve, se abre la propuesta.

Mecánica quiere poner una [[P-301 Quinta rueda|quinta rueda]]. Se reparten los departamentos y cada uno pregunta desde el suyo:

```
Soy de Electrónica. Mecánica propone una quinta rueda en el coche. ¿Qué me supone?
```

| Departamento | Lo que tiene que salir |
|---|---|
| Electrónica | Cinco motores son 2.500 W y 52,1 A. Con el control, 54,1 A, y el fusible general es de 50 A. Además, las cuatro salidas de la placa están ocupadas |
| Software | El número de motores está fijo en cuatro. El reparto pasa del 25 % al 20 %, falta una dirección en el bus y la media del patinaje se hace con cinco |
| Calidad | El coche pasa de 320 a 334 kg en vacío, y el cliente puso el límite en 330 kg. Hay que repetir la frenada, que ya iba justa, y la autonomía |
| Compras | Un motor y una rueda más. Las piezas con precio suman 4.992,30 € sin los motores, que están sin oferta, y el tope es de 6.500 € |

Para cerrar esta parte, los cuatro números en un dibujo:

![[P-301-infografia-quinta-rueda.svg]]

Es la demo [[Demo 04 Preguntar desde tu departamento]].

Mecánica solo quería que el suelo no cediera. El choque con el cliente aparece al preguntar.

### Lo mismo, con una skill

Tres personas piden lo mismo, cada una con sus palabras, y se comparan las respuestas. Es la demo [[Demo 09 La misma pregunta de tres maneras]]. Después se enseña [[Skills#novedades|novedades]] en Claude Code:

```
Soy de Software. ¿Qué hay nuevo en el coche?
```

```
¿Qué tengo pendiente? Soy de Compras.
```

La segunda pregunta usa la skill `tareas`. En ninguna de las dos se ha dicho el nombre.

Se abre el fichero de la skill y se lee la descripción. Con ella decide Claude cuándo usarla.

### Qué sirve y qué no

Cada uno dice una tarea suya que se repite. De ahí sale la skill que se hace mañana.

---

## Sesión 2 · Decidir y entregar

Viernes 18 de diciembre, de 11:00 a 14:00.

| Hora | Min | Qué se hace |
|---|---|---|
| 11:00 | 10 | Lo de ayer, con lo que haya que cambiar |
| 11:10 | 25 | Proponer un cambio |
| 11:35 | 35 | Revisar las propuestas |
| 12:10 | 15 | Pausa |
| 12:25 | 35 | Decidir y aplicar |
| 13:00 | 15 | El Word para entregar |
| 13:15 | 25 | Una skill del grupo |
| 13:40 | 20 | Llevarlo al equipo |

### Proponer un cambio

```
Quiero proponer un cambio en el coche. Soy de Calidad.
```

Cada uno propone algo, también lo que parezca una ocurrencia. Antes de proponer, se enseña un cambio terminado: [[Demo 57 Seguir un cambio con el ratón]]. La propuesta queda aparte y el documento sigue igual.

### Revisar las propuestas

En Claude Code:

```
Revisa las propuestas de la tostadora.
```

| Propuesta | Lo que tiene que salir |
|---|---|
| [[P-101 Tercera ranura]] | Choca con el cliente. La potencia sube a 1.350 W y el límite son 900 W (P-101-R13). Y en monocara, la ranura del medio se tuesta por los dos lados |
| [[P-101 Cable de red de 1,5 mm2]] | Va adelante si Electrónica lo da por bueno y cabe en el pasacables. Resuelve la diferencia entre los dos documentos |
| [[P-101 Ciclo de 300 segundos para el pan grande]] | Choca con el tope de 240 s, que está puesto por seguridad (Diseño base, 7.2) |
| [[P-101 Música y luces al terminar]] | Descartar, o preguntar qué problema resuelve |

Mientras trabajan los agentes, se explica qué es cada uno con el dibujo de [[Agentes]]. Para verlo con un solo agente, antes, [[Demo 29 Preguntar a Calidad]].

### Decidir y aplicar

El grupo decide sobre la quinta rueda. Tres salidas posibles:

- Pedir al cliente que suba el límite de masa.
- Quitar 4 kg de otro sitio.
- Dejar cuatro ruedas y reforzar el suelo.

Alguien lo firma con su nombre, o con uno inventado:

```
Soy Marta Ruiz, de Dirección. Apruebo la quinta rueda. El cliente acepta 340 kg en vacío. Aplícala.
```

Claude enseña la lista de lo que va a cambiar y espera. Después se mira en Obsidian: la versión nueva, la fila del historial, la propuesta aplicada y las tareas de cada departamento.

Para cerrar el círculo, Electrónica vuelve a preguntar qué hay de nuevo.

Si el grupo lleva muchos proyectos a la vez, aquí encajan [[Demo 39 El lunes del gestor]], [[Demo 52 Un proveedor que falla]] y el panel: [[Demo 59 El panel y la ficha]] y [[Demo 24 Poner al día el panel]].

### Los planos, al día

El cambio aprobado deja viejos los planos de planta. Es la demo [[Demo 49 Planos que se quedan viejos]].

### El Word para entregar

```
Sácame en Word el diseño mecánico del coche.
```

### Una skill del grupo

Con una de las tareas que salieron ayer:

```
Quiero crear una skill para una tarea que repito. Pregúntame lo que necesites, de una en una.
```

Se prueba en una conversación nueva, sin decir su nombre.

### Llevarlo al equipo

- **Para empezar mañana:** una carpeta en Drive, un proyecto por persona y las mismas instrucciones. Está en [[Cómo se usa]].
- **Para montarlo con lo vuestro:** los dieciocho pasos de [[Montarlo desde cero]]. Con los cinco primeros ya se trabaja.
- **Cuando haya muchas tareas:** la lista pasa a la herramienta que ya use el equipo, o a GitHub, donde queda quién pidió cada cosa y qué se hizo.
- **Cuando haya muchos documentos:** Graphify saca un mapa de lo que hay y de cómo se relaciona.
- **Más adelante:** los servidores de documentación y de encargos que se vieron el miércoles. Las reglas, las skills y los documentos de este vault valen también allí.

La última pregunta es para el grupo: ¿qué documento metéis primero?
