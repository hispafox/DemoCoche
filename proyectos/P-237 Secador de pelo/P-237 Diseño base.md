---
tipo: diseño
proyecto: P-237
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-237 Diseño base

Proyecto: [[P-237 Secador de pelo]]

## 1. Objeto

Un secador de pelo con dos velocidades y tres temperaturas.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2100 W | P-237-R13 |
| Masa máxima | 0,6 kg | P-237-R01 |
| Ruido máximo a un metro | 81 dB | P-237-R26 |
| Vida del mecanismo | 9000 ciclos | P-237-R07 |
| Coste de materiales, como mucho | 12 € | P-237-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Motor con ventilador] --> B3[Resistencia] --> B4[Boquilla]
```

Lo que hace quien lo usa:

- Elegir velocidad y calor.
- Dar un golpe de aire frío.
- Quitar la rejilla para limpiarla.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.2 Masa, caída, tornillos de cierre, duración del mecanismo y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 0,6 kg como mucho.

- **Requisito:** P-237-R01, lo pide el cliente.
- **Ensayo:** tiene.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-237-R02, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-237-R06, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 9000 ciclos de uso.

- **Requisito:** P-237-R07, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-237-R08, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.3 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.4 Fuerza sobre la tapa y soporte interior

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-237-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-237-R04, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.5 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-237-R05, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-237-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.3 Lo que se toca y puesta en marcha

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-237-R09, está por seguridad.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-237-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.6 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-237-R10, lo pide el cliente.
- **Ensayo:** no tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo, toma de tierra y red baja

A plena carga no pasa de 2100 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-237-R13, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-237-R16, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-237-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.3 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.4 Consumo en reposo y aislamiento

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-237-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-237-R15, está por seguridad.
- **Ensayo:** no tiene.

### 6.5 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-237-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Alimentación del control y filtrado

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-237-R17, es una decisión de diseño.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-237-R18, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.3 Respuesta y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-237-R21, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-237-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.4 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-237-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.5 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-237-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-237-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-237-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 81 dB como mucho.

- **Requisito:** P-237-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-237-R29, lo pide el cliente.
- **Ensayo:** no tiene.

### 8.6 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-237-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-237 Piezas]].

### 9.3 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-237-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.4 Coste de materiales

Tiene un tope de 12 €. Las piezas, en [[P-237 Piezas]].

- **Requisito:** P-237-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.5 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.6 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-237-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-237-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Resultados

Están en [[P-237 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-237-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.6 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-237-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

## 11. Puntos abiertos

- **H-24**, corregir: La cantidad de «Carcasa inferior» no coincide (P-237-R32). ¿Se corrige la lista o el diseño?
- **H-06**, observación: El manual redondea el dato de R-08 (P-237-R08). ¿Se pone el valor exacto en el manual?
- **H-07**, observación: El manual redondea el dato de R-09 (P-237-R09). ¿Se pone el valor exacto en el manual?
- **H-11**, observación: El precio de «Casquillo de bronce» está sin confirmar (P-237-R17). ¿Quién pide una oferta nueva?
- **H-21**, observación: El precio de «Varistor» está sin confirmar (P-237-R27). ¿Quién pide una oferta nueva?
- **H-23**, observación: El precio de «Relé de 12 V» está sin confirmar (P-237-R30). ¿Quién pide una oferta nueva?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
