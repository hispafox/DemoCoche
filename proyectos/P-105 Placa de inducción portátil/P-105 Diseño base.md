---
tipo: diseño
proyecto: P-105
departamento: Todos
version: 1
original: material/CLING-datos-ejemplo.xlsx
---

# P-105 Diseño base

Proyecto: [[P-105 Placa de inducción portátil]]

## 1. Objeto

Una placa de inducción de un solo fuego que se lleva de un sitio a otro. Una bobina calienta el fondo de la olla, y el cristal se calienta solo por contacto.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2000 W | P-105-R13 |
| Masa máxima | 2,9 kg | P-105-R01 |
| Ruido máximo a un metro | 50 dB | P-105-R26 |
| Vida del mecanismo | 20.000 ciclos | P-105-R07 |
| Coste de materiales, como mucho | 58 € | P-105-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Etapa de potencia] --> B3[Bobina] --> B4[Olla]
```

Lo que hace quien lo usa:

- Elegir potencia.
- Poner un temporizador.
- Quitar la olla: se apaga sola.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa y duración del mecanismo

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 2,9 kg como mucho.

- **Requisito:** P-105-R01, lo pide el cliente.

El muelle y el eje están elegidos para 20.000 ciclos de uso.

- **Requisito:** P-105-R07, lo pide el cliente.

### 4.2 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-105-R02, lo pide el cliente.

Se acciona con 20 N como mucho.

- **Requisito:** P-105-R08, lo pide el cliente.

### 4.3 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-105-R03, es una decisión de diseño.

### 4.4 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-105-R04, es una decisión de diseño.

### 4.5 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-105-R05, lo pide fabricación.

### 4.6 Tornillos de cierre

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-105-R06, lo pide fabricación.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-105-R09, está por seguridad.

### 5.2 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-105-R10, lo pide el cliente.

### 5.3 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-105-R11, es una decisión de diseño.

### 5.4 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-105-R12, lo pide el cliente.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo y pistas de potencia

A plena carga no pasa de 2000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-105-R13, lo pide el cliente.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-105-R19, es una decisión de diseño.

### 6.2 Consumo en reposo y red baja

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-105-R14, lo pide el cliente.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-105-R20, es una decisión de diseño.

### 6.3 Aislamiento

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-105-R15, está por seguridad.

### 6.4 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-105-R16, está por seguridad.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-105-R17, es una decisión de diseño.

### 6.6 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-105-R18, es una decisión de diseño.

## 7. Software

Responde [[Software]].

### 7.1 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-105-R21, lo pide el cliente.

### 7.2 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-105-R22, está por seguridad.

### 7.3 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-105-R23, lo pide el cliente.

### 7.4 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-105-R24, lo pide el cliente.

### 7.5 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-105-R25, lo pide Calidad.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 50 dB como mucho.

- **Requisito:** P-105-R26, lo pide el cliente.

### 8.2 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-105-R27, lo pide el cliente.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-105-R28, lo pide el cliente.

### 8.4 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-105-R29, lo pide el cliente.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-105-R30, lo pide fabricación.

### 9.2 Coste de materiales

Tiene un tope de 58 €. Las piezas, en [[P-105 Piezas]].

- **Requisito:** P-105-R31, lo pide el cliente.

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-105-R32, lo pide fabricación.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-105-R33, lo pide Calidad.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-105-R34, lo pide Calidad.

### 10.3 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-105-R35, lo pide Calidad.

## 11. Puntos abiertos

- **H-123**, bloquea: Falta decir con qué se mide (P-105-R06).
- **H-103**, corregir: Falta decir con qué se mide (P-105-R18).
- **H-104**, corregir: Falta decir con qué se mide (P-105-R23).
- **H-105**, corregir: El margen parece justo para el uso previsto (P-105-R35).
- **H-107**, corregir: El margen parece justo para el uso previsto (P-105-R11).
- **H-109**, corregir: Falta decir con qué se mide (P-105-R32).
- **H-110**, corregir: El valor del plano y el del requisito no coinciden (P-105-R17).
- **H-119**, corregir: Falta decir con qué se mide (P-105-R18).

Hay 12 más sin cerrar en [[P-105 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
