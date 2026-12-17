---
tipo: diseño
proyecto: P-240
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-240 Diseño base

Proyecto: [[P-240 Báscula de cocina]]

## 1. Objeto

Una báscula de cocina plana. Cuatro sensores miden el peso y la pantalla lo enseña.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1 W | P-240-R13 |
| Masa máxima | 0,7 kg | P-240-R01 |
| Ruido máximo a un metro | 20 dB | P-240-R26 |
| Vida del mecanismo | 30.000 ciclos | P-240-R07 |
| Coste de materiales, como mucho | 8 € | P-240-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Plato] --> B2[Cuatro sensores de peso] --> B3[Placa de control] --> B4[Pantalla]
```

Lo que hace quien lo usa:

- Pesar.
- Poner a cero con el recipiente encima.
- Cambiar de unidad.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-240-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Masa, fuerza sobre la tapa y duración del mecanismo

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 0,7 kg como mucho.

- **Requisito:** P-240-R01, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-240-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 30.000 ciclos de uso.

- **Requisito:** P-240-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Caída y soporte interior

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-240-R02, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-240-R04, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.4 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-240-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.6 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-240-R05, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca, calor en la habitación y puesta en marcha

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-240-R09, está por seguridad.
- **Ensayo:** no tiene.

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-240-R10, lo pide el cliente.
- **Ensayo:** no tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-240-R12, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 5.2 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.3 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-240-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo

A plena carga no pasa de 1 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-240-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 6.2 Aislamiento y filtrado

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-240-R15, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-240-R18, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

### 6.3 Consumo en reposo y red baja

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-240-R14, lo pide el cliente.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-240-R20, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 6.4 Toma de tierra y pistas de potencia

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-240-R16, está por seguridad.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-240-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.6 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-240-R17, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-240-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-240-R25, lo pide Calidad.
- **Ensayo:** no tiene.

### 7.3 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.4 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-240-R21, lo pide el cliente.
- **Ensayo:** no tiene.

### 7.5 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-240-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-240-R22, está por seguridad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido y corrosión

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 20 dB como mucho.

- **Requisito:** P-240-R26, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-240-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-240-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-240-R28, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-240 Piezas]].

### 9.3 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.4 Útiles

El montaje se hace con una base que sujeta la carcasa.

### 9.5 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-240-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.6 Coste de materiales y tornillería

Tiene un tope de 8 €. Las piezas, en [[P-240 Piezas]].

- **Requisito:** P-240-R31, lo pide el cliente.
- **Ensayo:** tiene.

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-240-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Resultados

Están en [[P-240 Ensayos]].

### 10.3 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.4 Marcado y número de serie

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-240-R34, lo pide Calidad.
- **Ensayo:** tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-240-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 10.5 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-240-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-03**, corregir: R-08 cumple con un margen del 5,9 % (P-240-R08). ¿Basta ese margen con el producto envejecido?
- **H-06**, corregir: R-14 cumple con un margen del 2 % (P-240-R14). ¿Basta ese margen con el producto envejecido?
- **H-12**, corregir: R-24 no dice en qué condiciones se mide (P-240-R24). ¿En qué condiciones se da por bueno?
- **H-13**, corregir: R-26 cumple con un margen del 3,9 % (P-240-R26). ¿Basta ese margen con el producto envejecido?
- **H-14**, corregir: El plano y R-26 no dicen lo mismo (P-240-R26). ¿Cuál de los dos manda?
- **H-17**, corregir: R-32 no dice en qué condiciones se mide (P-240-R32). ¿En qué condiciones se da por bueno?
- **H-01**, observación: El manual redondea el dato de R-03 (P-240-R03). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
