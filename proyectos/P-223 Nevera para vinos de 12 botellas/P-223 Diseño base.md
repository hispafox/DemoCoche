---
tipo: diseño
proyecto: P-223
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-223 Diseño base

Proyecto: [[P-223 Nevera para vinos de 12 botellas]]

## 1. Objeto

Una nevera pequeña para 12 botellas. Enfría sin compresor, para no mover el vino.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 70 W | P-223-R13 |
| Masa máxima | 14,2 kg | P-223-R01 |
| Ruido máximo a un metro | 38 dB | P-223-R26 |
| Vida del mecanismo | 50.000 ciclos | P-223-R07 |
| Coste de materiales, como mucho | 95 € | P-223-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Célula de frío] --> B2[Ventiladores] --> B3[Interior para 12 botellas] --> B4[Sensor de temperatura]
```

Lo que hace quien lo usa:

- Elegir la temperatura.
- Encender la luz interior.
- Oír el aviso de puerta abierta.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Caída, fuerza sobre la tapa, soporte interior y tornillos de cierre

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-223-R02, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-223-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-223-R04, es una decisión de diseño.
- **Ensayo:** no tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-223-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.4 Base

Cuatro pies de goma dejan el equipo separado de la mesa.

### 4.5 Masa, duración del mecanismo y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 14,2 kg como mucho.

- **Requisito:** P-223-R01, lo pide el cliente.
- **Ensayo:** no tiene.

El muelle y el eje están elegidos para 50.000 ciclos de uso.

- **Requisito:** P-223-R07, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-223-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.6 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-223-R05, lo pide fabricación.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-223-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Rejillas

El aire entra por abajo y sale por detrás.

### 5.4 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-223-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.5 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.6 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-223-R09, está por seguridad.
- **Ensayo:** no tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-223-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Consumo

A plena carga no pasa de 70 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-223-R13, lo pide el cliente.
- **Ensayo:** no tiene.

### 6.3 Toma de tierra y red baja

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-223-R16, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-223-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-223-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.6 Consumo en reposo, aislamiento, filtrado y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-223-R14, lo pide el cliente.
- **Ensayo:** tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-223-R15, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-223-R18, es una decisión de diseño.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-223-R19, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-223-R23, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-223-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.4 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-223-R25, lo pide Calidad.
- **Ensayo:** no tiene.

### 7.5 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-223-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-223-R22, está por seguridad.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Almacén

Se guarda en su caja, en un sitio seco.

### 8.3 Ruido y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 38 dB como mucho.

- **Requisito:** P-223-R26, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-223-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Transporte

La caja se puede apilar.

### 8.5 Polvo

Las rejillas se limpian sin abrir el equipo.

### 8.6 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-223-R27, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-223-R28, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-223 Piezas]].

### 9.3 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-223-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Coste de materiales

Tiene un tope de 95 €. Las piezas, en [[P-223 Piezas]].

- **Requisito:** P-223-R31, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 9.6 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-223-R30, lo pide fabricación.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-223-R34, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-223 Ensayos]].

### 10.4 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-223-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-223-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-01**, corregir: La cantidad de «Soporte de chapa plegada» no coincide (P-223-R02). ¿Se corrige la lista o el diseño?
- **H-10**, corregir: La cantidad de «Casquillo de bronce» no coincide (P-223-R16). ¿Se corrige la lista o el diseño?
- **H-15**, corregir: La cantidad de «Placa de control» no coincide (P-223-R20). ¿Se corrige la lista o el diseño?
- **H-17**, corregir: Falta la tolerancia de «Fusible térmico» (P-223-R25). ¿Qué tolerancia admite el montaje?
- **H-21**, corregir: R-30 no dice en qué condiciones se mide (P-223-R30). ¿En qué condiciones se da por bueno?
- **H-22**, corregir: La cantidad de «Zumbador» no coincide (P-223-R30). ¿Se corrige la lista o el diseño?
- **H-23**, corregir: El plano y R-33 no dicen lo mismo (P-223-R33). ¿Cuál de los dos manda?
- **H-02**, observación: «Junta tórica» depende de un solo proveedor (P-223-R03). ¿Se busca una segunda fuente?

Hay 4 más sin cerrar en [[P-223 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
