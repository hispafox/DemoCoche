---
tipo: demo
grupo: Hacerlo vuestro
minutos: 8
se_apoya_en: nueva-ficha
---

# Demo 62 Un departamento nuevo, con su agente

Un departamento más, con su sitio en las revisiones.

**Dónde:** Claude Code · **Dura:** 8 min · **Se apoya en:** nueva-ficha

## Se pide

```
Crea el departamento de Logística. Responde del embalaje, el almacén y el transporte.
```

```
Pregúntale al agente de logística qué le parece la batería de 120 Ah del coche.
```

## Tiene que salir

- La ficha en `departamentos/` y el agente en `.claude/agents/`. Lo que mira lo propone Claude, y lo dice.
- El agente encuentra lo poco que hay: pesa 8 kg más y mide lo mismo. Y dice lo que falta: los documentos del coche no hablan de embalaje, de almacén ni de transporte.

## Para contar

La segunda petición se hace en una conversación nueva, porque los agentes se cargan al empezar. Un agente es un documento de una página: de qué responde, qué mira y cómo contesta.

> [!example] Pruébalo tú
> Crea el agente de tu departamento de verdad, sin datos reales.

← [[Demo 61 Corregir una skill]] · [[Demos]] · [[Demo 63 Un cambio de principio a fin]] →
