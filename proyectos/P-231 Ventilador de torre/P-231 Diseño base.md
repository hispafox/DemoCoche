---
tipo: diseño
proyecto: P-231
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-231 Diseño base

Proyecto: [[P-231 Ventilador de torre]]

## 1. Objeto

Un ventilador estrecho y alto que gira a los lados.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 45 W | P-231-R13 |
| Masa máxima | 4 kg | P-231-R01 |
| Ruido máximo a un metro | 52 dB | P-231-R26 |
| Vida del mecanismo | 30.000 ciclos | P-231-R07 |
| Coste de materiales, como mucho | 28 € | P-231-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Motor] --> B3[Rodillo de aspas] --> B4[Base giratoria]
```

Lo que hace quien lo usa:

- Elegir velocidad.
- Girar o quedarse quieto.
- Programar el apagado.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa y piezas que se mueven

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 4 kg como mucho.

- **Requisito:** P-231-R01, lo pide el cliente.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-231-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Caída y fuerza sobre la tapa

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-231-R02, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-231-R03, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 4.3 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-231-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-231-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.5 Soporte interior y duración del mecanismo

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-231-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 30.000 ciclos de uso.

- **Requisito:** P-231-R07, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-231-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.2 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-231-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Calor en la habitación y puesta en marcha

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-231-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-231-R12, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Aislamiento, toma de tierra y alimentación del control

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-231-R15, está por seguridad.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-231-R16, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-231-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.3 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-231-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.5 Consumo en reposo y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-231-R14, lo pide el cliente.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-231-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Consumo y red baja

A plena carga no pasa de 45 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-231-R13, lo pide el cliente.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-231-R20, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.3 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-231-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.4 Avisos

Cada fallo tiene su número de parpadeos.

### 7.5 Respuesta y registro

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-231-R21, lo pide el cliente.
- **Ensayo:** tiene.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-231-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Medida de temperatura y pruebas del programa

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-231-R24, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-231-R25, lo pide Calidad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-231-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Ruido y corrosión

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 52 dB como mucho.

- **Requisito:** P-231-R26, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-231-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-231-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-231-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-231-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.4 Piezas críticas

Están marcadas en [[P-231 Piezas]].

### 9.5 Coste de materiales

Tiene un tope de 28 €. Las piezas, en [[P-231 Piezas]].

- **Requisito:** P-231-R31, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-231-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-231-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.4 Resultados

Están en [[P-231 Ensayos]].

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-231-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-22**, corregir: La cantidad de «Caja de cartón» no coincide (P-231-R29). ¿Se corrige la lista o el diseño?
- **H-24**, corregir: R-30 no dice en qué condiciones se mide (P-231-R30). ¿En qué condiciones se da por bueno?
- **H-07**, observación: «Relé de 12 V» depende de un solo proveedor (P-231-R09). ¿Se busca una segunda fuente?
- **H-28**, observación: El manual redondea el dato de R-34 (P-231-R34). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
