---
tipo: diseño
proyecto: P-216
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-216 Diseño base

Proyecto: [[P-216 Olla de cocción lenta]]

## 1. Objeto

Una olla que cocina muchas horas a baja temperatura. La resistencia rodea el recipiente de cerámica.

Documento inventado para formación. El proyecto está en fase de producción.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 280 W | P-216-R13 |
| Masa máxima | 4,1 kg | P-216-R01 |
| Ruido máximo a un metro | 35 dB | P-216-R26 |
| Vida del mecanismo | 8000 ciclos | P-216-R07 |
| Coste de materiales, como mucho | 29 € | P-216-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Red] --> B2[Resistencia] --> B3[Recipiente de cerámica] --> B4[Sensor de temperatura]
```

Lo que hace quien lo usa:

- Elegir cocción corta o larga.
- Programar hasta 12 horas.
- Pasar sola a mantener caliente.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 4,1 kg como mucho.

- **Requisito:** P-216-R01, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Soporte interior

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-216-R04, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

### 4.3 Tornillos de cierre y duración del mecanismo

Se aprietan a 1,2 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-216-R06, lo pide fabricación.
- **Ensayo:** tiene.

El muelle y el eje están elegidos para 8000 ciclos de uso.

- **Requisito:** P-216-R07, lo pide el cliente.
- **Ensayo:** tiene.

### 4.4 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 250 N en el centro.

- **Requisito:** P-216-R03, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.5 Caída y piezas que se mueven

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 800 mm.

- **Requisito:** P-216-R02, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-216-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.6 Mando

Se acciona con 20 N como mucho.

- **Requisito:** P-216-R08, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-216-R11, es una decisión de diseño.
- **Ensayo:** tiene.

### 5.2 Lo que se toca, calor en la habitación y puesta en marcha

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-216-R09, está por seguridad.
- **Ensayo:** tiene.

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-216-R10, lo pide el cliente.
- **Ensayo:** tiene.

El equipo está a punto antes de 120 s.

- **Requisito:** P-216-R12, lo pide el cliente.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Consumo en reposo, aislamiento y alimentación del control

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-216-R14, lo pide el cliente.
- **Ensayo:** no tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-216-R15, está por seguridad.
- **Ensayo:** tiene.

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-216-R17, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.2 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.3 Consumo, toma de tierra, filtrado y red baja

A plena carga no pasa de 280 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-216-R13, lo pide el cliente.
- **Ensayo:** tiene.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-216-R16, está por seguridad.
- **Ensayo:** tiene.

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-216-R18, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-216-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Relé de potencia

El programa da y quita la potencia con un relé de 12 V.

### 6.5 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-216-R19, es una decisión de diseño.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Medida de temperatura

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-216-R24, lo pide el cliente.
- **Ensayo:** tiene.

### 7.3 Bloqueo

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-216-R22, está por seguridad.
- **Ensayo:** tiene.

### 7.4 Pruebas del programa

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-216-R25, lo pide Calidad.
- **Ensayo:** tiene.

### 7.5 Registro

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-216-R23, lo pide el cliente.
- **Ensayo:** no tiene.

### 7.6 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-216-R21, lo pide el cliente.
- **Ensayo:** tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-216-R29, lo pide el cliente.
- **Ensayo:** tiene.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Goteo

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-216-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.4 Almacén

Se guarda en su caja, en un sitio seco.

### 8.5 Corrosión

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-216-R27, lo pide el cliente.
- **Ensayo:** tiene.

### 8.6 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 35 dB como mucho.

- **Requisito:** P-216-R26, lo pide el cliente.
- **Ensayo:** no tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-216-R32, lo pide fabricación.
- **Ensayo:** tiene.

### 9.3 Piezas críticas

Están marcadas en [[P-216 Piezas]].

### 9.4 Control al final

Cada unidad se enchufa y se prueba antes de meterla en la caja.

### 9.5 Útiles

El montaje se hace con una base que sujeta la carcasa.

### 9.6 Montaje y coste de materiales

El equipo se monta desde arriba, sin darle la vuelta, en 12 min como mucho.

- **Requisito:** P-216-R30, lo pide fabricación.
- **Ensayo:** no tiene.

Tiene un tope de 29 €. Las piezas, en [[P-216 Piezas]].

- **Requisito:** P-216-R31, lo pide el cliente.
- **Ensayo:** tiene.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.2 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-216-R33, lo pide Calidad.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

### 10.3 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-216-R35, lo pide Calidad.
- **Ensayo:** no tiene.

### 10.4 Resultados

Están en [[P-216 Ensayos]].

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-216-R34, lo pide Calidad.
- **Ensayo:** no tiene.

## 11. Puntos abiertos

- **H-01**, corregir: No se sabe cómo envejece lo que pide R-01 (P-216-R01). ¿Hace falta medirlo después del ensayo de vida?
- **H-08**, corregir: El plano y R-14 no dicen lo mismo (P-216-R14). ¿Cuál de los dos manda?
- **H-12**, corregir: La cantidad de «Tornillo M3 × 8» no coincide (P-216-R20). ¿Se corrige la lista o el diseño?
- **H-13**, corregir: R-20 cumple con un margen del 4,5 % (P-216-R20). ¿Basta ese margen con el producto envejecido?
- **H-16**, observación: El manual redondea el dato de R-23 (P-216-R23). ¿Se pone el valor exacto en el manual?

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
