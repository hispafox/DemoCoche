---
tipo: diseño
proyecto: P-205
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-205 Diseño base

Proyecto: [[P-205 Molinillo de café]]

## 1. Objeto

Un molinillo de muelas. El motor gira despacio para no calentar el café, y la separación de las muelas decide lo fino que sale.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 150 W | P-205-R13 |
| Masa máxima | 1,1 kg | P-205-R01 |
| Ruido máximo a un metro | 82 dB | P-205-R26 |
| Vida del mecanismo | 8000 ciclos | P-205-R07 |
| Coste de materiales, como mucho | 14 € | P-205-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Tolva] --> B2[Muelas] --> B3[Motor] --> B4[Recipiente]
```

Lo que hace quien lo usa:

- Elegir la molienda.
- Elegir la cantidad por tiempo.
- Desmontar la muela de arriba para limpiar.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-205-R02, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Soporte interior y duración del mecanismo

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-205-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 8000 ciclos de uso.

- **Requisito:** P-205-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.4 Masa, fuerza sobre la tapa y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,1 kg como mucho.

- **Requisito:** P-205-R01, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-205-R03, es una decisión de diseño.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-205-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Piezas que se mueven y tornillos de cierre

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-205-R05, lo pide fabricación.
- **Ensayo:** tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-205-R06, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-205-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.2 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-205-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Caja de control y puesta en marcha

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-205-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

El equipo está a punto antes de 120 s.

- **Requisito:** P-205-R12, lo pide el cliente.
- **Ensayo:** no tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo en reposo y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-205-R14, lo pide el cliente.
- **Ensayo:** no tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-205-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Consumo

A plena carga no pasa de 150 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-205-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 6.3 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-205-R15, está por seguridad.
- **Ensayo:** tiene.

### 6.4 Alimentación del control y red baja

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-205-R17, es una decisión de diseño.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-205-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Toma de tierra y filtrado

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-205-R16, está por seguridad.
- **Ensayo:** no tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-205-R18, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-205-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.2 Bloqueo y registro

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-205-R22, está por seguridad.
- **Ensayo:** no tiene.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-205-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.4 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-205-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.5 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-205-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-205-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-205-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-205-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 82 dB como mucho.

- **Requisito:** P-205-R26, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-205 Piezas]].

### 9.3 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.4 Útiles

El montaje se hace con una base que sujeta la carcasa.

### 9.5 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-205-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.6 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-205-R30, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Tiene un tope de 14 €. Las piezas, en [[P-205 Piezas]].

- **Requisito:** P-205-R31, lo pide el cliente.
- **Ensayo:** no tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-205-R35, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-205 Ensayos]].

### 10.4 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-205-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.5 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-205-R33, lo pide Calidad.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 11. Puntos abiertos

- **H-08**, corregir: El plano y R-24 no dicen lo mismo (P-205-R24). ¿Cuál de los dos manda?
- **H-09**, corregir: No se sabe cómo envejece lo que pide R-24 (P-205-R24). ¿Hace falta medirlo después del ensayo de vida?
- **H-11**, corregir: No se sabe cómo envejece lo que pide R-29 (P-205-R29). ¿Hace falta medirlo después del ensayo de vida?
- **H-02**, observación: El precio de «Relé de 12 V» está sin confirmar (P-205-R09). ¿Quién pide una oferta nueva?
- **H-07**, observación: El precio de «Cable de red con clavija» está sin confirmar (P-205-R20). ¿Quién pide una oferta nueva?
- **H-14**, observación: El precio de «Placa de control» está sin confirmar (P-205-R34). ¿Quién pide una oferta nueva?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
