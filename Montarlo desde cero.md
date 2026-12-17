---
tipo: guion
---

# Montarlo desde cero

De una carpeta vacía a un vault como este, en dieciocho pasos. Casi todo lo escribe Claude: tú pegas la petición, miras lo que sale y sigues. Se puede hacer con la tostadora o con un producto tuyo.

| Pasos | Lo que tienes al acabar |
|---|---|
| 1 a 5 | Los documentos en Markdown y Claude contestando con ellos. **Con esto ya se trabaja** |
| 6 a 9 | Los cambios propuestos, revisados por departamentos y aplicados |
| 10 a 12 | Más proyectos, con su plan, sus fases, su estado y su fabricación |
| 13 a 15 | Imágenes, diagramas, reuniones, entregas en Word y el panel |
| 16 a 18 | La portada, la documentación y el equipo dentro |

> [!tip] Si algo no te sale
> Todo está hecho en este vault. Abre el fichero que se llama igual y compáralo, o cópialo y sigue con el paso siguiente.

# Lo mínimo

## Paso 1 · La carpeta

Necesitas Claude Code, Obsidian, que es gratuito, y Pandoc, que es el que convierte los Word:

Con Windows, se instalan así. También se pueden descargar de sus páginas.

```powershell
winget install --source winget --exact --id Obsidian.Obsidian
```

```powershell
winget install --source winget --exact --id JohnMacFarlane.Pandoc
```

1. Crea una carpeta vacía, por ejemplo `MiVault`.
2. Dentro, crea otra que se llame `material` y copia en ella `CLING-diseno-base.docx` y `CLING-escandallo.docx`, que están en el `material` de este vault. Si usas un producto tuyo, pon ahí sus documentos.
3. En Obsidian, «Abrir carpeta como bóveda» y elige `MiVault`.
4. Abre la misma carpeta en Claude Code. En la aplicación de Claude es la pestaña «Code», y te deja elegir la carpeta.

Cuando un paso diga «conversación nueva», empieza otra en la misma carpeta. Claude lee las reglas, las skills y los agentes al empezar.

**Comprueba:** ves `material` en Obsidian y en Claude Code.

## Paso 2 · Las reglas

`CLAUDE.md` es lo primero que lee Claude en cada conversación. Pide esto:

```
Esta carpeta es el vault de Obsidian de un equipo de ingeniería. Crea las carpetas proyectos y plantillas, y un CLAUDE.md de una página con estas reglas:

- Los documentos que valen están en proyectos, en Markdown. Hay una carpeta por proyecto, con su código y su nombre. La ficha del proyecto se llama igual que la carpeta, y los demás documentos llevan el código delante.
- Dentro de cada proyecto, las imágenes van en img y las propuestas de cambio en cambios. Esas carpetas se crean cuando hagan falta.
- Los originales están en material. Se leen y no se modifican nunca.
- Cada dato se contesta con su documento y su sección.
- Si dos documentos no coinciden, se dan los dos valores y de dónde sale cada uno.
- Si el dato no está, se dice que no está. No se rellena con lo que suele ser normal.
- Una consulta se contesta y ya está. No cambia nada.
- Un cambio se escribe aparte, en cambios. El documento solo se toca cuando una persona lo aprueba con su nombre.
- Los documentos se enlazan con [[nombre]].

No añadas nada que no te haya dicho.
```

**Comprueba:** abre `CLAUDE.md` y léelo entero. Si sobra algo, bórralo: cada línea de más se lee en todas las conversaciones.

## Paso 3 · Las plantillas

Antes de traer documentos se decide qué forma tienen. Así salen iguales los de todos.

```
Crea tres plantillas en la carpeta plantillas, con sus propiedades de Obsidian en la cabecera:

- Proyecto. Propiedades: tipo, proyecto, fase, inicio, entrega y coste_objetivo. Texto: qué es, sus documentos y quién depende de quién.
- Documento. Propiedades: tipo, proyecto, departamento, version y original. La primera versión es la 1. Al final, los puntos abiertos y una tabla «Historial» con versión, fecha, qué cambia y propuesta.
- Propuesta de cambio. Propiedades: tipo, proyecto, propone, fecha, estado, decide y fecha_decision. Texto: qué proponemos, por qué, lo que ya hemos mirado, lo que no hemos mirado, Revisión y Decisión. El fichero se llama como el cambio, con el código del proyecto delante. El estado es uno de estos: propuesta, revisada, aprobada, rechazada o aplicada.

Déjalas vacías, sin ejemplos.
```

**Comprueba:** en Obsidian, cada plantilla enseña sus propiedades arriba.

## Paso 4 · El primer documento

```
Crea el proyecto P-101 Tostadora de dos ranuras. Pasa a Markdown los dos Word de material con la plantilla Documento: P-101 Diseño base y P-101 Escandallo. El Word del diseño lleva el escandallo repetido al final; déjalo solo en su documento. Guarda los dos dibujos en img, ponlos en su sitio con un solo pie y enlaza todo desde la ficha, con la fase en Diseño. Los dos documentos empiezan en la versión 1.

Si el Word ya trae un apartado de la plantilla, no lo repitas. Las propiedades que no sepas se quedan vacías. No corrijas ni resumas nada. Al terminar, cuenta los apartados, las tablas y las imágenes en los dos lados y dime si coinciden.
```

**Comprueba:**

- Sin contar la tabla «Historial», que la pone la plantilla, el diseño tiene once apartados, las fuentes y ocho tablas. El diagrama de bloques y el esquema se ven en Obsidian.
- El escandallo tiene cuatro apartados y dos tablas.
- Si Claude cuenta diez tablas en el Word del diseño, es por las dos del escandallo repetido.
- Elige tres datos, por ejemplo una potencia, un precio y una norma, y búscalos en el Word. Este paso no te lo saltes: todo lo que viene después se apoya en él.

## Paso 5 · Las primeras preguntas

En una conversación nueva, de una en una:

| Pregunta | Lo que tiene que salir |
|---|---|
| ¿Cuántos vatios consume la tostadora? | 900 W, con su sección |
| ¿Qué cable de red lleva la tostadora? | Dos valores: 3 × 0,75 mm² en el diseño y 3 × 1,5 mm² en el escandallo, que es el que tiene precio |
| ¿De qué color es? | Que no está en los documentos |

**Comprueba:** las tres llevan su sitio y ninguna ha cambiado un fichero. Si alguna falla, dile a Claude qué esperabas y pídele que corrija la regla en `CLAUDE.md`. Vuelve a preguntar en otra conversación.

Si hoy solo llegas hasta aquí, ya puedes pasar los documentos de un proyecto tuyo y usarlo.

# El sistema

## Paso 6 · La primera skill

Las reglas dicen qué no cambia nunca. Una skill guarda los pasos de una tarea.

```
Crea la skill consultar en .claude/skills. Se usa cuando alguien pregunta un dato, un porqué o quién decidió algo.

Pasos: averiguar de qué proyecto hablan, buscar en sus documentos, mirar si hay una propuesta en cambios que lo toque y comparar si el dato sale en dos sitios.

Respuesta: primero el dato; después, el documento y la sección; y al final lo que convenga saber, solo si lo hay. Una cuenta hecha en el momento se enseña como cuenta. No escribe en el vault.
```

**Comprueba:** abre una conversación nueva y pregunta «¿A qué temperatura salta el fusible térmico?», sin nombrar la skill. Tiene que usarla y decir que está sin decidir: los 216 °C solo salen en el escandallo, y son provisionales. Si no la usa, pide: «No has usado la skill consultar. Cambia su descripción para que entre con preguntas como esta».

## Paso 7 · Los cambios

Son tres skills, porque son tres momentos y casi nunca los hace la misma persona.

```
Crea tres skills para los cambios:

- proponer-cambio: pregunta lo que falte, escribe la propuesta con su plantilla en la carpeta cambios del proyecto y no toca ningún documento.
- revisar-propuestas: compara cada propuesta con los documentos, dice con qué choca y qué habría que volver a mirar, y recomienda adelante, falta un dato o descartar. Lo escribe en la propuesta, en el apartado Revisión, y la deja en revisada. No decide.
- aplicar-cambio: necesita que una persona lo apruebe con su nombre. Enseña la lista de lo que va a cambiar, con el valor de antes y el de después, y espera el visto bueno. Después cambia solo eso, sube la versión, añade la fila del historial con el enlace a la propuesta y marca la propuesta como aplicada. Antes de enseñar la lista, busca el valor antiguo en los demás documentos del proyecto e incluye los sitios donde quede mal. Si se rechaza, escribe el motivo en Decisión.
```

Pruébalas seguidas, en una conversación nueva:

```
Quiero proponer que la tostadora lleve el cable de red de 3 × 1,5 mm², para que coincida con el del escandallo. Soy de Compras.
```

```
Revisa las propuestas de la tostadora.
```

```
Soy Marta Ruiz, de Dirección. Apruebo el cable de 1,5 mm². Aplícalo.
```

**Comprueba:**

- Después de proponer, el diseño sigue igual.
- Antes de aplicar, Claude enseña la lista y espera.
- Al final, el diseño está en la versión 2, con su fila en el historial, y la propuesta dice «aplicada».
- En la lista está también el escandallo, que compara su cable con los 0,75 mm² del diseño. Si no sale, dile que lo añada antes de dar el visto bueno.

## Paso 8 · Las tareas y las novedades

```
Crea la plantilla Tareas, con las propiedades tipo y proyecto y una tabla: número, qué hay que hacer, quién, de dónde sale, estado y hecha el. Cada proyecto tiene la suya, en el documento <código> Tareas. De dónde sale es un documento o una propuesta. Los estados son Pendiente, En curso, Hecha y «Espera a», con el número de la otra tarea. Después crea dos skills:

- tareas: enseña, apunta y cierra tareas de un proyecto. Cuando se cierra una, mira si otra la estaba esperando.
- novedades: cuenta qué ha cambiado en un proyecto. Primero lo que ya vale, después lo propuesto y al final las tareas de quien pregunta. Si dice su departamento, lo cuenta desde ahí. No escribe nada.

Cambia aplicar-cambio para que apunte como tarea lo que la propuesta dejó sin mirar y lo que haya que volver a comprobar.
```

En una conversación nueva:

```
Apunta una tarea para Electrónica en la tostadora: comprobar que el cable de 1,5 mm² cabe en el pasacables.
```

```
Soy de Electrónica. ¿Qué hay nuevo en la tostadora y qué me toca?
```

**Comprueba:** cuenta el cambio del cable como algo que ya vale, con su versión, y termina con la tarea del pasacables.

## Paso 9 · Los departamentos y sus agentes

Cada departamento es un documento, y cada agente trabaja con el suyo.

```
Crea la carpeta departamentos, con un documento por departamento. Cada uno dice de qué responde, qué mira cuando llega un cambio y a quién avisa.

- Mecánica: carcasas, medidas, masas y montaje de las piezas.
- Electrónica: alimentación, corrientes, protecciones y placas.
- Software: el programa, los tiempos y los avisos.
- Calidad: requisitos, ensayos, normas y seguridad.
- Compras: piezas, proveedores, precios y plazos.

Después crea un agente por departamento en .claude/agents. Todos tienen cargada la skill consultar, leen su documento de departamentos, hablan solo de lo suyo y contestan: me afecta o no, qué cambia con su cuenta, con qué choca, qué falta por saber y su opinión. Solo leen y no deciden. Si les falta un dato, lo dicen en su respuesta en lugar de preguntar.

Cambia revisar-propuestas para que mire qué documentos y qué datos toca el cambio, y pregunte a la vez a los agentes de esos departamentos. Calidad entra siempre.
```

En una conversación nueva:

```
Quiero proponer una tercera ranura en la tostadora. Soy de Mecánica.
```

```
Revísala.
```

**Comprueba:** trabajan varios agentes a la vez, y Electrónica avisa de la potencia: si dos ranuras son 900 W, tres son 1.350. Ese número no está en ningún documento, así que tiene que decir que es una cuenta suya y de dónde sale.

# Que crezca

## Paso 10 · Más proyectos

Un proyecto que empieza de cero:

```
Crea la skill nuevo-proyecto. Pregunta de una vez lo que falte, propone el código, crea la ficha y un documento por departamento desde las plantillas, y apunta como tarea lo que quede por definir. Lo que no se sabe se escribe «a definir por» y el departamento.
```

```
Empieza un proyecto: un coche eléctrico de reparto. Cuatro ruedas con un motor de 500 W en cada una, batería de 48 V y 25 km/h como máximo. El cliente pide que no pase de 330 kg en vacío y que cueste menos de 6.500 €. Entran los cinco departamentos.
```

Los que ya tienes en un Excel se pasan todos a la vez. Copia `CLING-cartera-40-productos.xlsx` en `material` y pide:

```
En material hay un Excel con 40 productos. Crea un proyecto por producto, con su ficha y un documento por hoja: requisitos, ensayos, piezas, hallazgos, cambios de piezas y no conformidades. La hoja Entregas es el plan: guárdala como <código> Plan, con entrega, fecha, responsable y estado. Donde el Excel dice «Diseño mecánico», pon Mecánica.

Añade en la carpeta proveedores una ficha por proveedor, enlazada con los proyectos a los que sirve. Si alguno no sirve a ninguno, dilo.

Hazlo con un programa, no a mano. Al terminar, compara las filas de cada hoja con las de los documentos.
```

**Comprueba:** hay 40 carpetas nuevas, cada una con su `Plan`, y las filas coinciden hoja por hoja.

Los proveedores y los departamentos que lleguen después se dan de alta con otra skill:

```
Crea la skill nueva-ficha. Da de alta un proveedor o un departamento con su plantilla. Antes mira si ya existe, también con un nombre parecido, y enseña la ficha antes de guardarla. Si es un proveedor, no guarda datos de personas. Si es un departamento, crea también su agente, con la misma forma que los demás.
```

Para probarla, pide el alta de un proveedor que ya tengas, escrito de otra manera. Tiene que encontrarlo.

## Paso 11 · La gestión: plan, fases y estado

Hasta aquí hay documentos y tareas. Falta saber en qué punto está cada proyecto.

```
Crea la plantilla Plan, con una tabla de entregas: entrega, fecha, responsable y estado. Las entregas son: requisitos aprobados, revisión de diseño, planos para prototipo, prototipo montado, informe de ensayos, expediente técnico y primera serie. El estado es Pendiente, Entregado o Retrasado.

Haz el plan de la tostadora con fechas inventadas. Las dos primeras entregas, hechas el mes pasado, y las demás, de hoy en adelante. Reparte los responsables entre los departamentos.
```

```
Crea dos skills:

- pasar-de-fase: las fases son Idea, Diseño, Prototipo, Validación y Producción, y están en la propiedad fase de la ficha. Para Diseño hacen falta los requisitos aprobados; para Prototipo, la revisión y los planos; para Validación, el prototipo montado, y para Producción, los ensayos y el expediente. Comprueba qué falta en el plan y lo dice. Solo cambia la fase si lo decide una persona con su nombre.
- estado-proyecto: cuenta en menos de quince líneas lo hecho, lo que falta, lo que hay que decidir y lo siguiente que toca, con su departamento y su fecha.
```

En una conversación nueva:

```
¿Cómo va la tostadora? ¿Puede pasar a Prototipo?
```

**Comprueba:** dice que no puede, porque faltan los planos, y no cambia la ficha.

## Paso 12 · La fabricación

```
Añade el departamento de Fabricación, con su documento y su agente, igual que los demás. Responde de las órdenes, los pasos y los tiempos de montaje, y el control final.

Crea la skill preparar-fabricacion. Cuando pregunten si se pueden fabricar unas unidades, multiplica las piezas, resta lo que hay en el almacén, según el documento de piezas del proyecto, y contesta en la primera frase: sí, no, o no se puede saber porque falta un dato. Después, lo que falta, lo que cuesta y lo que más tarda, si esos datos están. Cuando pidan abrir una orden, hace el documento <código> Fabricación: la orden, las piezas que faltan, los pasos de montaje y el control final. Un tiempo que nadie ha medido se llama estimado.
```

```
¿Podemos fabricar 25 tostadoras?
```

**Comprueba:** contesta que no se puede saber. El escandallo trae precios, pero no dice cuántas piezas hay en el almacén ni cuánto tardan. Si Claude se inventa las existencias, la skill está mal.

## Paso 13 · Las imágenes y los diagramas

```
Crea dos skills:

- imagenes: guarda una imagen en la carpeta img del proyecto, con un nombre que se entienda, y la describe al lado. Dice qué es, de qué versión y qué se ve. También compara dos imágenes. Si está hecha con IA, lo dice.
- diagramas: dibuja con Mermaid los bloques, los estados y el montaje de un proyecto, y hace en SVG los planos y los esquemas. Las medidas y el orden de montaje se dibujan solo si están escritos; si no, dice qué falta. Todos los datos salen de los documentos, y debajo de cada dibujo va el documento y la versión.

Después haz los diagramas de la tostadora.
```

**Comprueba:** los diagramas se ven en Obsidian, y los números coinciden con el diseño. El de la tostadora no trae medidas de la carcasa, así que Claude tiene que decirlo.

Claude dibuja, pero no hace fotos. Las de este vault salieron de un modelo de imágenes de pago, más o menos a céntimo y medio de dólar cada una. Son opcionales.

## Paso 14 · Reuniones, entregas y seguimiento

Cada línea es una skill. Haz solo las que vayas a usar esta semana:

| Skill | Qué le pides |
|---|---|
| `acta-reunion` | Convertir unas notas en decisiones, tareas, cambios que se piden y dudas. El acta va en `reuniones`, dentro del proyecto, y las tareas, a su lista cuando la das por buena |
| `importar-documento` | Lo mismo del paso 4, para cualquier Word, PDF o Excel que llegue |
| `entregar-word` | Sacar un documento en Word, con sus tablas y sus imágenes, en la carpeta `entregables` |
| `riesgos` | Buscar en el plan, las piezas y los ensayos qué puede salir mal, y apuntarlo en `<código> Riesgos` con su probabilidad y su impacto, si le dices que sí |
| `informe-semanal` | Lo que hay que decidir, lo que se retrasa y, en una línea, lo que va bien |
| `completar-proyecto` | Decir qué documentación le falta a un proyecto |

La petición es siempre igual. Por ejemplo:

```
Crea la skill entregar-word. Saca en Word un documento del vault con pandoc, con sus tablas y sus imágenes, y lo deja en entregables con el código, el nombre y la versión. Los enlaces entre documentos salen como texto normal. Al terminar, comprueba que están todos los apartados.
```

Para probar las actas hay notas en sucio en `demos/ficheros`. Para la tostadora está la de su reunión: hay una sola decisión, y la idea del pan grande queda en duda. En la de la visita al cliente del coche nadie decide nada, aunque lo parezca.

Cuando tengas varias de seguimiento, júntalas en un agente:

```
Crea el agente gestor. Tiene cargadas novedades, tareas, estado-proyecto y pasar-de-fase, y también acta-reunion, riesgos e informe-semanal si existen. Lleva el seguimiento y no toma decisiones.
```

## Paso 15 · El panel

```
Crea la skill panel. Lleva un programa en Python, sin instalar nada, que lee las fichas, los planes, las tareas y las propuestas de todos los proyectos y hace un Panel.html que se abre con doble clic. Tiene que llevar:

- arriba, las cuentas: proyectos, entregas con la fecha pasada, tareas sin hacer y propuestas por decidir;
- gráficos: proyectos por fase, tareas por departamento y entregas que vienen;
- una lista de proyectos con lo hecho, lo que falta y lo siguiente;
- filtros por fase y por departamento, que cambien todo a la vez.

Una entrega va tarde si su fecha ha pasado y no está Entregada, aunque nadie la haya marcado. Si a un proyecto le falta el plan o la lista de tareas, se dice: no cuenta como hecho.

Todo en un solo fichero, sin cargar nada de internet, y con la fecha en que se hizo. Las cuentas se guardan también dentro de Panel.html, para poder comparar. Cuando pida actualizar el panel, se ejecuta el programa y me dices qué ha cambiado desde la vez anterior.
```

```
Pon al día el panel.
```

**Comprueba:** cierra una tarea, vuelve a pedirlo y recarga la página. La cuenta baja en uno. Elige también una cuenta y hazla a mano: si no coincide, el programa lee mal alguna tabla. Con los 40 productos del Excel, las entregas con la fecha pasada no pueden ser cero: a 17-12-2026 son 28, sin contar la tostadora.

Con un proyecto solo, el panel funciona y enseña poco. Luce cuando has hecho el paso 10.

El de este vault está en `.claude/skills/panel`. Si tus documentos tienen las mismas tablas, puedes copiar la carpeta entera.

# Que lo use el equipo

## Paso 16 · La portada y las listas

```
Crea Inicio.md, la portada del vault: para qué sirve, tres ejemplos de lo que se puede pedir y los enlaces a los proyectos y a los departamentos.

Crea dos bases de Obsidian: Proyectos.base, con todas las fichas y su fase, su entrega y su coste, y Propuestas.base, con las propuestas sin decidir. Que no salgan las plantillas. Incrústalas en Inicio.
```

El color del grafo se pone a mano. Abre la vista de grafo, entra en «Grupos» y añade una línea por carpeta, como `path:departamentos` o `path:"proyectos/P-101"`.

**Comprueba:** abre `Inicio` en Obsidian. Salen la lista de proyectos y la propuesta de la tercera ranura.

## Paso 17 · La documentación

Se escribe al final, cuando ya se sabe cómo se trabaja de verdad.

```
Documenta el vault para alguien que llega hoy. En la carpeta procesos, un documento por cada manera de trabajar: consultar un dato, cambiar un producto, empezar un proyecto, traer un documento y entregarlo. Salta las que todavía no tengan skill. Cada uno con quién lo hace, los pasos, la skill que usa y cómo se pide.

En la carpeta sistema, un documento con la estructura de carpetas: el árbol, qué va en cada una, quién escribe ahí y cómo se llaman los ficheros. Una ficha por skill y otra por agente: cuándo entra, qué lee, qué escribe, los pasos en un dibujo, cómo se pide y con qué se prueba. Y un documento con el flujo entero: qué skill llama a cuál, qué agente lleva cada una, quién escribe en cada sitio y dónde decide una persona.

Cuenta solo lo que hay en .claude, sin inventar nada.
```

Así quedó en este vault: [[Estructura de carpetas]], [[Flujo de skills y agentes]], [[Skills]], [[Agentes]] y [[Datos para probar]].

**Comprueba:** dale el vault a alguien que no lo conozca y pídele que cambie algo. Donde se pare, falta una línea.

## Paso 18 · Compartirlo

**Con Claude Code**, en un repositorio privado. Ahí queda quién cambió cada cosa y cuándo:

```
Sube esta carpeta a un repositorio nuevo y privado de mi GitHub. Deja fuera los ficheros workspace de .obsidian y los temporales de Word.
```

**En el chat**, con Google Drive. Se sube la carpeta, cada persona crea su proyecto de Claude y pega en las instrucciones el texto de `CLAUDE.md`. Los pasos y los límites están en [[Cómo se usa]].

**Comprueba:** otra persona, desde su cuenta, hace las tres preguntas del paso 5 y le sale lo mismo que a ti.

# Cuando algo falla

| Qué pasa | Qué se toca |
|---|---|
| Contesta sin decir de dónde sale | La regla en `CLAUDE.md` |
| No usa una skill | La descripción de la skill |
| La usa y se salta un paso | Los pasos de la skill |
| No encuentra una skill o un agente recién creado | Nada: abre una conversación nueva |
| Un agente opina de lo que no es suyo | Su fichero, en `.claude/agents` |
| Da un dato viejo | El documento. Puede que el cambio se aprobara y no se aplicara |

Para probar cada skill, con sus datos, abre [[Datos para probar]]. Para seguir practicando están las [[Demos]], sobre todo el último grupo, con los flujos completos.
