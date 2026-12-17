---
tipo: diseño
proyecto: P-210
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-210 Diseño base

Proyecto: [[P-210 Licuadora lenta]]

## 1. Objeto

Una licuadora que prensa la fruta con un tornillo que gira despacio. El zumo sale por un lado y la pulpa por otro.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 240 W | P-210-R13 |
| Masa máxima | 5,1 kg | P-210-R01 |
| Ruido máximo a un metro | 62 dB | P-210-R26 |
| Vida del mecanismo | 10.000 ciclos | P-210-R07 |
| Coste de materiales, como mucho | 64 € | P-210-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Boca de carga] --> B2[Tornillo prensador] --> B3[Filtro] --> B4[Salidas de zumo y pulpa]
```

Lo que hace quien lo usa:

- Poner en marcha.
- Dar marcha atrás si se atasca.
- Enjuagar entre un zumo y otro.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Piezas que se mueven y duración del mecanismo

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-210-R05, lo pide fabricación.
- **Ensayo:** no tiene.

El muelle y el eje están elegidos para 10.000 ciclos de uso.

- **Requisito:** P-210-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Masa, fuerza sobre la tapa y tornillos de cierre

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 5,1 kg como mucho.

- **Requisito:** P-210-R01, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-210-R03, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-210-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.4 Soporte interior y mando

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-210-R04, es una decisión de diseño.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-210-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-210-R02, lo pide el cliente.
- **Ensayo:** no tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-210-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-210-R09, está por seguridad.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-210-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.5 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.6 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-210-R12, lo pide el cliente.
- **Ensayo:** no tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Aislamiento y alimentación del control

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-210-R15, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-210-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.2 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.3 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-210-R18, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 6.4 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-210-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.5 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-210-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Consumo, consumo en reposo y toma de tierra

A plena carga no pasa de 240 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-210-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-210-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-210-R16, está por seguridad.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Registro y medida de temperatura

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-210-R23, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-210-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-210-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.3 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.4 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.5 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-210-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.6 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-210-R21, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 62 dB como mucho.

- **Requisito:** P-210-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-210-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-210-R27, lo pide el cliente.
- **Ensayo:** no tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-210-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-210-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Piezas críticas

Están marcadas en [[P-210 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Útiles

El montaje se hace con una base que sujeta la carcasa.

### 9.6 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-210-R30, lo pide fabricación.
- **Ensayo:** tiene.

Tiene un tope de 64 €. Las piezas, en [[P-210 Piezas]].

- **Requisito:** P-210-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-210-R34, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 10.3 Resultados

Están en [[P-210 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.6 Repetibilidad y número de serie

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-210-R33, lo pide Calidad.
- **Ensayo:** no tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-210-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 11. Puntos abiertos

- **H-10**, bloquea: No se sabe cómo envejece lo que pide R-16 (P-210-R16). ¿Hace falta medirlo después del ensayo de vida?
- **H-18**, bloquea: R-31 no cumple en la muestra M03 (P-210-R31). ¿Ha fallado la muestra, el método o el diseño?
- **H-03**, corregir: Falta la tolerancia de «Varistor» (P-210-R07). ¿Qué tolerancia admite el montaje?
- **H-05**, corregir: La cantidad de «Fusible térmico» no coincide (P-210-R09). ¿Se corrige la lista o el diseño?
- **H-07**, corregir: Falta la tolerancia de «Etiqueta de características» (P-210-R12). ¿Qué tolerancia admite el montaje?
- **H-11**, corregir: Falta la tolerancia de «Placa de control» (P-210-R18). ¿Qué tolerancia admite el montaje?
- **H-13**, corregir: Falta la tolerancia de «Pie de goma» (P-210-R21). ¿Qué tolerancia admite el montaje?
- **H-14**, corregir: El plano y R-23 no dicen lo mismo (P-210-R23). ¿Cuál de los dos manda?

Hay 8 más sin cerrar en [[P-210 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
