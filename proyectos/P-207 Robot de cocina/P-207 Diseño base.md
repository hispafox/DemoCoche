---
tipo: diseño
proyecto: P-207
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-207 Diseño base

Proyecto: [[P-207 Robot de cocina]]

## 1. Objeto

Un robot que pesa, corta, remueve y cocina en la misma jarra. El control sigue la receta paso a paso.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1500 W | P-207-R13 |
| Masa máxima | 7,9 kg | P-207-R01 |
| Ruido máximo a un metro | 76 dB | P-207-R26 |
| Vida del mecanismo | 12.000 ciclos | P-207-R07 |
| Coste de materiales, como mucho | 168 € | P-207-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Báscula] --> B2[Motor de cuchillas] --> B3[Calentador de la jarra] --> B4[Pantalla con la receta]
```

Lo que hace quien lo usa:

- Seguir una receta.
- Elegir tiempo, temperatura y velocidad.
- Abrir la tapa: las cuchillas se paran.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída, soporte interior y duración del mecanismo

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-207-R02, lo pide el cliente.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-207-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-207-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 7,9 kg como mucho.

- **Requisito:** P-207-R01, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Piezas que se mueven y mando

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-207-R05, lo pide fabricación.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-207-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Tornillos de cierre

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-207-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.5 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-207-R03, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-207-R09, está por seguridad.
- **Ensayo:** tiene.

### 5.4 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-207-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.5 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-207-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.6 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-207-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-207-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Aislamiento y red baja

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-207-R15, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-207-R20, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 6.3 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-207-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Consumo en reposo y toma de tierra

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-207-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-207-R16, está por seguridad.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-207-R17, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 6.6 Consumo

A plena carga no pasa de 1500 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-207-R13, lo pide el cliente.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-207-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-207-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-207-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.4 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.5 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-207-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.6 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-207-R25, lo pide Calidad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Almacén

Se guarda en su caja, en un sitio seco.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-207-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-207-R27, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Ruido y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 76 dB como mucho.

- **Requisito:** P-207-R26, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-207-R29, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-207-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-207-R30, lo pide fabricación.
- **Ensayo:** tiene.

Tiene un tope de 168 €. Las piezas, en [[P-207 Piezas]].

- **Requisito:** P-207-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Resultados

Están en [[P-207 Ensayos]].

### 10.3 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.4 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.5 Repetibilidad y marcado

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-207-R33, lo pide Calidad.
- **Ensayo:** tiene.

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-207-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.6 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-207-R35, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-03**, corregir: R-04 no dice en qué condiciones se mide (P-207-R04). ¿En qué condiciones se da por bueno?
- **H-04**, corregir: R-05 cumple con un margen del 2,5 % (P-207-R05). ¿Basta ese margen con el producto envejecido?
- **H-14**, corregir: No se sabe cómo envejece lo que pide R-20 (P-207-R20). ¿Hace falta medirlo después del ensayo de vida?
- **H-15**, observación: El manual redondea el dato de R-20 (P-207-R20). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
