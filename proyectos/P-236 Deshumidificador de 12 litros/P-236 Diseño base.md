---
tipo: diseño
proyecto: P-236
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-236 Diseño base

Proyecto: [[P-236 Deshumidificador de 12 litros]]

## 1. Objeto

Un deshumidificador que saca hasta 12 litros al día. Enfría el aire para que suelte el agua y la recoge en un depósito.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 220 W | P-236-R13 |
| Masa máxima | 11,7 kg | P-236-R01 |
| Ruido máximo a un metro | 46 dB | P-236-R26 |
| Vida del mecanismo | 25.000 ciclos | P-236-R07 |
| Coste de materiales, como mucho | 89 € | P-236-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Ventilador] --> B2[Circuito de frío] --> B3[Depósito] --> B4[Aire seco]
```

Lo que hace quien lo usa:

- Elegir la humedad.
- Conectar un tubo para no vaciarlo.
- Ver el aviso de depósito lleno.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.2 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-236-R04, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.3 Masa, caída, duración del mecanismo y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 11,7 kg como mucho.

- **Requisito:** P-236-R01, lo pide el cliente.
- **Ensayo:** tiene.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-236-R02, lo pide el cliente.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 25.000 ciclos de uso.

- **Requisito:** P-236-R07, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-236-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-236-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Fuerza sobre la tapa y tornillos de cierre

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-236-R03, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-236-R06, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-236-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.2 Calor en la habitación y caja de control

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-236-R10, lo pide el cliente.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-236-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-236-R09, está por seguridad.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo en reposo y red baja

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-236-R14, lo pide el cliente.
- **Ensayo:** no tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-236-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.2 Consumo, aislamiento, alimentación del control y pistas de potencia

A plena carga no pasa de 220 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-236-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-236-R15, está por seguridad.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-236-R17, es una decisión de diseño.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-236-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.4 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.5 Toma de tierra y filtrado

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-236-R16, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-236-R18, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

## 7. Software

Responde [[Software]].

### 7.1 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-236-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.2 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-236-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-236-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 7.4 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.5 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-236-R23, lo pide el cliente.
- **Ensayo:** no tiene.

### 7.6 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-236-R22, está por seguridad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-236-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 46 dB como mucho.

- **Requisito:** P-236-R26, lo pide el cliente.
- **Ensayo:** tiene.

### 8.3 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.4 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-236-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-236-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Coste de materiales

Tiene un tope de 89 €. Las piezas, en [[P-236 Piezas]].

- **Requisito:** P-236-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.2 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-236-R30, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

### 9.3 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-236-R32, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-236-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-236-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.4 Resultados

Están en [[P-236 Ensayos]].

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-236-R35, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-03**, corregir: R-02 cumple con un margen del 3,2 % (P-236-R02). ¿Basta ese margen con el producto envejecido?
- **H-09**, corregir: El plano y R-07 no dicen lo mismo (P-236-R07). ¿Cuál de los dos manda?
- **H-13**, corregir: Falta la tolerancia de «Resistencia de 1 %» (P-236-R13). ¿Qué tolerancia admite el montaje?
- **H-16**, corregir: R-15 no dice en qué condiciones se mide (P-236-R15). ¿En qué condiciones se da por bueno?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
