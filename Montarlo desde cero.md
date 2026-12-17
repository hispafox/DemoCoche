---
tipo: guion
---

# Montarlo desde cero

De una carpeta vacía a un vault como este, en quince pasos. Casi todo lo escribe Claude: tú pegas la petición, miras lo que sale y sigues. Se puede hacer con la tostadora o con un producto tuyo.

| Pasos | Lo que tienes al acabar |
|---|---|
| 1 a 5 | Los documentos en Markdown y Claude contestando con ellos. **Con esto ya se trabaja** |
| 6 a 9 | Los cambios propuestos, revisados por departamentos y aplicados |
| 10 a 12 | Más proyectos, imágenes, diagramas y entregas en Word |
| 13 a 15 | La portada, la documentación y el equipo dentro |

> [!tip] Si algo no te sale
> Todo está hecho en este vault. Abre el fichero que se llama igual y compáralo, o cópialo y sigue con el paso siguiente.

# Lo mínimo

## Paso 1 · La carpeta

Necesitas Claude Code, Obsidian, que es gratuito, y Pandoc, que es el que convierte los Word:

```powershell
winget install --source winget --exact --id Obsidian.Obsidian
```

```powershell
winget install --source winget --exact --id JohnMacFarlane.Pandoc
```

1. Crea una carpeta vacía, por ejemplo `MiVault`.
2. Dentro, crea otra que se llame `material` y copia en ella `CLING-diseno-base.docx` y `CLING-escandallo.docx`, que están en el `material` de este vault. Si usas un producto tuyo, pon ahí sus documentos.
3. En Obsidian, «Abrir carpeta como bóveda» y elige `MiVault`.
4. Abre la misma carpeta en Claude Code.

**Comprueba:** ves `material` en Obsidian y en Claude Code.

## Paso 2 · Las reglas

`CLAUDE.md` es lo primero que lee Claude en cada conversación. Pide esto:

```
Esta carpeta es el vault de Obsidian de un equipo de ingeniería. Crea las carpetas proyectos y plantillas, y un CLAUDE.md de una página con estas reglas:

- Los documentos que valen están en proyectos, en Markdown. Hay una carpeta por proyecto, y cada documento lleva delante el código del proyecto.
- Los originales están en material. Se leen y no se modifican nunca.
- Cada dato se contesta con su documento y su sección.
- Si dos documentos no coinciden, se dan los dos valores y de dónde sale cada uno.
- Si el dato no está, se dice que no está y a quién hay que preguntárselo.
- Una consulta se contesta y ya está. No cambia nada.
- Un cambio se escribe aparte, en la carpeta cambios del proyecto. El documento solo se toca cuando una persona lo aprueba con su nombre.
- Los documentos se enlazan con [[nombre]].

No añadas nada que no te haya dicho.
```

**Comprueba:** abre `CLAUDE.md` y léelo entero. Si sobra algo, bórralo: cada línea de más se lee en todas las conversaciones.

## Paso 3 · Las plantillas

Antes de traer documentos se decide qué forma tienen. Así salen iguales los de todos.

```
Crea tres plantillas en la carpeta plantillas, con sus propiedades de Obsidian en la cabecera:

- Proyecto. Propiedades: tipo, proyecto, fase, inicio, entrega y coste_objetivo. Texto: qué es, sus documentos y quién depende de quién.
- Documento. Propiedades: tipo, proyecto, departamento, version y original. Al final, los puntos abiertos y una tabla «Historial» con versión, fecha, qué cambia y propuesta.
- Propuesta de cambio. Propiedades: tipo, proyecto, propone, fecha, estado, decide y fecha_decision. Texto: qué proponemos, por qué, lo que ya hemos mirado y lo que no hemos mirado.

Déjalas vacías, sin ejemplos.
```

**Comprueba:** en Obsidian, cada plantilla enseña sus propiedades arriba.

## Paso 4 · El primer documento

```
Crea el proyecto P-101 Tostadora de dos ranuras. Pasa a Markdown los dos Word de material con la plantilla Documento: P-101 Diseño base y P-101 Escandallo. El Word del diseño lleva el escandallo repetido al final; déjalo solo en su documento. Guarda los esquemas en la carpeta img del proyecto y enlaza todo desde la ficha.

No corrijas ni resumas nada. Al terminar, cuenta los apartados, las tablas y las imágenes en los dos lados y dime si coinciden.
```

**Comprueba:**

- El diseño tiene sus once apartados y las fuentes, y los dos esquemas se ven en Obsidian.
- El escandallo tiene cuatro apartados.
- Elige tres datos al azar y búscalos en el Word. Este paso no te lo saltes: todo lo que viene después se apoya en él.

## Paso 5 · Las primeras preguntas

En una conversación nueva, de una en una:

| Pregunta | Lo que tiene que salir |
|---|---|
| ¿Cuántos vatios consume la tostadora? | 900 W, con su sección |
| ¿Qué cable de red lleva la tostadora? | Dos valores: 3 × 0,75 mm² en el diseño y 3 × 1,5 mm² en el escandallo |
| ¿De qué color es? | Que no está en los documentos |

**Comprueba:** las tres llevan su sitio y ninguna ha cambiado un fichero. Si alguna falla, cambia la regla en `CLAUDE.md` y vuelve a preguntar en otra conversación.

Si hoy solo llegas hasta aquí, ya puedes pasar los documentos de un proyecto tuyo y usarlo.

# El sistema

## Paso 6 · La primera skill

Las reglas dicen qué no cambia nunca. Una skill guarda los pasos de una tarea.

```
Crea la skill consultar en .claude/skills. Se usa cuando alguien pregunta un dato, un porqué o quién decidió algo.

Pasos: averiguar de qué proyecto hablan, buscar en sus documentos, mirar si hay una propuesta en cambios que lo toque y comparar si el dato sale en dos sitios.

Respuesta: primero el dato; después, el documento y la sección; y al final lo que convenga saber, solo si lo hay. Una cuenta hecha en el momento se enseña como cuenta. No escribe en el vault.
```

**Comprueba:** abre una conversación nueva y pregunta «¿A qué temperatura salta el fusible térmico?», sin nombrar la skill. Tiene que usarla y decir que los 216 °C son provisionales. Si no la usa, cambia su descripción, que es lo que lee Claude para elegirla.

## Paso 7 · Los cambios

Son tres skills, porque son tres momentos y casi nunca los hace la misma persona.

```
Crea tres skills para los cambios:

- proponer-cambio: pregunta lo que falte, escribe la propuesta con su plantilla en la carpeta cambios del proyecto y no toca ningún documento.
- revisar-propuestas: compara cada propuesta con los documentos, dice con qué choca y a qué departamentos afecta, y recomienda adelante, falta un dato o descartar. Lo escribe en la propuesta, en el apartado Revisión. No decide.
- aplicar-cambio: necesita que una persona lo apruebe con su nombre. Enseña la lista de lo que va a cambiar, con el valor de antes y el de después, y espera el visto bueno. Después cambia solo eso, sube la versión, añade la fila del historial con el enlace a la propuesta y marca la propuesta como aplicada. Si se rechaza, guarda el motivo.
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

## Paso 8 · Las tareas y las novedades

```
Crea la plantilla Tareas, con una tabla: número, qué hay que hacer, quién, de dónde sale, estado y fecha. Después crea dos skills:

- tareas: enseña, apunta y cierra tareas de un proyecto. Cuando se cierra una, mira si otra la estaba esperando.
- novedades: cuenta qué ha cambiado en un proyecto. Primero lo que ya vale, después lo propuesto y al final las tareas de quien pregunta. Si dice su departamento, lo cuenta desde ahí. No escribe nada.

Cambia aplicar-cambio para que apunte las tareas que salgan de cada cambio.
```

```
Soy de Electrónica. ¿Qué hay nuevo en la tostadora y qué me toca?
```

**Comprueba:** cuenta el cambio del cable como algo que ya vale, con su versión.

## Paso 9 · Los departamentos y sus agentes

Cada departamento es un documento, y cada agente trabaja con el suyo.

```
Crea la carpeta departamentos con Mecánica, Electrónica, Software, Calidad y Compras. Cada documento dice de qué responde, qué mira cuando llega un cambio y a quién avisa.

Después crea un agente por departamento en .claude/agents. Todos tienen cargada la skill consultar, leen su documento de departamentos, hablan solo de lo suyo y contestan: me afecta o no, qué cambia con su cuenta, con qué choca, qué falta por saber y su opinión. Solo leen y no deciden.

Cambia revisar-propuestas para que pregunte a la vez a los agentes a los que les afecte el cambio. Calidad entra siempre.
```

En una conversación nueva:

```
Quiero proponer una tercera ranura en la tostadora. Soy de Mecánica.
```

```
Revísala.
```

**Comprueba:** trabajan varios agentes a la vez, y Electrónica avisa de que con una ranura más la potencia pasa de 900 W.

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
En material hay un Excel con 40 productos. Crea un proyecto por producto, con su ficha y un documento por hoja: requisitos, ensayos, componentes, hallazgos, cambios, no conformidades y entregas. Añade una ficha por proveedor, enlazada con los proyectos a los que sirve.

Hazlo con un programa, no a mano. Al terminar, compara las filas de cada hoja con las de los documentos.
```

**Comprueba:** hay 40 carpetas nuevas, y las filas coinciden hoja por hoja.

## Paso 11 · Las imágenes y los diagramas

```
Crea dos skills:

- imagenes: guarda una imagen en la carpeta img del proyecto, con un nombre que se entienda, y la describe al lado. Dice qué es, de qué versión y qué se ve. También compara dos imágenes. Si está hecha con IA, lo dice.
- diagramas: dibuja con Mermaid los bloques, los estados y el montaje de un proyecto, y hace en SVG los planos con medidas. Todos los datos salen de los documentos, y debajo de cada dibujo va el documento y la versión.

Después haz los diagramas de la tostadora.
```

**Comprueba:** los diagramas se ven en Obsidian, y los números coinciden con el diseño.

Claude dibuja, pero no hace fotos. Las de este vault salieron de un modelo de imágenes de pago, más o menos a céntimo y medio de dólar cada una. Son opcionales.

## Paso 12 · Lo que entra, lo que sale y el seguimiento

Cada línea es una skill. Haz solo las que vayas a usar esta semana:

| Skill | Qué le pides |
|---|---|
| `importar-documento` | Lo mismo del paso 4, para cualquier Word, PDF o Excel que llegue |
| `entregar-word` | Sacar un documento en Word, con sus tablas y sus imágenes, en la carpeta `entregables` |
| `acta-reunion` | Convertir unas notas en acuerdos, tareas y propuestas |
| `riesgos` | Buscar en el plan, las piezas y los ensayos qué puede salir mal |
| `informe-semanal` | Lo que hay que decidir, lo que se retrasa y, en una línea, lo que va bien |
| `completar-proyecto` | Decir qué documentación le falta a un proyecto |

La petición es siempre igual. Por ejemplo:

```
Crea la skill entregar-word. Saca en Word un documento del vault con pandoc, con sus tablas y sus imágenes, y lo deja en entregables con el código, el nombre y la versión. Los enlaces entre documentos salen como texto normal. Al terminar, comprueba que están todos los apartados.
```

Cuando tengas varias de seguimiento, júntalas en un agente:

```
Crea el agente gestor. Tiene cargadas novedades, tareas, riesgos, informe-semanal y acta-reunion. Lleva el seguimiento y no toma decisiones.
```

# Que lo use el equipo

## Paso 13 · La portada y las listas

```
Crea Inicio.md, la portada del vault: para qué sirve, tres ejemplos de lo que se puede pedir y los enlaces a los proyectos y a los departamentos.

Crea dos bases de Obsidian: Proyectos.base, con todas las fichas y su fase, su entrega y su coste, y Propuestas.base, con las propuestas sin decidir. Incrústalas en Inicio.
```

El color del grafo se pone a mano. Abre la vista de grafo, entra en «Grupos» y añade una línea por carpeta, como `path:departamentos` o `path:"proyectos/P-101"`.

**Comprueba:** abre `Inicio` en Obsidian. Salen la lista de proyectos y la propuesta de la tercera ranura.

## Paso 14 · La documentación

Se escribe al final, cuando ya se sabe cómo se trabaja de verdad.

```
Documenta el vault para alguien que llega hoy. En la carpeta procesos, un documento por cada manera de trabajar: consultar un dato, cambiar un producto, empezar un proyecto, meter un documento y entregarlo. Cada uno con quién lo hace, los pasos, la skill que usa y cómo se pide.

En la carpeta sistema, un documento con las skills y otro con los agentes. Cuenta solo lo que hay en .claude, sin inventar nada.
```

**Comprueba:** dale el vault a alguien que no lo conozca y pídele que cambie algo. Donde se pare, falta una línea.

## Paso 15 · Compartirlo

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

Para seguir practicando están las [[Demos]], sobre todo el último grupo, con los flujos completos.
