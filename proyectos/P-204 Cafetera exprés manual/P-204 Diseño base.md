---
tipo: diseño
proyecto: P-204
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-204 Diseño base

Proyecto: [[P-204 Cafetera exprés manual]]

## 1. Objeto

Una cafetera exprés en la que se carga el café a mano. La bomba da la presión y un calentador da el agua y el vapor.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1450 W | P-204-R13 |
| Masa máxima | 4,8 kg | P-204-R01 |
| Ruido máximo a un metro | 66 dB | P-204-R26 |
| Vida del mecanismo | 15.000 ciclos | P-204-R07 |
| Coste de materiales, como mucho | 74 € | P-204-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Depósito] --> B2[Bomba] --> B3[Calentador] --> B4[Portafiltro]
```

Lo que hace quien lo usa:

- Hacer uno o dos cafés.
- Sacar vapor para la leche.
- Vaciar la bandeja.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-204-R06, lo pide fabricación.
- **Ensayo:** no tiene.

### 4.2 Caída y duración del mecanismo

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-204-R02, lo pide el cliente.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 15.000 ciclos de uso.

- **Requisito:** P-204-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.4 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-204-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Masa, fuerza sobre la tapa, soporte interior y piezas que se mueven

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 4,8 kg como mucho.

- **Requisito:** P-204-R01, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-204-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-204-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-204-R05, lo pide fabricación.
- **Ensayo:** no tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-204-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.2 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.3 Caja de control y puesta en marcha

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-204-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

El equipo está a punto antes de 120 s.

- **Requisito:** P-204-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-204-R10, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo en reposo, aislamiento y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-204-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-204-R15, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-204-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-204-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Consumo

A plena carga no pasa de 1450 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-204-R13, lo pide el cliente.
- **Ensayo:** tiene.

### 6.4 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-204-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-204-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.6 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-204-R16, está por seguridad.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-204-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Respuesta y registro

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-204-R21, lo pide el cliente.
- **Ensayo:** tiene.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-204-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.5 Avisos

Cada fallo tiene su número de parpadeos.

### 7.6 Bloqueo y pruebas del programa

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-204-R22, está por seguridad.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-204-R25, lo pide Calidad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-204-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 66 dB como mucho.

- **Requisito:** P-204-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Goteo y vibración

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-204-R28, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-204-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-204 Piezas]].

### 9.3 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-204-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.4 Coste de materiales

Tiene un tope de 74 €. Las piezas, en [[P-204 Piezas]].

- **Requisito:** P-204-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.5 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.6 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-204-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Resultados

Están en [[P-204 Ensayos]].

### 10.3 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.4 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.5 Repetibilidad y número de serie

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-204-R33, lo pide Calidad.
- **Ensayo:** tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-204-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.6 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-204-R34, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-04**, corregir: La cantidad de «Carcasa inferior» no coincide (P-204-R06). ¿Se corrige la lista o el diseño?
- **H-05**, corregir: Falta la tolerancia de «Diodo rectificador» (P-204-R07). ¿Qué tolerancia admite el montaje?
- **H-12**, corregir: No se sabe cómo envejece lo que pide R-20 (P-204-R20). ¿Hace falta medirlo después del ensayo de vida?
- **H-20**, corregir: R-35 no dice en qué condiciones se mide (P-204-R35). ¿En qué condiciones se da por bueno?
- **H-13**, observación: El manual redondea el dato de R-21 (P-204-R21). ¿Se pone el valor exacto en el manual?
- **H-16**, observación: El manual redondea el dato de R-24 (P-204-R24). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
