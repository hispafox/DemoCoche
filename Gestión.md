---
tipo: gestion
fecha: 2026-12-17
---

# Gestión

Todos los proyectos juntos, a 17-12-2026. Para verlo con gráficos y filtros, abre `Panel.html` con doble clic desde el explorador.

| | |
|---|---|
| Proyectos | 47 |
| Entregas con la fecha pasada | 32 |
| Entregas que vencen en siete días | 18 |
| Tareas sin hacer | 418 |
| Propuestas por decidir | 8 |
| Órdenes sin terminar | 17 |
| Proyectos con la fase por delante del plan | 40 |

## Dónde está cada cosa

| Qué buscas | Dónde está | Quién lo pone al día |
|---|---|---|
| Los proyectos | Su ficha, en `proyectos/` | [[Skill nuevo-proyecto]] |
| Lo hecho y lo que falta de un proyecto | `<código> Estado` | [[Skill panel]] |
| Las fases | La propiedad `fase` de la ficha | [[Skill pasar-de-fase]] |
| El plan y las entregas | `<código> Plan` | Quien lleva el proyecto |
| Las tareas | `<código> Tareas`, y juntas en [[Tareas de todos]] | [[Skill tareas]] |
| Los cambios | La carpeta `cambios` de cada proyecto | [[Skill proponer-cambio]] |
| Las reuniones | La carpeta `reuniones` de cada proyecto | [[Skill acta-reunion]] |
| La fabricación | `<código> Fabricación` | [[Skill preparar-fabricacion]] |
| Los riesgos | `<código> Riesgos` | [[Skill riesgos]] |
| Todo junto | Esta página y `Panel.html` | [[Skill panel]] |

## Las fases

```mermaid
flowchart LR
    F0[Idea<br/>1]
    F1[Diseño<br/>11]
    F2[Prototipo<br/>14]
    F3[Validación<br/>6]
    F4[Producción<br/>15]
    F0 --> F1 --> F2 --> F3 --> F4
```

Qué hace falta para entrar en cada una, en [[Pasar de fase]].

![[Proyectos.base#Por fase]]

### Fases que no cuadran con el plan

En 40 de 47 proyectos, la ficha dice una fase y a los documentos les falta algo para estar en ella. O se adelantó la fase, o nadie ha marcado las entregas.

| Proyecto | Su ficha dice | Lo que falta |
|---|---|---|
| [[P-104 Cafetera de cápsulas]] | Producción | Sin entregar: requisitos aprobados. Sin entregar: revisión de diseño. Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 12 |
| [[P-202 Hervidor de agua de 1,7 litros]] | Producción | Sin entregar: requisitos aprobados. Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 4 |
| [[P-203 Cafetera de goteo]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 5 |
| [[P-204 Cafetera exprés manual]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 5 |
| [[P-207 Robot de cocina]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 5 |
| [[P-209 Exprimidor eléctrico]] | Producción | Sin entregar: requisitos aprobados. Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 3 |
| [[P-215 Microondas de 23 litros]] | Producción | Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 3. Hallazgos que bloquean: 1 |
| [[P-216 Olla de cocción lenta]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 3 |
| [[P-220 Deshidratador de alimentos]] | Producción | Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 3 |
| [[P-224 Aspiradora sin cable]] | Producción | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 4 |
| [[P-225 Aspiradora de trineo]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 7 |
| [[P-228 Plancha de vapor]] | Producción | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 7 |
| [[P-231 Ventilador de torre]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 4 |
| [[P-236 Deshumidificador de 12 litros]] | Producción | Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 1 |
| [[P-237 Secador de pelo]] | Producción | Sin entregar: planos para prototipo. Sin entregar: prototipo montado. Sin entregar: informe de ensayos. Sin entregar: expediente técnico. Muestras que no cumplen: 2 |
| [[P-103 Batidora de vaso]] | Validación | Sin entregar: prototipo montado |
| [[P-217 Arrocera]] | Validación | Sin entregar: requisitos aprobados. Sin entregar: planos para prototipo. Sin entregar: prototipo montado |
| [[P-218 Yogurtera]] | Validación | Sin entregar: requisitos aprobados. Sin entregar: prototipo montado |
| [[P-229 Centro de planchado]] | Validación | Sin entregar: planos para prototipo. Sin entregar: prototipo montado |
| [[P-235 Humidificador ultrasónico]] | Validación | Sin entregar: planos para prototipo. Sin entregar: prototipo montado |
| [[P-238 Afeitadora recargable]] | Validación | Sin entregar: planos para prototipo. Sin entregar: prototipo montado |
| [[P-102 Freidora de aire de 4 litros]] | Prototipo | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo |
| [[P-106 Purificador de aire]] | Prototipo | Sin entregar: planos para prototipo. Hallazgos que bloquean: 1 |
| [[P-205 Molinillo de café]] | Prototipo | Sin entregar: requisitos aprobados. Sin entregar: revisión de diseño. Sin entregar: planos para prototipo |
| [[P-206 Batidora de mano]] | Prototipo | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo |
| [[P-208 Amasadora planetaria]] | Prototipo | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo |
| [[P-212 Gofrera]] | Prototipo | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo. Hallazgos que bloquean: 1 |
| [[P-222 Campana extractora de 60 cm]] | Prototipo | Sin entregar: planos para prototipo. Hallazgos que bloquean: 1 |
| [[P-227 Fregona a vapor]] | Prototipo | Sin entregar: revisión de diseño |
| [[P-232 Ventilador de techo]] | Prototipo | Hallazgos que bloquean: 1 |
| [[P-233 Calefactor cerámico]] | Prototipo | Sin entregar: planos para prototipo |
| [[P-234 Radiador de aceite]] | Prototipo | Sin entregar: revisión de diseño. Sin entregar: planos para prototipo |
| [[P-239 Cepillo de dientes eléctrico]] | Prototipo | Sin entregar: planos para prototipo |
| [[P-240 Báscula de cocina]] | Prototipo | Sin entregar: revisión de diseño |
| [[P-301 Coche de reparto]] | Prototipo | Hallazgos que bloquean: 1 |
| [[P-101 Tostadora de dos ranuras]] | Diseño | Hallazgos que bloquean: 3 |
| [[P-105 Placa de inducción portátil]] | Diseño | Hallazgos que bloquean: 1 |
| [[P-210 Licuadora lenta]] | Diseño | Hallazgos que bloquean: 2 |
| [[P-214 Horno de sobremesa de 30 litros]] | Diseño | Hallazgos que bloquean: 1 |
| [[P-221 Panificadora]] | Diseño | Hallazgos que bloquean: 2 |

## Las tareas y las entregas, por departamento

| Departamento | En curso | Pendientes | Esperan a otra | Entregas con la fecha pasada |
|---|---|---|---|---|
| [[Mecánica]] | 11 | 85 | 0 | 9 |
| [[Electrónica]] | 7 | 62 | 1 | 6 |
| [[Software]] | 5 | 45 | 1 | 5 |
| [[Calidad]] | 10 | 158 | 0 | 9 |
| [[Compras]] | 3 | 29 | 0 | 3 |
| [[Fabricación]] | 0 | 1 | 0 | 0 |

Una a una, en [[Tareas de todos]].

## Los cambios por decidir

![[Propuestas.base]]

## La fabricación

![[Fabricación.base]]

Cómo se trabaja una orden, en [[Fabricar]].

## Las reuniones

![[Reuniones.base]]

## Para ponerlo al día

```
Pon al día el panel.
```

Lo hace la skill [[Skill panel|panel]], leyendo los documentos. Esta página no se cambia a mano.
