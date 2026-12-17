---
tipo: diseño
proyecto: P-208
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-208 Diseño base

Proyecto: [[P-208 Amasadora planetaria]]

## 1. Objeto

Una amasadora de sobremesa. El gancho gira sobre sí mismo y alrededor del bol, para llegar a toda la masa.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1000 W | P-208-R13 |
| Masa máxima | 8,6 kg | P-208-R01 |
| Ruido máximo a un metro | 74 dB | P-208-R26 |
| Vida del mecanismo | 10.000 ciclos | P-208-R07 |
| Coste de materiales, como mucho | 121 € | P-208-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Motor] --> B2[Reductora] --> B3[Engranaje planetario] --> B4[Gancho y bol]
```

Lo que hace quien lo usa:

- Elegir entre seis velocidades.
- Cambiar gancho, pala o varillas.
- Levantar el cabezal: se para.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa, soporte interior, tornillos de cierre, duración del mecanismo y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 8,6 kg como mucho.

- **Requisito:** P-208-R01, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-208-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-208-R06, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 10.000 ciclos de uso.

- **Requisito:** P-208-R07, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-208-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-208-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.3 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-208-R02, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-208-R03, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-208-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.3 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-208-R09, está por seguridad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 5.4 Calor en la habitación y puesta en marcha

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-208-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-208-R12, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Consumo y consumo en reposo

A plena carga no pasa de 1000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-208-R13, lo pide el cliente.
- **Ensayo:** tiene.

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-208-R14, lo pide el cliente.
- **Ensayo:** tiene.

### 6.3 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-208-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-208-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Aislamiento y alimentación del control

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-208-R15, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-208-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Toma de tierra y pistas de potencia

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-208-R16, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-208-R19, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Registro y medida de temperatura

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-208-R23, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-208-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Respuesta y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-208-R21, lo pide el cliente.
- **Ensayo:** no tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-208-R25, lo pide Calidad.
- **Ensayo:** no tiene.

### 7.3 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-208-R22, está por seguridad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Ruido y goteo

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 74 dB como mucho.

- **Requisito:** P-208-R26, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-208-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-208-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-208-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Coste de materiales

Tiene un tope de 121 €. Las piezas, en [[P-208 Piezas]].

- **Requisito:** P-208-R31, lo pide el cliente.
- **Ensayo:** no tiene.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-208-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-208-R30, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-208-R35, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.3 Resultados

Están en [[P-208 Ensayos]].

### 10.4 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-208-R33, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.5 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-208-R34, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-10**, corregir: R-10 cumple con un margen del 4,8 % (P-208-R10). ¿Basta ese margen con el producto envejecido?
- **H-12**, corregir: R-12 no dice en qué condiciones se mide (P-208-R12). ¿En qué condiciones se da por bueno?
- **H-17**, corregir: Falta la tolerancia de «Carcasa inferior» (P-208-R20). ¿Qué tolerancia admite el montaje?
- **H-23**, corregir: R-31 no dice en qué condiciones se mide (P-208-R31). ¿En qué condiciones se da por bueno?
- **H-07**, observación: El manual redondea el dato de R-04 (P-208-R04). ¿Se pone el valor exacto en el manual?
- **H-09**, observación: «Caja de cartón» depende de un solo proveedor (P-208-R09). ¿Se busca una segunda fuente?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
