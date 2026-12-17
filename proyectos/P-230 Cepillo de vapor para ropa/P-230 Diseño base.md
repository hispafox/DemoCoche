---
tipo: diseño
proyecto: P-230
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-230 Diseño base

Proyecto: [[P-230 Cepillo de vapor para ropa]]

## 1. Objeto

Un cepillo que quita arrugas con vapor, sin tabla. El agua se calienta en el mango.

Documento inventado para formación. El proyecto está en fase de diseño.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 1500 W | P-230-R13 |
| Masa máxima | 1,1 kg | P-230-R01 |
| Ruido máximo a un metro | 60 dB | P-230-R26 |
| Vida del mecanismo | 7000 ciclos | P-230-R07 |
| Coste de materiales, como mucho | 18 € | P-230-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Depósito] --> B2[Bomba pequeña] --> B3[Calentador] --> B4[Cabezal]
```

Lo que hace quien lo usa:

- Apretar para soltar vapor.
- Elegir poco o mucho.
- Poner el cepillo para tejidos gruesos.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Fuerza sobre la tapa y piezas que se mueven

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-230-R03, es una decisión de diseño.
- **Ensayo:** no tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-230-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.2 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.3 Tornillos de cierre y duración del mecanismo

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-230-R06, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 7000 ciclos de uso.

- **Requisito:** P-230-R07, lo pide el cliente.
- **Ensayo:** no tiene.

### 4.4 Caída y mando

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-230-R02, lo pide el cliente.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-230-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.5 Paso de cables

Los cables van por un canal del soporte, lejos de las piezas que se mueven.

### 4.6 Masa y soporte interior

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 1,1 kg como mucho.

- **Requisito:** P-230-R01, lo pide el cliente.
- **Ensayo:** cubierto a medias. Se ha hecho con una pieza provisional.

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-230-R04, es una decisión de diseño.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Rejillas

El aire entra por abajo y sale por detrás.

### 5.3 Sitio de los sensores

Uno va junto a la zona de trabajo y otro en la caja de control.

### 5.4 Lo que se toca y calor en la habitación

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-230-R09, está por seguridad.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-230-R10, lo pide el cliente.
- **Ensayo:** no tiene.

### 5.5 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-230-R11, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 5.6 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-230-R12, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo

A plena carga no pasa de 1500 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-230-R13, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 6.2 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-230-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Consumo en reposo

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-230-R14, lo pide el cliente.
- **Ensayo:** no tiene.

### 6.4 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.5 Alimentación del control

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-230-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Aislamiento, toma de tierra, filtrado y red baja

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-230-R15, está por seguridad.
- **Ensayo:** no tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-230-R16, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-230-R18, es una decisión de diseño.
- **Ensayo:** no tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-230-R20, es una decisión de diseño.
- **Ensayo:** no tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.3 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-230-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.4 Respuesta, registro y pruebas del programa

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-230-R21, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-230-R23, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-230-R25, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

### 7.5 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-230-R24, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-230-R28, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Ruido y vibración

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 60 dB como mucho.

- **Requisito:** P-230-R26, lo pide el cliente.
- **Ensayo:** tiene.

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-230-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-230-R27, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-230-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.2 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.3 Piezas críticas

Están marcadas en [[P-230 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Útiles

El montaje se hace con una base que sujeta la carcasa.

### 9.6 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-230-R30, lo pide fabricación.
- **Ensayo:** no tiene.

Tiene un tope de 18 €. Las piezas, en [[P-230 Piezas]].

- **Requisito:** P-230-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-230-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.3 Resultados

Están en [[P-230 Ensayos]].

### 10.4 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.5 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-230-R35, lo pide Calidad.
- **Ensayo:** tiene.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-230-R33, lo pide Calidad.
- **Ensayo:** tiene.

## 11. Puntos abiertos

- **H-03**, corregir: El plano y R-06 no dicen lo mismo (P-230-R06). ¿Cuál de los dos manda?
- **H-04**, corregir: El plano y R-07 no dicen lo mismo (P-230-R07). ¿Cuál de los dos manda?
- **H-07**, corregir: La cantidad de «Sensor de temperatura» no coincide (P-230-R09). ¿Se corrige la lista o el diseño?
- **H-09**, corregir: La cantidad de «Zumbador» no coincide (P-230-R12). ¿Se corrige la lista o el diseño?
- **H-10**, corregir: El plano y R-13 no dicen lo mismo (P-230-R13). ¿Cuál de los dos manda?
- **H-17**, corregir: No se sabe cómo envejece lo que pide R-23 (P-230-R23). ¿Hace falta medirlo después del ensayo de vida?
- **H-05**, observación: El precio de «Soporte de chapa plegada» está sin confirmar (P-230-R07). ¿Quién pide una oferta nueva?
- **H-24**, observación: El precio de «Pulsador» está sin confirmar (P-230-R35). ¿Quién pide una oferta nueva?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
