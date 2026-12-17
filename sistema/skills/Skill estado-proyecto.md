---
tipo: skill
skill: estado-proyecto
grupo: Preguntar
---

# Skill estado-proyecto

Cuenta cómo está un proyecto: lo hecho, lo que falta y lo siguiente.

| | |
|---|---|
| Cuándo entra | Cuando pregunten cómo va un proyecto, en qué punto está, qué se ha hecho, qué falta o cuál es su estado. |
| Qué lee | `<código> Estado`, y si está viejo, los demás documentos |
| Qué escribe | Nada |
| Quién la lleva cargada | [[Agente gestor\|gestor]] |
| En qué procesos está | En ninguno en concreto |
| Qué viene después | [[Skill panel\|panel]] y [[Skill pasar-de-fase\|pasar-de-fase]] |

## Cómo trabaja

```mermaid
flowchart LR
    P0["1. Averigua el proyecto"] --> P1["2. Mira la fecha del Estado"] --> P2["3. Lo pone al día si hace falta"] --> P3["4. Lo resume"]
```

## Cómo se pide

```
¿Cómo va el coche?
```

```
¿Qué le falta a la sandwichera?
```

## Qué tiene que salir

- El coche está en Prototipo, con 3 de 9 entregas y ninguna tarde.
- Lo siguiente: las ofertas de motores y ruedas, de Compras, para el 22-12-2026.

## Con qué probarla

El coche, que tiene de todo. La cafetera de cápsulas (P-104), que dice Producción y no ha entregado nada. La nevera para vinos (P-223), que va bien.

Demos: [[Demo 21 Cómo va un proyecto]] y [[Demo 40 El gestor prepara la mañana]].

## Si no sale bien

Si cuenta lo que ha cambiado en lugar de cómo está, ha entrado `novedades`: pregunta «¿en qué punto está?».

## Lo que lee Claude

Este es el texto de `.claude/skills/estado-proyecto/SKILL.md`, que Obsidian no enseña porque la carpeta empieza por punto. Si cambias algo, cámbialo allí.

> Cuenta cómo está un proyecto, con lo que está hecho, lo que falta, lo que hay que decidir y lo siguiente que toca. Úsala cuando pregunten cómo va un proyecto, en qué punto está, qué se ha hecho, qué falta o cuál es su estado.

### Pasos

1. Averigua el proyecto. Si no lo dicen, pregunta cuál.
2. Abre `<código> Estado.md` y mira su fecha. Si es de otro día, o han cambiado documentos desde entonces, ponlo al día con la skill `panel`.
3. Si no se puede poner al día, léelo en `Plan`, `Tareas`, `Ensayos`, `Piezas`, `Hallazgos` y `cambios/`, y dilo.
4. Si quien pregunta dice su departamento, termina con lo suyo.

### Cómo se entrega

En menos de quince líneas y en este orden:

1. **En una frase:** la fase, las entregas hechas y si va tarde.
2. **Hecho:** lo último que se ha entregado o aplicado.
3. **Falta:** las entregas que quedan, con las que van tarde primero.
4. **Hay que decidir:** las propuestas abiertas.
5. **Lo siguiente:** una cosa, con su departamento y su fecha.

Al final, enlaza el documento de Estado.

### Reglas

- Si la fase de la ficha y el plan no coinciden, se dice en la primera frase.
- No escribas nada. Para poner al día está `panel`; para cambiar de fase, `pasar-de-fase`.
- Si lo que quieren es saber qué ha cambiado estos días, usa `novedades`.

---

Todas las skills: [[Skills]]. Cómo se pasan el trabajo: [[Flujo de skills y agentes]].
