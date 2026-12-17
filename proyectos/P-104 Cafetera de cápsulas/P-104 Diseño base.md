---
tipo: diseño
proyecto: P-104
departamento: Todos
version: 1
original: material/CLING-datos-ejemplo.xlsx
---

# P-104 Diseño base

Proyecto: [[P-104 Cafetera de cápsulas]]

## 1. Objeto

Una cafetera que hace un café con una cápsula. Una bomba empuja el agua por un calentador y la hace pasar por la cápsula.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1350 W | P-104-R13 |
| Masa máxima | 3,1 kg | P-104-R01 |
| Ruido máximo a un metro | 60 dB | P-104-R26 |
| Vida del mecanismo | 12.000 ciclos | P-104-R07 |
| Coste de materiales, como mucho | 52 € | P-104-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Depósito de agua] --> B2[Bomba] --> B3[Calentador] --> B4[Cápsula y taza]
```

Lo que hace quien lo usa:

- Elegir café corto o largo.
- Bajar la palanca para cerrar la cápsula.
- Ver el aviso de depósito vacío.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa y duración del mecanismo

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 3,1 kg como mucho.

- **Requisito:** P-104-R01, lo pide el cliente.

El muelle y el eje están elegidos para 12.000 ciclos de uso.

- **Requisito:** P-104-R07, lo pide el cliente.

### 4.2 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-104-R02, lo pide el cliente.

Se acciona con 20 N como mucho.

- **Requisito:** P-104-R08, lo pide el cliente.

### 4.3 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-104-R03, es una decisión de diseño.

### 4.4 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-104-R04, es una decisión de diseño.

### 4.5 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-104-R05, lo pide fabricación.

### 4.6 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-104-R06, lo pide fabricación.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-104-R09, está por seguridad.

### 5.2 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-104-R10, lo pide el cliente.

### 5.3 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-104-R11, es una decisión de diseño.

### 5.4 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-104-R12, lo pide el cliente.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo y pistas de potencia

A plena carga no pasa de 1350 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-104-R13, lo pide el cliente.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-104-R19, es una decisión de diseño.

### 6.2 Consumo en reposo y red baja

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-104-R14, lo pide el cliente.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-104-R20, es una decisión de diseño.

### 6.3 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-104-R15, está por seguridad.

### 6.4 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-104-R16, está por seguridad.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-104-R17, es una decisión de diseño.

### 6.6 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-104-R18, es una decisión de diseño.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-104-R21, lo pide el cliente.

### 7.2 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-104-R22, está por seguridad.

### 7.3 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-104-R23, lo pide el cliente.

### 7.4 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-104-R24, lo pide el cliente.

### 7.5 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-104-R25, lo pide Calidad.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 60 dB como mucho.

- **Requisito:** P-104-R26, lo pide el cliente.

### 8.2 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-104-R27, lo pide el cliente.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-104-R28, lo pide el cliente.

### 8.4 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-104-R29, lo pide el cliente.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-104-R30, lo pide fabricación.

### 9.2 Coste de materiales

Tiene un tope de 52 €. Las piezas, en [[P-104 Piezas]].

- **Requisito:** P-104-R31, lo pide el cliente.

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-104-R32, lo pide fabricación.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-104-R33, lo pide Calidad.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-104-R34, lo pide Calidad.

### 10.3 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-104-R35, lo pide Calidad.

## 11. Puntos abiertos

- **H-086**, observación: El margen parece justo para el uso previsto (P-104-R25).

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
