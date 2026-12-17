---
tipo: diseño
proyecto: P-206
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-206 Diseño base

Proyecto: [[P-206 Batidora de mano]]

## 1. Objeto

Una batidora de mano con el brazo desmontable. El motor va en el mango y el giro baja por un eje hasta las cuchillas.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 800 W | P-206-R13 |
| Masa máxima | 1,2 kg | P-206-R01 |
| Ruido máximo a un metro | 79 dB | P-206-R26 |
| Vida del mecanismo | 9000 ciclos | P-206-R07 |
| Coste de materiales, como mucho | 17 € | P-206-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Motor en el mango] --> B3[Eje] --> B4[Cuchillas]
```

Lo que hace quien lo usa:

- Apretar el botón: al soltarlo, se para.
- Elegir velocidad normal o rápida.
- Soltar el brazo para lavarlo.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Soporte interior, piezas que se mueven y tornillos de cierre

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-206-R04, es una decisión de diseño.
- **Ensayo:** hecho.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-206-R05, lo pide fabricación.
- **Ensayo:** hecho.

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-206-R06, lo pide fabricación.
- **Ensayo:** hecho.

### 4.2 Duración del mecanismo

El muelle y el eje están elegidos para 9000 ciclos de uso.

- **Requisito:** P-206-R07, lo pide el cliente.
- **Ensayo:** sin hacer.

### 4.3 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-206-R03, es una decisión de diseño.
- **Ensayo:** hecho.

### 4.4 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,2 kg como mucho.

- **Requisito:** P-206-R01, lo pide el cliente.
- **Ensayo:** hecho.

### 4.5 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-206-R02, lo pide el cliente.
- **Ensayo:** hecho.

Se acciona con 20 N como mucho.

- **Requisito:** P-206-R08, lo pide el cliente.
- **Ensayo:** hecho.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca y puesta en marcha

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-206-R09, está por seguridad.
- **Ensayo:** hecho.

El equipo está a punto antes de 120 s.

- **Requisito:** P-206-R12, lo pide el cliente.
- **Ensayo:** hecho.

### 5.2 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.5 Calor en la habitación y caja de control

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-206-R10, lo pide el cliente.
- **Ensayo:** hecho.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-206-R11, es una decisión de diseño.
- **Ensayo:** hecho.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo

A plena carga no pasa de 800 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-206-R13, lo pide el cliente.
- **Ensayo:** hecho.

### 6.2 Aislamiento, toma de tierra, filtrado y pistas de potencia

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-206-R15, está por seguridad.
- **Ensayo:** sin hacer.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-206-R16, está por seguridad.
- **Ensayo:** hecho.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-206-R18, es una decisión de diseño.
- **Ensayo:** hecho.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-206-R19, es una decisión de diseño.
- **Ensayo:** hecho.

### 6.3 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-206-R17, es una decisión de diseño.
- **Ensayo:** hecho.

### 6.4 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.5 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-206-R14, lo pide el cliente.
- **Ensayo:** hecho.

### 6.6 Red baja

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-206-R20, es una decisión de diseño.
- **Ensayo:** hecho.

## 7. Software

Responde [[Software]].

### 7.1 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-206-R22, está por seguridad.
- **Ensayo:** hecho.

### 7.2 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Respuesta y registro

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-206-R21, lo pide el cliente.
- **Ensayo:** hecho.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-206-R23, lo pide el cliente.
- **Ensayo:** sin hacer.

### 7.5 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-206-R24, lo pide el cliente.
- **Ensayo:** sin hacer.

### 7.6 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-206-R25, lo pide Calidad.
- **Ensayo:** hecho.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Goteo y vibración

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-206-R28, lo pide el cliente.
- **Ensayo:** hecho.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-206-R29, lo pide el cliente.
- **Ensayo:** hecho.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Ruido y corrosión

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 79 dB como mucho.

- **Requisito:** P-206-R26, lo pide el cliente.
- **Ensayo:** hecho.

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-206-R27, lo pide el cliente.
- **Ensayo:** hecho.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Coste de materiales

Tiene un tope de 17 €. Las piezas, en [[P-206 Piezas]].

- **Requisito:** P-206-R31, lo pide el cliente.
- **Ensayo:** hecho.

### 9.2 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-206-R30, lo pide fabricación.
- **Ensayo:** hecho.

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-206-R32, lo pide fabricación.
- **Ensayo:** sin hacer.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-206-R35, lo pide Calidad.
- **Ensayo:** sin hacer.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-206 Ensayos]].

### 10.4 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-206-R34, lo pide Calidad.
- **Ensayo:** sin hacer.

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-206-R33, lo pide Calidad.
- **Ensayo:** hecho.

## 11. Puntos abiertos

- **H-01**, corregir: No se sabe cómo envejece lo que pide R-06 (P-206-R06). ¿Hace falta medirlo después del ensayo de vida?
- **H-06**, corregir: Falta la tolerancia de «Soporte de chapa plegada» (P-206-R21). ¿Qué tolerancia admite el montaje?
- **H-09**, corregir: Falta la tolerancia de «Condensador electrolítico» (P-206-R27). ¿Qué tolerancia admite el montaje?
- **H-10**, corregir: R-27 no dice en qué condiciones se mide (P-206-R27). ¿En qué condiciones se da por bueno?
- **H-12**, corregir: Falta la tolerancia de «Diodo rectificador» (P-206-R30). ¿Qué tolerancia admite el montaje?
- **H-13**, corregir: No se sabe cómo envejece lo que pide R-30 (P-206-R30). ¿Hace falta medirlo después del ensayo de vida?
- **H-15**, corregir: R-34 no dice en qué condiciones se mide (P-206-R34). ¿En qué condiciones se da por bueno?
- **H-03**, observación: El precio de «Pie de goma» está sin confirmar (P-206-R08). ¿Quién pide una oferta nueva?

Hay 3 más sin cerrar en [[P-206 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
