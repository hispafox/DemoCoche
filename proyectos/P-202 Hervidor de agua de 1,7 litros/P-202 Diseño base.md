---
tipo: diseño
proyecto: P-202
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-202 Diseño base

Proyecto: [[P-202 Hervidor de agua de 1,7 litros]]

## 1. Objeto

Un hervidor con la jarra separada de la base. La resistencia va debajo del fondo, y un sensor de vapor lo apaga cuando el agua hierve.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2200 W | P-202-R13 |
| Masa máxima | 1,3 kg | P-202-R01 |
| Ruido máximo a un metro | 68 dB | P-202-R26 |
| Vida del mecanismo | 12.000 ciclos | P-202-R07 |
| Coste de materiales, como mucho | 15 € | P-202-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Base con contactos] --> B3[Resistencia] --> B4[Agua]
```

Lo que hace quien lo usa:

- Encender con una palanca.
- Levantar la jarra: se corta la potencia.
- Ver el nivel por la ventana.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa, piezas que se mueven y tornillos de cierre

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,3 kg como mucho.

- **Requisito:** P-202-R01, lo pide el cliente.
- **Ensayo:** no tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-202-R05, lo pide fabricación.
- **Ensayo:** tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-202-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Duración del mecanismo y mando

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-202-R07, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

Se acciona con 20 N como mucho.

- **Requisito:** P-202-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Fuerza sobre la tapa y soporte interior

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-202-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-202-R04, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.4 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-202-R02, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-202-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.2 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.3 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-202-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-202-R11, es una decisión de diseño.
- **Ensayo:** no tiene.

### 5.5 Rejillas

El aire entra por abajo y sale por detrás.

### 5.6 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-202-R09, está por seguridad.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Aislamiento, alimentación del control y red baja

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-202-R15, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-202-R17, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-202-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-202-R14, lo pide el cliente.
- **Ensayo:** tiene.

### 6.3 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.4 Consumo

A plena carga no pasa de 2200 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-202-R13, lo pide el cliente.
- **Ensayo:** tiene.

### 6.5 Toma de tierra y filtrado

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-202-R16, está por seguridad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-202-R18, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 6.6 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-202-R19, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Registro y medida de temperatura

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-202-R23, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-202-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-202-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.5 Bloqueo y pruebas del programa

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-202-R22, está por seguridad.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-202-R25, lo pide Calidad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-202-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 68 dB como mucho.

- **Requisito:** P-202-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-202-R27, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-202-R28, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-202-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Piezas críticas

Están marcadas en [[P-202 Piezas]].

### 9.4 Coste de materiales

Tiene un tope de 15 €. Las piezas, en [[P-202 Piezas]].

- **Requisito:** P-202-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.5 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-202-R32, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-202-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-202-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.4 Resultados

Están en [[P-202 Ensayos]].

### 10.5 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-202-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-01**, corregir: No se sabe cómo envejece lo que pide R-01 (P-202-R01). ¿Hace falta medirlo después del ensayo de vida?
- **H-12**, corregir: No se sabe cómo envejece lo que pide R-18 (P-202-R18). ¿Hace falta medirlo después del ensayo de vida?
- **H-13**, corregir: El plano y R-18 no dicen lo mismo (P-202-R18). ¿Cuál de los dos manda?
- **H-15**, corregir: R-20 no dice en qué condiciones se mide (P-202-R20). ¿En qué condiciones se da por bueno?
- **H-18**, corregir: La cantidad de «Muelle de retorno» no coincide (P-202-R25). ¿Se corrige la lista o el diseño?
- **H-22**, corregir: R-30 no dice en qué condiciones se mide (P-202-R30). ¿En qué condiciones se da por bueno?
- **H-25**, corregir: El plano y R-34 no dicen lo mismo (P-202-R34). ¿Cuál de los dos manda?
- **H-09**, observación: El manual redondea el dato de R-09 (P-202-R09). ¿Se pone el valor exacto en el manual?

Hay 1 más sin cerrar en [[P-202 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
