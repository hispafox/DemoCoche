---
tipo: diseño
proyecto: P-221
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-221 Diseño base

Proyecto: [[P-221 Panificadora]]

## 1. Objeto

Una panificadora que amasa, deja levar y hornea en la misma cubeta.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 600 W | P-221-R13 |
| Masa máxima | 5,6 kg | P-221-R01 |
| Ruido máximo a un metro | 54 dB | P-221-R26 |
| Vida del mecanismo | 7000 ciclos | P-221-R07 |
| Coste de materiales, como mucho | 52 € | P-221-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Motor de amasado] --> B2[Pala y cubeta] --> B3[Resistencia] --> B4[Programa de pan]
```

Lo que hace quien lo usa:

- Elegir el tipo de pan.
- Elegir el peso y el tostado.
- Dejarlo programado para la mañana.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-221-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Duración del mecanismo

El muelle y el eje están elegidos para 7000 ciclos de uso.

- **Requisito:** P-221-R07, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.3 Fuerza sobre la tapa y tornillos de cierre

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-221-R03, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-221-R06, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 4.4 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-221-R02, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.5 Soporte interior y piezas que se mueven

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-221-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-221-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.6 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 5,6 kg como mucho.

- **Requisito:** P-221-R01, lo pide el cliente.
- **Ensayo:** no tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.4 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-221-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.5 Caja de control y puesta en marcha

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-221-R11, es una decisión de diseño.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-221-R12, lo pide el cliente.
- **Ensayo:** no tiene.

### 5.6 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-221-R10, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-221-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Toma de tierra, pistas de potencia y red baja

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-221-R16, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-221-R19, es una decisión de diseño.
- **Ensayo:** no tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-221-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.3 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.4 Consumo

A plena carga no pasa de 600 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-221-R13, lo pide el cliente.
- **Ensayo:** tiene.

### 6.5 Consumo en reposo, aislamiento y alimentación del control

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-221-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-221-R15, está por seguridad.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-221-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta y medida de temperatura

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-221-R21, lo pide el cliente.
- **Ensayo:** no tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-221-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Bloqueo y pruebas del programa

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-221-R22, está por seguridad.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-221-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.3 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.4 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.5 Avisos

Cada fallo tiene su número de parpadeos.

### 7.6 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-221-R23, lo pide el cliente.
- **Ensayo:** no tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 54 dB como mucho.

- **Requisito:** P-221-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-221-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-221-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-221-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-221-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Piezas críticas

Están marcadas en [[P-221 Piezas]].

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-221-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.5 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.6 Coste de materiales

Tiene un tope de 52 €. Las piezas, en [[P-221 Piezas]].

- **Requisito:** P-221-R31, lo pide el cliente.
- **Ensayo:** no tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Resultados

Están en [[P-221 Ensayos]].

### 10.3 Marcado y número de serie

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-221-R34, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-221-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-221-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-10**, bloquea: No se sabe cómo envejece lo que pide R-15 (P-221-R15). ¿Hace falta medirlo después del ensayo de vida?
- **H-17**, bloquea: R-24 no cumple en la muestra M03 (P-221-R24). ¿Ha fallado la muestra, el método o el diseño?
- **H-03**, corregir: Falta la tolerancia de «Varistor» (P-221-R02). ¿Qué tolerancia admite el montaje?
- **H-04**, corregir: Falta la tolerancia de «Arandela dentada M4» (P-221-R05). ¿Qué tolerancia admite el montaje?
- **H-08**, corregir: La cantidad de «Muelle de retorno» no coincide (P-221-R12). ¿Se corrige la lista o el diseño?
- **H-09**, corregir: La cantidad de «Carcasa superior» no coincide (P-221-R14). ¿Se corrige la lista o el diseño?
- **H-12**, corregir: R-16 no dice en qué condiciones se mide (P-221-R16). ¿En qué condiciones se da por bueno?
- **H-16**, corregir: Falta la tolerancia de «Carcasa superior» (P-221-R21). ¿Qué tolerancia admite el montaje?

Hay 5 más sin cerrar en [[P-221 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
