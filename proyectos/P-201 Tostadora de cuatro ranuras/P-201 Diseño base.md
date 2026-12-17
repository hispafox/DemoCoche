---
tipo: diseño
proyecto: P-201
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-201 Diseño base

Proyecto: [[P-201 Tostadora de cuatro ranuras]]

## 1. Objeto

Una tostadora con dos carros de dos ranuras cada uno. Cada carro tiene su mando, y se puede usar uno solo.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1600 W | P-201-R13 |
| Masa máxima | 2,6 kg | P-201-R01 |
| Ruido máximo a un metro | 55 dB | P-201-R26 |
| Vida del mecanismo | 10.000 ciclos | P-201-R07 |
| Coste de materiales, como mucho | 27 € | P-201-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Relé de cada carro] --> B3[Resistencias] --> B4[Rebanadas]
```

Lo que hace quien lo usa:

- Elegir el tostado de cada carro.
- Tostar por una cara.
- Cancelar un carro sin parar el otro.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída, piezas que se mueven y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-201-R02, lo pide el cliente.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-201-R05, lo pide fabricación.
- **Ensayo:** no tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-201-R08, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.2 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-201-R03, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.3 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.4 Duración del mecanismo

El muelle y el eje están elegidos para 10.000 ciclos de uso.

- **Requisito:** P-201-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Masa y tornillos de cierre

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 2,6 kg como mucho.

- **Requisito:** P-201-R01, lo pide el cliente.
- **Ensayo:** tiene.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-201-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.6 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-201-R04, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-201-R09, está por seguridad.
- **Ensayo:** no tiene.

### 5.2 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-201-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-201-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.5 Rejillas

El aire entra por abajo y sale por detrás.

### 5.6 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-201-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-201-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-201-R15, está por seguridad.
- **Ensayo:** no tiene.

### 6.3 Consumo, filtrado y red baja

A plena carga no pasa de 1600 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-201-R13, lo pide el cliente.
- **Ensayo:** no tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-201-R18, es una decisión de diseño.
- **Ensayo:** no tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-201-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.4 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-201-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 6.5 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-201-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.6 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-201-R19, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-201-R21, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-201-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.2 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Bloqueo y registro

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-201-R22, está por seguridad.
- **Ensayo:** tiene.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-201-R23, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 7.5 Avisos

Cada fallo tiene su número de parpadeos.

### 7.6 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-201-R24, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Almacén

Se guarda en su caja, en un sitio seco.

### 8.3 Ruido, goteo y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 55 dB como mucho.

- **Requisito:** P-201-R26, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-201-R28, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-201-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-201-R27, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-201-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-201-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.4 Coste de materiales

Tiene un tope de 27 €. Las piezas, en [[P-201 Piezas]].

- **Requisito:** P-201-R31, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-201-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-201 Ensayos]].

### 10.4 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-201-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.5 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-201-R34, lo pide Calidad.
- **Ensayo:** no tiene.

## 11. Puntos abiertos

- **H-02**, corregir: R-02 no dice en qué condiciones se mide (P-201-R02). ¿En qué condiciones se da por bueno?
- **H-06**, corregir: La cantidad de «Arandela dentada M4» no coincide (P-201-R07). ¿Se corrige la lista o el diseño?
- **H-09**, corregir: Falta la tolerancia de «Pulsador» (P-201-R10). ¿Qué tolerancia admite el montaje?
- **H-15**, corregir: El plano y R-17 no dicen lo mismo (P-201-R17). ¿Cuál de los dos manda?
- **H-16**, corregir: El plano y R-19 no dicen lo mismo (P-201-R19). ¿Cuál de los dos manda?
- **H-20**, corregir: La cantidad de «Fusible térmico» no coincide (P-201-R25). ¿Se corrige la lista o el diseño?
- **H-23**, corregir: No se sabe cómo envejece lo que pide R-30 (P-201-R30). ¿Hace falta medirlo después del ensayo de vida?
- **H-01**, observación: «Conector de cuatro vías» depende de un solo proveedor (P-201-R01). ¿Se busca una segunda fuente?

Hay 4 más sin cerrar en [[P-201 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
