---
tipo: diseño
proyecto: P-233
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-233 Diseño base

Proyecto: [[P-233 Calefactor cerámico]]

## 1. Objeto

Un calefactor pequeño. Un ventilador hace pasar el aire por una placa cerámica, que se limita sola cuando se calienta.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2000 W | P-233-R13 |
| Masa máxima | 1,9 kg | P-233-R01 |
| Ruido máximo a un metro | 54 dB | P-233-R26 |
| Vida del mecanismo | 12.000 ciclos | P-233-R07 |
| Coste de materiales, como mucho | 19 € | P-233-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Placa cerámica] --> B3[Ventilador] --> B4[Salida de aire]
```

Lo que hace quien lo usa:

- Elegir potencia.
- Elegir la temperatura de la habitación.
- Si se cae, se apaga.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-233-R03, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 4.2 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-233-R02, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-233-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,9 kg como mucho.

- **Requisito:** P-233-R01, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.5 Soporte interior, piezas que se mueven y duración del mecanismo

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-233-R04, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-233-R05, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-233-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.6 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-233-R06, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-233-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Lo que se toca y puesta en marcha

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-233-R09, está por seguridad.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

El equipo está a punto antes de 120 s.

- **Requisito:** P-233-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.5 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.6 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-233-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo, toma de tierra y red baja

A plena carga no pasa de 2000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-233-R13, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-233-R16, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-233-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-233-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Consumo en reposo y alimentación del control

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-233-R14, lo pide el cliente.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-233-R17, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 6.4 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.5 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.6 Aislamiento y pistas de potencia

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-233-R15, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-233-R19, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-233-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.3 Registro y medida de temperatura

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-233-R23, lo pide el cliente.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-233-R24, lo pide el cliente.
- **Ensayo:** no tiene.

### 7.4 Respuesta y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-233-R21, lo pide el cliente.
- **Ensayo:** no tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-233-R25, lo pide Calidad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 54 dB como mucho.

- **Requisito:** P-233-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Transporte

La caja se puede apilar.

### 8.5 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-233-R27, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-233-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-233-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-233-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.3 Piezas críticas

Están marcadas en [[P-233 Piezas]].

### 9.4 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-233-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.5 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.6 Coste de materiales

Tiene un tope de 19 €. Las piezas, en [[P-233 Piezas]].

- **Requisito:** P-233-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Marcado y número de serie

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-233-R34, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-233-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-233 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-233-R33, lo pide Calidad.
- **Ensayo:** no tiene.

## 11. Puntos abiertos

- **H-01**, corregir: R-01 no dice en qué condiciones se mide (P-233-R01). ¿En qué condiciones se da por bueno?
- **H-02**, corregir: La cantidad de «Microcontrolador de 8 bits» no coincide (P-233-R04). ¿Se corrige la lista o el diseño?
- **H-04**, corregir: R-11 no dice en qué condiciones se mide (P-233-R11). ¿En qué condiciones se da por bueno?
- **H-05**, corregir: La cantidad de «Mazo de cables interno» no coincide (P-233-R13). ¿Se corrige la lista o el diseño?
- **H-09**, corregir: Falta la tolerancia de «Varistor» (P-233-R25). ¿Qué tolerancia admite el montaje?
- **H-03**, observación: «Placa de control» depende de un solo proveedor (P-233-R05). ¿Se busca una segunda fuente?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
