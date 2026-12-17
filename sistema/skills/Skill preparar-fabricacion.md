---
tipo: skill
skill: preparar-fabricacion
grupo: Llevar los proyectos
---

# Skill preparar-fabricacion

Dice si se puede fabricar una tirada, y prepara su orden.

| | |
|---|---|
| Cuándo entra | Cuando pregunten si podemos fabricar unas unidades, qué piezas faltan, cuánto se tarda en montar, o pidan abrir, cambiar o cerrar una orden. |
| Qué lee | `Piezas`, `Plan`, `Ensayos`, `Diagramas` y `Fabricación` |
| Qué escribe | El documento de fabricación, si lo pides |
| Quién la lleva cargada | [[Agente fabricacion\|fabricacion]] |
| En qué procesos está | [[Fabricar]] |
| Qué viene después | [[Skill tareas\|tareas]] y [[Skill panel\|panel]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Multiplica las piezas"] --> P1["2. Resta el almacén"] --> P2["3. Mira qué más lo impide"] --> P3["4. Contesta sí o no"]
```

## Cómo se pide

```
¿Podemos fabricar 50 cafeteras de cápsulas?
```

```
¿Podemos montar ya el segundo prototipo del coche?
```

## Qué tiene que salir

- No: faltan 23 referencias de 30. Pedirlas cuesta 1.457,40 €, y la última tarda 45 días.
- Antes hay que entregar lo que falta del plan.

## Con qué probarla

Quince productos con su documento de fabricación y el coche. Hoy ninguno tiene todas las piezas: si bajas a 5 unidades, faltan menos.

Demos: [[Demo 23 Cincuenta cafeteras]] y [[Demo 66 Del encargo a la fábrica]].

## Si no sale bien

Si la cuenta no cuadra, mira la cantidad por unidad en `Piezas`: la cafetera lleva 22 resistencias.

## Lo que lee Claude

Este es el texto de `.claude/skills/preparar-fabricacion/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Comprueba si se puede fabricar una tirada de un producto y prepara su documento de fabricación, con la orden, las piezas que faltan, los pasos de montaje y el control final. Úsala cuando pregunten si podemos fabricar unas unidades, qué piezas faltan, cuánto se tarda en montar, o pidan abrir, cambiar o cerrar una orden.

### ¿Podemos fabricar N unidades?

1. Averigua el producto y las unidades. Pregunta lo que falte.
2. En `Piezas`, multiplica «Cantidad» por las unidades y resta «En almacén». Lo que no llegue es lo que falta.
3. Calcula lo que cuesta pedirlo y cuál llega la última. Si una pieza no tiene precio o proveedor, dilo aparte y no la sumes.
4. Mira en `Plan` las entregas anteriores, en `Ensayos` las muestras que no cumplen y en `Hallazgos` lo que bloquea.
5. Mira en `cambios/` si hay una propuesta sin decidir que cambie piezas o montaje. Fabricar antes de decidirla deja piezas sin usar.
6. Calcula las horas con los minutos por unidad de `Fabricación`. Si nadie los ha medido, dilo.

Contesta en la primera frase: sí, no, o no se puede saber porque falta un dato, y cuál. Después, lo que falta, empezando por lo que más tarda. No escribas nada.

### Preparar el documento

Cuando pidan abrir una orden o preparar el documento:

1. Crea `<código> Fabricación.md` desde `plantillas/Orden de fabricación.md`, o abre el que haya.
2. El número de orden es `OF-<número del proyecto>-<orden>`: `OF-301-02`. No se reutiliza.
3. Los pasos de montaje salen del apartado «Montaje» de `Diagramas`. Cada uno lleva sus piezas y lo que se mira antes de seguir.
4. El control final sale de `Requisitos`, con su número.
5. Rellena la cabecera: con ella se hace la lista de órdenes de `Gestión`.
6. Enlázalo en la ficha y apunta las piezas que faltan como tarea de Compras.

### Estados de una orden

`Planificada`, `Sin poder empezar`, `En marcha`, `Parada` y `Terminada`. Para pasar a `En marcha` hace falta que lo diga una persona, con su nombre.

### Reglas

- Las existencias de `Piezas` no se cambian con esta skill.
- Un tiempo de montaje estimado se llama estimado.
- Si cambia un paso o una comprobación, sube `version` y añade la fila en «Historial».

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
