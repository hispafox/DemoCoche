---
tipo: diseño
proyecto: P-214
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-214 Diseño base

Proyecto: [[P-214 Horno de sobremesa de 30 litros]]

## 1. Objeto

Un horno de sobremesa de 30 litros, con resistencia arriba, abajo y un ventilador para repartir el calor.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1800 W | P-214-R13 |
| Masa máxima | 9,4 kg | P-214-R01 |
| Ruido máximo a un metro | 48 dB | P-214-R26 |
| Vida del mecanismo | 10.000 ciclos | P-214-R07 |
| Coste de materiales, como mucho | 69 € | P-214-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Resistencias de arriba y de abajo] --> B3[Ventilador] --> B4[Interior de 30 litros]
```

Lo que hace quien lo usa:

- Elegir el modo: arriba, abajo, los dos o aire.
- Elegir temperatura y tiempo.
- Ver el interior con la luz.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída, soporte interior y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-214-R02, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-214-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-214-R08, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Tornillos de cierre y duración del mecanismo

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-214-R06, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 10.000 ciclos de uso.

- **Requisito:** P-214-R07, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 4.4 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 9,4 kg como mucho.

- **Requisito:** P-214-R01, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 4.5 Fuerza sobre la tapa y piezas que se mueven

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-214-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-214-R05, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-214-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.2 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.3 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-214-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-214-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.6 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-214-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-214-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-214-R19, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.3 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-214-R15, está por seguridad.
- **Ensayo:** tiene.

### 6.4 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-214-R17, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 6.5 Consumo, consumo en reposo, toma de tierra y filtrado

A plena carga no pasa de 1800 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-214-R13, lo pide el cliente.
- **Ensayo:** tiene.

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-214-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-214-R16, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-214-R18, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Registro y pruebas del programa

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-214-R23, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-214-R25, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-214-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 7.5 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-214-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-214-R22, está por seguridad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 48 dB como mucho.

- **Requisito:** P-214-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Goteo y vibración

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-214-R28, lo pide el cliente.
- **Ensayo:** no tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-214-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-214-R27, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-214-R30, lo pide fabricación.
- **Ensayo:** no tiene.

Tiene un tope de 69 €. Las piezas, en [[P-214 Piezas]].

- **Requisito:** P-214-R31, lo pide el cliente.
- **Ensayo:** no tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Piezas críticas

Están marcadas en [[P-214 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-214-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-214-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Resultados

Están en [[P-214 Ensayos]].

### 10.4 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-214-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-214-R34, lo pide Calidad.
- **Ensayo:** no tiene.

## 11. Puntos abiertos

- **H-12**, bloquea: R-13 no cumple en la muestra M01 (P-214-R13). ¿Ha fallado la muestra, el método o el diseño?
- **H-06**, corregir: El plano y R-05 no dicen lo mismo (P-214-R05). ¿Cuál de los dos manda?
- **H-08**, corregir: El plano y R-08 no dicen lo mismo (P-214-R08). ¿Cuál de los dos manda?
- **H-09**, corregir: No se sabe cómo envejece lo que pide R-08 (P-214-R08). ¿Hace falta medirlo después del ensayo de vida?
- **H-10**, corregir: R-12 no dice en qué condiciones se mide (P-214-R12). ¿En qué condiciones se da por bueno?
- **H-17**, corregir: No se sabe cómo envejece lo que pide R-19 (P-214-R19). ¿Hace falta medirlo después del ensayo de vida?
- **H-18**, corregir: El plano y R-21 no dicen lo mismo (P-214-R21). ¿Cuál de los dos manda?
- **H-21**, corregir: R-28 no dice en qué condiciones se mide (P-214-R28). ¿En qué condiciones se da por bueno?

Hay 8 más sin cerrar en [[P-214 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
