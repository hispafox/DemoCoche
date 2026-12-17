---
tipo: diseño
proyecto: P-232
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-232 Diseño base

Proyecto: [[P-232 Ventilador de techo]]

## 1. Objeto

Un ventilador de techo con luz. Puede girar al revés en invierno, para bajar el aire caliente.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 65 W | P-232-R13 |
| Masa máxima | 6,2 kg | P-232-R01 |
| Ruido máximo a un metro | 48 dB | P-232-R26 |
| Vida del mecanismo | 50.000 ciclos | P-232-R07 |
| Coste de materiales, como mucho | 59 € | P-232-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Motor lento] --> B3[Aspas] --> B4[Luz]
```

Lo que hace quien lo usa:

- Elegir velocidad con el mando.
- Cambiar el sentido.
- Regular la luz.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.2 Masa, caída, fuerza sobre la tapa y piezas que se mueven

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 6,2 kg como mucho.

- **Requisito:** P-232-R01, lo pide el cliente.
- **Ensayo:** no tiene.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-232-R02, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-232-R03, es una decisión de diseño.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-232-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.3 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.4 Tornillos de cierre

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-232-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.5 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-232-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.6 Soporte interior y duración del mecanismo

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-232-R04, es una decisión de diseño.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 50.000 ciclos de uso.

- **Requisito:** P-232-R07, lo pide el cliente.
- **Ensayo:** no tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-232-R10, lo pide el cliente.
- **Ensayo:** tiene.

### 5.2 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-232-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-232-R09, está por seguridad.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 5.6 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-232-R12, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Alimentación del control y filtrado

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-232-R17, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-232-R18, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.2 Toma de tierra

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-232-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.3 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.4 Consumo en reposo, aislamiento y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-232-R14, lo pide el cliente.
- **Ensayo:** no tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-232-R15, está por seguridad.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-232-R19, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.5 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.6 Consumo y red baja

A plena carga no pasa de 65 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-232-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-232-R20, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.3 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-232-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.4 Respuesta, bloqueo y medida de temperatura

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-232-R21, lo pide el cliente.
- **Ensayo:** no tiene.

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-232-R22, está por seguridad.
- **Ensayo:** tiene.

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-232-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.5 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-232-R23, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.2 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-232-R27, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 8.3 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-232-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Ruido y goteo

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 48 dB como mucho.

- **Requisito:** P-232-R26, lo pide el cliente.
- **Ensayo:** no tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-232-R28, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-232-R30, lo pide fabricación.
- **Ensayo:** tiene.

Tiene un tope de 59 €. Las piezas, en [[P-232 Piezas]].

- **Requisito:** P-232-R31, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-232-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Repetibilidad y número de serie

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-232-R33, lo pide Calidad.
- **Ensayo:** no tiene.

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-232-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Resultados

Están en [[P-232 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Cuándo se repite

Si cambia una pieza, se repiten los ensayos de los requisitos que toca.

### 10.6 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-232-R34, lo pide Calidad.
- **Ensayo:** no tiene.

## 11. Puntos abiertos

- **H-01**, bloquea: R-03 no cumple en la muestra M03 (P-232-R03). ¿Ha fallado la muestra, el método o el diseño?
- **H-03**, corregir: No se sabe cómo envejece lo que pide R-08 (P-232-R08). ¿Hace falta medirlo después del ensayo de vida?
- **H-13**, corregir: Falta la tolerancia de «Fusible térmico» (P-232-R25). ¿Qué tolerancia admite el montaje?
- **H-16**, corregir: El plano y R-29 no dicen lo mismo (P-232-R29). ¿Cuál de los dos manda?
- **H-18**, corregir: La cantidad de «Sensor de temperatura» no coincide (P-232-R31). ¿Se corrige la lista o el diseño?
- **H-20**, corregir: El plano y R-32 no dicen lo mismo (P-232-R32). ¿Cuál de los dos manda?
- **H-08**, observación: «Zumbador» depende de un solo proveedor (P-232-R17). ¿Se busca una segunda fuente?
- **H-17**, observación: El manual redondea el dato de R-31 (P-232-R31). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
