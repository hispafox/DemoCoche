---
tipo: diseño
proyecto: P-225
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-225 Diseño base

Proyecto: [[P-225 Aspiradora de trineo]]

## 1. Objeto

Una aspiradora de trineo con bolsa. El cable se recoge solo.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 800 W | P-225-R13 |
| Masa máxima | 5,2 kg | P-225-R01 |
| Ruido máximo a un metro | 75 dB | P-225-R26 |
| Vida del mecanismo | 12.000 ciclos | P-225-R07 |
| Coste de materiales, como mucho | 61 € | P-225-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Motor] --> B3[Bolsa y filtros] --> B4[Tubo y cepillo]
```

Lo que hace quien lo usa:

- Regular la potencia.
- Recoger el cable con el pie.
- Ver el aviso de bolsa llena.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-225-R08, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Duración del mecanismo

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-225-R07, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.4 Fuerza sobre la tapa, soporte interior y tornillos de cierre

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-225-R03, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-225-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-225-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.5 Masa y caída

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 5,2 kg como mucho.

- **Requisito:** P-225-R01, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-225-R02, lo pide el cliente.
- **Ensayo:** tiene.

### 4.6 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-225-R05, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.4 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-225-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.5 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-225-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.6 Calor en la habitación y caja de control

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-225-R10, lo pide el cliente.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-225-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Toma de tierra y filtrado

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-225-R16, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-225-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-225-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Consumo y consumo en reposo

A plena carga no pasa de 800 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-225-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-225-R14, lo pide el cliente.
- **Ensayo:** tiene.

### 6.4 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.5 Alimentación del control y red baja

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-225-R17, es una decisión de diseño.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-225-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-225-R15, está por seguridad.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Bloqueo y pruebas del programa

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-225-R22, está por seguridad.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-225-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.2 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-225-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.4 Respuesta y medida de temperatura

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-225-R21, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-225-R24, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 75 dB como mucho.

- **Requisito:** P-225-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Goteo y vibración

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-225-R28, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-225-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-225-R27, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-225-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-225-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.4 Coste de materiales

Tiene un tope de 61 €. Las piezas, en [[P-225 Piezas]].

- **Requisito:** P-225-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Marcado y número de serie

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-225-R34, lo pide Calidad.
- **Ensayo:** tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-225-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Resultados

Están en [[P-225 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-225-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-12**, corregir: El plano y R-22 no dicen lo mismo (P-225-R22). ¿Cuál de los dos manda?
- **H-08**, observación: El manual redondea el dato de R-18 (P-225-R18). ¿Se pone el valor exacto en el manual?
- **H-10**, observación: El manual redondea el dato de R-20 (P-225-R20). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
