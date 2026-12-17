---
tipo: diseño
proyecto: P-226
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-226 Diseño base

Proyecto: [[P-226 Robot aspirador]]

## 1. Objeto

Un robot que aspira solo. Va haciendo un plano de la casa y vuelve a su base cuando le queda poca batería.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 45 W | P-226-R13 |
| Masa máxima | 3,6 kg | P-226-R01 |
| Ruido máximo a un metro | 65 dB | P-226-R26 |
| Vida del mecanismo | 15.000 ciclos | P-226-R07 |
| Coste de materiales, como mucho | 118 € | P-226-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Batería] --> B2[Sensores] --> B3[Motores de ruedas y de aspiración] --> B4[Base de carga]
```

Lo que hace quien lo usa:

- Empezar y parar.
- Elegir habitaciones.
- Marcar zonas por las que no pasa.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída, soporte interior, piezas que se mueven y tornillos de cierre

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-226-R02, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-226-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-226-R05, lo pide fabricación.
- **Ensayo:** no tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-226-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-226-R08, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 4.4 Duración del mecanismo

El muelle y el eje están elegidos para 15.000 ciclos de uso.

- **Requisito:** P-226-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-226-R03, es una decisión de diseño.
- **Ensayo:** no tiene.

### 4.6 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 3,6 kg como mucho.

- **Requisito:** P-226-R01, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Calor en la habitación y caja de control

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-226-R10, lo pide el cliente.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-226-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.5 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-226-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.6 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-226-R09, está por seguridad.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo y filtrado

A plena carga no pasa de 45 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-226-R13, lo pide el cliente.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-226-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-226-R15, está por seguridad.
- **Ensayo:** tiene.

### 6.3 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-226-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.4 Consumo en reposo y alimentación del control

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-226-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-226-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Toma de tierra y pistas de potencia

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-226-R16, está por seguridad.
- **Ensayo:** no tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-226-R19, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-226-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-226-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-226-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.4 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-226-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.5 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-226-R22, está por seguridad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-226-R29, lo pide el cliente.
- **Ensayo:** no tiene.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Transporte

La caja se puede apilar.

### 8.5 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-226-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Ruido y corrosión

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 65 dB como mucho.

- **Requisito:** P-226-R26, lo pide el cliente.
- **Ensayo:** no tiene.

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-226-R27, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje y tornillería

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-226-R30, lo pide fabricación.
- **Ensayo:** tiene.

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-226-R32, lo pide fabricación.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Piezas críticas

Están marcadas en [[P-226 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Coste de materiales

Tiene un tope de 118 €. Las piezas, en [[P-226 Piezas]].

- **Requisito:** P-226-R31, lo pide el cliente.
- **Ensayo:** no tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad y número de serie

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-226-R33, lo pide Calidad.
- **Ensayo:** tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-226-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-226 Ensayos]].

### 10.4 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-226-R34, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-01**, corregir: R-02 no dice en qué condiciones se mide (P-226-R02). ¿En qué condiciones se da por bueno?
- **H-05**, corregir: La cantidad de «Casquillo de bronce» no coincide (P-226-R13). ¿Se corrige la lista o el diseño?
- **H-07**, corregir: No se sabe cómo envejece lo que pide R-14 (P-226-R14). ¿Hace falta medirlo después del ensayo de vida?
- **H-09**, corregir: R-16 no dice en qué condiciones se mide (P-226-R16). ¿En qué condiciones se da por bueno?
- **H-12**, corregir: Falta la tolerancia de «Mazo de cables interno» (P-226-R22). ¿Qué tolerancia admite el montaje?
- **H-13**, corregir: No se sabe cómo envejece lo que pide R-23 (P-226-R23). ¿Hace falta medirlo después del ensayo de vida?
- **H-19**, corregir: No se sabe cómo envejece lo que pide R-33 (P-226-R33). ¿Hace falta medirlo después del ensayo de vida?
- **H-21**, corregir: Falta la tolerancia de «Eje de acero de 6 mm» (P-226-R35). ¿Qué tolerancia admite el montaje?

Hay 5 más sin cerrar en [[P-226 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
