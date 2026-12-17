---
tipo: diseño
proyecto: P-209
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-209 Diseño base

Proyecto: [[P-209 Exprimidor eléctrico]]

## 1. Objeto

Un exprimidor de cítricos. El cono empieza a girar cuando se aprieta la media naranja, y cambia de sentido en cada pulsación.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 85 W | P-209-R13 |
| Masa máxima | 1,4 kg | P-209-R01 |
| Ruido máximo a un metro | 70 dB | P-209-R26 |
| Vida del mecanismo | 15.000 ciclos | P-209-R07 |
| Coste de materiales, como mucho | 13 € | P-209-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Presión de la mano] --> B2[Motor lento] --> B3[Cono] --> B4[Jarra]
```

Lo que hace quien lo usa:

- Apretar para exprimir.
- Elegir con más o menos pulpa.
- Cerrar el pico para que no gotee.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-209-R08, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Fuerza sobre la tapa, piezas que se mueven y duración del mecanismo

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-209-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-209-R05, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 15.000 ciclos de uso.

- **Requisito:** P-209-R07, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 4.4 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,4 kg como mucho.

- **Requisito:** P-209-R01, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Caída, soporte interior y tornillos de cierre

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-209-R02, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-209-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-209-R06, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Calor en la habitación y puesta en marcha

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-209-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-209-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-209-R09, está por seguridad.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-209-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Toma de tierra y red baja

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-209-R16, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-209-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-209-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-209-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 6.4 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-209-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.6 Consumo, aislamiento y pistas de potencia

A plena carga no pasa de 85 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-209-R13, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-209-R15, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-209-R19, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Bloqueo y medida de temperatura

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-209-R22, está por seguridad.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-209-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 7.2 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Avisos

Cada fallo tiene su número de parpadeos.

### 7.5 Registro y pruebas del programa

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-209-R23, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-209-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.6 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-209-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Almacén

Se guarda en su caja, en un sitio seco.

### 8.3 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 70 dB como mucho.

- **Requisito:** P-209-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Transporte

La caja se puede apilar.

### 8.5 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-209-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-209-R27, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-209-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje, coste de materiales y tornillería

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-209-R30, lo pide fabricación.
- **Ensayo:** tiene.

Tiene un tope de 13 €. Las piezas, en [[P-209 Piezas]].

- **Requisito:** P-209-R31, lo pide el cliente.
- **Ensayo:** tiene.

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-209-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-209-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-209 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Marcado y número de serie

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-209-R34, lo pide Calidad.
- **Ensayo:** tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-209-R35, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-02**, corregir: Falta la tolerancia de «Etiqueta de características» (P-209-R02). ¿Qué tolerancia admite el montaje?
- **H-18**, corregir: Falta la tolerancia de «LED indicador» (P-209-R34). ¿Qué tolerancia admite el montaje?
- **H-19**, corregir: El plano y R-35 no dicen lo mismo (P-209-R35). ¿Cuál de los dos manda?
- **H-20**, corregir: R-35 cumple con un margen del 0 % (P-209-R35). ¿Basta ese margen con el producto envejecido?
- **H-17**, observación: El manual redondea el dato de R-32 (P-209-R32). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
