---
tipo: diseño
proyecto: P-234
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-234 Diseño base

Proyecto: [[P-234 Radiador de aceite]]

## 1. Objeto

Un radiador cerrado, lleno de aceite. La resistencia calienta el aceite y el aceite calienta los elementos.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 2000 W | P-234-R13 |
| Masa máxima | 9,1 kg | P-234-R01 |
| Ruido máximo a un metro | 30 dB | P-234-R26 |
| Vida del mecanismo | 15.000 ciclos | P-234-R07 |
| Coste de materiales, como mucho | 41 € | P-234-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Resistencia] --> B3[Aceite] --> B4[Elementos del radiador]
```

Lo que hace quien lo usa:

- Elegir entre tres potencias.
- Elegir la temperatura.
- Programar el encendido.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-234-R04, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 4.2 Piezas que se mueven

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-234-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.3 Masa, caída, fuerza sobre la tapa y tornillos de cierre

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 9,1 kg como mucho.

- **Requisito:** P-234-R01, lo pide el cliente.
- **Ensayo:** tiene.

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-234-R02, lo pide el cliente.
- **Ensayo:** tiene.

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-234-R03, es una decisión de diseño.
- **Ensayo:** tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-234-R06, lo pide fabricación.
- **Ensayo:** tiene.

### 4.4 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Duración del mecanismo y mando

El muelle y el eje están elegidos para 15.000 ciclos de uso.

- **Requisito:** P-234-R07, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-234-R08, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-234-R10, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 5.2 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-234-R12, lo pide el cliente.
- **Ensayo:** tiene.

### 5.3 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.6 Lo que se toca y caja de control

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-234-R09, está por seguridad.
- **Ensayo:** tiene.

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-234-R11, es una decisión de diseño.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.3 Toma de tierra y red baja

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-234-R16, está por seguridad.
- **Ensayo:** tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-234-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

### 6.4 Consumo en reposo, aislamiento, filtrado y pistas de potencia

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-234-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-234-R15, está por seguridad.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-234-R18, es una decisión de diseño.
- **Ensayo:** tiene.

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-234-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.5 Consumo

A plena carga no pasa de 2000 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-234-R13, lo pide el cliente.
- **Ensayo:** tiene.

### 6.6 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-234-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-234-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.3 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.4 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-234-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.5 Registro y pruebas del programa

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-234-R23, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-234-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.6 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-234-R21, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-234-R29, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-234-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-234-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 30 dB como mucho.

- **Requisito:** P-234-R26, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Coste de materiales

Tiene un tope de 41 €. Las piezas, en [[P-234 Piezas]].

- **Requisito:** P-234-R31, lo pide el cliente.
- **Ensayo:** no tiene.

### 9.2 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-234-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-234-R32, lo pide fabricación.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-234-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-234-R33, lo pide Calidad.
- **Ensayo:** tiene.

### 10.4 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-234-R35, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-09**, corregir: El plano y R-14 no dicen lo mismo (P-234-R14). ¿Cuál de los dos manda?
- **H-13**, corregir: No se sabe cómo envejece lo que pide R-19 (P-234-R19). ¿Hace falta medirlo después del ensayo de vida?
- **H-14**, corregir: No se sabe cómo envejece lo que pide R-19 (P-234-R19). ¿Hace falta medirlo después del ensayo de vida?
- **H-17**, corregir: Falta la tolerancia de «Zumbador» (P-234-R24). ¿Qué tolerancia admite el montaje?
- **H-22**, corregir: La cantidad de «Pulsador» no coincide (P-234-R33). ¿Se corrige la lista o el diseño?
- **H-16**, observación: El manual redondea el dato de R-23 (P-234-R23). ¿Se pone el valor exacto en el manual?
- **H-20**, observación: «Resistencia de 1 %» depende de un solo proveedor (P-234-R28). ¿Se busca una segunda fuente?
- **H-24**, observación: «Condensador electrolítico» depende de un solo proveedor (P-234-R35). ¿Se busca una segunda fuente?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
