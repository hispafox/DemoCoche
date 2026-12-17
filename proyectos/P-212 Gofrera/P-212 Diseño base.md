---
tipo: diseño
proyecto: P-212
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-212 Diseño base

Proyecto: [[P-212 Gofrera]]

## 1. Objeto

Una gofrera con dos moldes hondos que se giran para repartir la masa.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1000 W | P-212-R13 |
| Masa máxima | 2,2 kg | P-212-R01 |
| Ruido máximo a un metro | 40 dB | P-212-R26 |
| Vida del mecanismo | 8000 ciclos | P-212-R07 |
| Coste de materiales, como mucho | 18 € | P-212-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Termostato] --> B3[Moldes] --> B4[Bisagra giratoria]
```

Lo que hace quien lo usa:

- Elegir lo tostado.
- Girar los moldes.
- Oír el aviso cuando está hecho.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.2 Duración del mecanismo

El muelle y el eje están elegidos para 8000 ciclos de uso.

- **Requisito:** P-212-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Masa y tornillos de cierre

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 2,2 kg como mucho.

- **Requisito:** P-212-R01, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-212-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.4 Fuerza sobre la tapa, soporte interior y piezas que se mueven

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-212-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-212-R04, es una decisión de diseño.
- **Ensayo:** no tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-212-R05, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 4.5 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-212-R02, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-212-R08, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-212-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 5.2 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-212-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.3 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-212-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-212-R12, lo pide el cliente.
- **Ensayo:** no tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-212-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.2 Alimentación del control y filtrado

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-212-R17, es una decisión de diseño.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-212-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-212-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Consumo y red baja

A plena carga no pasa de 1000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-212-R13, lo pide el cliente.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-212-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.5 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-212-R15, está por seguridad.
- **Ensayo:** no tiene.

### 6.6 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-212-R14, lo pide el cliente.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Respuesta y bloqueo

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-212-R21, lo pide el cliente.
- **Ensayo:** tiene.

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-212-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.3 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-212-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.4 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.5 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-212-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-212-R24, lo pide el cliente.
- **Ensayo:** no tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-212-R27, lo pide el cliente.
- **Ensayo:** no tiene.

### 8.2 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-212-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 40 dB como mucho.

- **Requisito:** P-212-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-212-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-212 Piezas]].

### 9.3 Coste de materiales

Tiene un tope de 18 €. Las piezas, en [[P-212 Piezas]].

- **Requisito:** P-212-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-212-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.5 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.6 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-212-R30, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-212-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Repetibilidad y marcado

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-212-R33, lo pide Calidad.
- **Ensayo:** tiene.

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-212-R34, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-13**, bloquea: No se sabe cómo envejece lo que pide R-22 (P-212-R22). ¿Hace falta medirlo después del ensayo de vida?
- **H-01**, corregir: La cantidad de «Cable de red con clavija» no coincide (P-212-R03). ¿Se corrige la lista o el diseño?
- **H-02**, corregir: R-05 cumple con un margen del 5 % (P-212-R05). ¿Basta ese margen con el producto envejecido?
- **H-08**, corregir: La cantidad de «Soporte de chapa plegada» no coincide (P-212-R11). ¿Se corrige la lista o el diseño?
- **H-11**, corregir: Falta la tolerancia de «Condensador electrolítico» (P-212-R19). ¿Qué tolerancia admite el montaje?
- **H-17**, corregir: El plano y R-28 no dicen lo mismo (P-212-R28). ¿Cuál de los dos manda?
- **H-21**, corregir: El plano y R-31 no dicen lo mismo (P-212-R31). ¿Cuál de los dos manda?
- **H-05**, observación: El manual redondea el dato de R-08 (P-212-R08). ¿Se pone el valor exacto en el manual?

Hay 5 más sin cerrar en [[P-212 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
