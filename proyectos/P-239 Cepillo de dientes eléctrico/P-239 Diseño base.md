---
tipo: diseño
proyecto: P-239
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-239 Diseño base

Proyecto: [[P-239 Cepillo de dientes eléctrico]]

## 1. Objeto

Un cepillo de dientes que vibra, con temporizador de dos minutos. Se carga apoyado en su base, sin contactos a la vista.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2 W | P-239-R13 |
| Masa máxima | 0,2 kg | P-239-R01 |
| Ruido máximo a un metro | 62 dB | P-239-R26 |
| Vida del mecanismo | 20.000 ciclos | P-239-R07 |
| Coste de materiales, como mucho | 16 € | P-239-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Base de carga] --> B2[Batería] --> B3[Motor vibrador] --> B4[Cabezal]
```

Lo que hace quien lo usa:

- Elegir suave o normal.
- Notar el aviso cada 30 segundos.
- Cambiar el cabezal.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-239-R03, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Soporte interior y tornillos de cierre

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-239-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-239-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.4 Masa, caída y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 0,2 kg como mucho.

- **Requisito:** P-239-R01, lo pide el cliente.
- **Ensayo:** tiene.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-239-R02, lo pide el cliente.
- **Ensayo:** no tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-239-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Piezas que se mueven y duración del mecanismo

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-239-R05, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 20.000 ciclos de uso.

- **Requisito:** P-239-R07, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-239-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

### 5.3 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-239-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-239-R10, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 5.5 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-239-R09, está por seguridad.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-239-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-239-R19, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 6.3 Aislamiento y toma de tierra

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-239-R15, está por seguridad.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-239-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.4 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.5 Consumo, alimentación del control y red baja

A plena carga no pasa de 2 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-239-R13, lo pide el cliente.
- **Ensayo:** no tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-239-R17, es una decisión de diseño.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-239-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-239-R14, lo pide el cliente.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Respuesta y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-239-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-239-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Avisos

Cada fallo tiene su número de parpadeos.

### 7.5 Registro y medida de temperatura

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-239-R23, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-239-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-239-R22, está por seguridad.
- **Ensayo:** no tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Ruido y corrosión

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 62 dB como mucho.

- **Requisito:** P-239-R26, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-239-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-239-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-239-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-239-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Piezas críticas

Están marcadas en [[P-239 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-239-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.6 Coste de materiales

Tiene un tope de 16 €. Las piezas, en [[P-239 Piezas]].

- **Requisito:** P-239-R31, lo pide el cliente.
- **Ensayo:** no tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-239-R34, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.2 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-239-R35, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.3 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.4 Resultados

Están en [[P-239 Ensayos]].

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-239-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-02**, corregir: R-03 no dice en qué condiciones se mide (P-239-R03). ¿En qué condiciones se da por bueno?
- **H-05**, corregir: R-05 no dice en qué condiciones se mide (P-239-R05). ¿En qué condiciones se da por bueno?
- **H-07**, corregir: El plano y R-06 no dicen lo mismo (P-239-R06). ¿Cuál de los dos manda?
- **H-14**, corregir: R-20 cumple con un margen del 4 % (P-239-R20). ¿Basta ese margen con el producto envejecido?
- **H-22**, corregir: No se sabe cómo envejece lo que pide R-30 (P-239-R30). ¿Hace falta medirlo después del ensayo de vida?
- **H-04**, observación: El manual redondea el dato de R-04 (P-239-R04). ¿Se pone el valor exacto en el manual?
- **H-11**, observación: «Condensador electrolítico» depende de un solo proveedor (P-239-R12). ¿Se busca una segunda fuente?
- **H-17**, observación: «Eje de acero de 6 mm» depende de un solo proveedor (P-239-R23). ¿Se busca una segunda fuente?

Hay 2 más sin cerrar en [[P-239 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
