---
tipo: diseño
proyecto: P-213
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-213 Diseño base

Proyecto: [[P-213 Plancha de asar]]

## 1. Objeto

Una plancha eléctrica para asar en la mesa, con la superficie en dos zonas que se calientan por separado.

Documento inventado para formación. El proyecto está en fase de idea.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2000 W | P-213-R13 |
| Masa máxima | 3 kg | P-213-R01 |
| Ruido máximo a un metro | 42 dB | P-213-R26 |
| Vida del mecanismo | 8000 ciclos | P-213-R07 |
| Coste de materiales, como mucho | 25 € | P-213-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Dos resistencias] --> B3[Superficie de asado] --> B4[Bandeja de grasa]
```

Lo que hace quien lo usa:

- Elegir la temperatura de cada zona.
- Vaciar la bandeja de grasa.
- Soltar el cable para lavar la plancha.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-213-R02, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.4 Soporte interior y tornillos de cierre

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-213-R04, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-213-R06, lo pide fabricación.
- **Ensayo:** no tiene.

### 4.5 Masa, piezas que se mueven, duración del mecanismo y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 3 kg como mucho.

- **Requisito:** P-213-R01, lo pide el cliente.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-213-R05, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 8000 ciclos de uso.

- **Requisito:** P-213-R07, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

Se acciona con 20 N como mucho.

- **Requisito:** P-213-R08, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

### 4.6 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-213-R03, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Calor en la habitación y puesta en marcha

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-213-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-213-R12, lo pide el cliente.
- **Ensayo:** no tiene.

### 5.4 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-213-R09, está por seguridad.
- **Ensayo:** no tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-213-R11, es una decisión de diseño.
- **Ensayo:** no tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Aislamiento y pistas de potencia

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-213-R15, está por seguridad.
- **Ensayo:** no tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-213-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.3 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.4 Toma de tierra y red baja

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-213-R16, está por seguridad.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-213-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Consumo

A plena carga no pasa de 2000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-213-R13, lo pide el cliente.
- **Ensayo:** tiene.

### 6.6 Consumo en reposo, alimentación del control y filtrado

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-213-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-213-R17, es una decisión de diseño.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-213-R18, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-213-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.2 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-213-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 7.3 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-213-R22, está por seguridad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 7.4 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.5 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-213-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 7.6 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-213-R23, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-213-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Ruido y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 42 dB como mucho.

- **Requisito:** P-213-R26, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-213-R29, lo pide el cliente.
- **Ensayo:** no tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-213-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-213 Piezas]].

### 9.3 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-213-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.5 Coste de materiales

Tiene un tope de 25 €. Las piezas, en [[P-213 Piezas]].

- **Requisito:** P-213-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.6 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-213-R30, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-213-R35, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-213-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.4 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-213-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-01**, corregir: R-01 cumple con un margen del 4 % (P-213-R01). ¿Basta ese margen con el producto envejecido?
- **H-02**, corregir: La cantidad de «Tornillo M4 × 12» no coincide (P-213-R01). ¿Se corrige la lista o el diseño?
- **H-07**, corregir: El plano y R-08 no dicen lo mismo (P-213-R08). ¿Cuál de los dos manda?
- **H-08**, corregir: El plano y R-09 no dicen lo mismo (P-213-R09). ¿Cuál de los dos manda?
- **H-09**, corregir: No se sabe cómo envejece lo que pide R-10 (P-213-R10). ¿Hace falta medirlo después del ensayo de vida?
- **H-10**, corregir: Falta la tolerancia de «Fusible térmico» (P-213-R10). ¿Qué tolerancia admite el montaje?
- **H-11**, corregir: No se sabe cómo envejece lo que pide R-12 (P-213-R12). ¿Hace falta medirlo después del ensayo de vida?
- **H-16**, corregir: No se sabe cómo envejece lo que pide R-20 (P-213-R20). ¿Hace falta medirlo después del ensayo de vida?

Hay 11 más sin cerrar en [[P-213 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
