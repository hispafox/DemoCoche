---
tipo: diseño
proyecto: P-224
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-224 Diseño base

Proyecto: [[P-224 Aspiradora sin cable]]

## 1. Objeto

Una aspiradora de mano con batería. El aire da vueltas en un depósito y el polvo se queda fuera.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 400 W | P-224-R13 |
| Masa máxima | 2,7 kg | P-224-R01 |
| Ruido máximo a un metro | 78 dB | P-224-R26 |
| Vida del mecanismo | 12.000 ciclos | P-224-R07 |
| Coste de materiales, como mucho | 92 € | P-224-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Batería] --> B2[Motor] --> B3[Depósito con ciclón] --> B4[Cepillo]
```

Lo que hace quien lo usa:

- Apretar para aspirar.
- Elegir más potencia o más duración.
- Vaciar el depósito con un botón.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Soporte interior y piezas que se mueven

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-224-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-224-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 2,7 kg como mucho.

- **Requisito:** P-224-R01, lo pide el cliente.
- **Ensayo:** tiene.

### 4.3 Duración del mecanismo

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-224-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-224-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-224-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.6 Caída y fuerza sobre la tapa

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-224-R02, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-224-R03, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Calor en la habitación y puesta en marcha

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-224-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-224-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.4 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.5 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-224-R09, está por seguridad.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-224-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Consumo en reposo, aislamiento, alimentación del control y filtrado

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-224-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-224-R15, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-224-R17, es una decisión de diseño.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-224-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-224-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-224-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.5 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.6 Consumo y red baja

A plena carga no pasa de 400 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-224-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por encima.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-224-R20, es una decisión de diseño.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-224-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.2 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-224-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.3 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-224-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.4 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-224-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.5 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.6 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-224-R23, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Almacén

Se guarda en su caja, en un sitio seco.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-224-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Transporte

La caja se puede apilar.

### 8.5 Ruido y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 78 dB como mucho.

- **Requisito:** P-224-R26, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-224-R29, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 8.6 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-224-R27, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Coste de materiales

Tiene un tope de 92 €. Las piezas, en [[P-224 Piezas]].

- **Requisito:** P-224-R31, lo pide el cliente.
- **Ensayo:** tiene.

### 9.2 Montaje y tornillería

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-224-R30, lo pide fabricación.
- **Ensayo:** tiene.

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-224-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-224-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-224 Ensayos]].

### 10.4 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-224-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-224-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-15**, corregir: R-15 no dice en qué condiciones se mide (P-224-R15). ¿En qué condiciones se da por bueno?
- **H-16**, corregir: El plano y R-15 no dicen lo mismo (P-224-R15). ¿Cuál de los dos manda?
- **H-20**, corregir: Falta la tolerancia de «Diodo rectificador» (P-224-R21). ¿Qué tolerancia admite el montaje?
- **H-21**, corregir: No se sabe cómo envejece lo que pide R-24 (P-224-R24). ¿Hace falta medirlo después del ensayo de vida?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
