---
tipo: diseño
proyecto: P-222
departamento: Todos
version: 1
original: material/CLING-cartera-40-productos.xlsx
---

# P-222 Diseño base

Proyecto: [[P-222 Campana extractora de 60 cm]]

## 1. Objeto

Una campana de 60 cm para colgar sobre la cocina. Saca el aire a la calle o lo devuelve filtrado.

Documento inventado para formación. El proyecto está en fase de prototipo.

## 2. Datos principales

| Dato | Valor | Requisito |
|---|---|---|
| Consumo máximo | 165 W | P-222-R13 |
| Masa máxima | 9,8 kg | P-222-R01 |
| Ruido máximo a un metro | 64 dB | P-222-R26 |
| Vida del mecanismo | 25.000 ciclos | P-222-R07 |
| Coste de materiales, como mucho | 66 € | P-222-R31 |

## 3. Cómo funciona

```mermaid
flowchart LR
    C[Placa de control] -.-> B2
    B1[Filtro de grasa] --> B2[Ventilador] --> B3[Conducto de salida] --> B4[Luces]
```

Lo que hace quien lo usa:

- Elegir entre tres velocidades.
- Encender la luz.
- Sacar los filtros para lavarlos.

## 4. Mecánica

Responde [[Mecánica]].

### 4.1 Masa, tornillos de cierre y mando

La carcasa es de plástico inyectado y el soporte, de chapa. El conjunto pesa 9,8 kg como mucho.

- **Requisito:** P-222-R01, lo pide el cliente.
- **Ensayo:** no tiene.

Se aprietan a 8 N·m como mínimo y llevan arandela dentada para que no se aflojen.

- **Requisito:** P-222-R06, lo pide fabricación.
- **Ensayo:** tiene.

Se acciona con 20 N como mucho.

- **Requisito:** P-222-R08, lo pide el cliente.
- **Ensayo:** tiene.

### 4.2 Caída y piezas que se mueven

Las esquinas llevan nervios por dentro y el soporte no toca la placa. Aguanta una caída de 100 mm.

- **Requisito:** P-222-R02, lo pide el cliente.
- **Ensayo:** tiene.

El eje gira sobre casquillos de bronce. Entre las piezas que se mueven queda una holgura de 0,4 mm como mucho.

- **Requisito:** P-222-R05, lo pide fabricación.
- **Ensayo:** tiene.

### 4.3 Fuerza sobre la tapa

La tapa descansa en el soporte de chapa, que reparte la carga. Aguanta 900 N en el centro.

- **Requisito:** P-222-R03, es una decisión de diseño.
- **Ensayo:** tiene.

### 4.4 Uniones de la carcasa

Las dos mitades encajan con pestañas y se cierran con los tornillos de la base.

### 4.5 Soporte interior y duración del mecanismo

El soporte tiene los bordes doblados. Con la carga de uso se mueve 1,5 mm como mucho.

- **Requisito:** P-222-R04, es una decisión de diseño.
- **Ensayo:** no tiene.

El muelle y el eje están elegidos para 25.000 ciclos de uso.

- **Requisito:** P-222-R07, lo pide el cliente.
- **Ensayo:** tiene.

## 5. Térmica

Responde [[Mecánica]].

### 5.1 Corte por temperatura

El fusible térmico corta la corriente si lo demás falla. No se rearma.

### 5.2 Caja de control

La placa va apartada de la zona caliente. Dentro de su caja no se pasa de 75 °C.

- **Requisito:** P-222-R11, es una decisión de diseño.
- **Ensayo:** no tiene.

### 5.3 Calor en la habitación

Las rejillas van en la base y detrás. El equipo funciona con 40 °C de temperatura ambiente.

- **Requisito:** P-222-R10, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 5.4 Rejillas

El aire entra por abajo y sale por detrás.

### 5.5 Puesta en marcha

El equipo está a punto antes de 120 s.

- **Requisito:** P-222-R12, lo pide el cliente.
- **Ensayo:** no tiene.

### 5.6 Lo que se toca

Entre las piezas que se calientan y la carcasa queda una cámara de aire. Lo que se toca no pasa de 60 °C.

- **Requisito:** P-222-R09, está por seguridad.
- **Ensayo:** tiene.

## 6. Electrónica

Responde [[Electrónica]].

### 6.1 Entrada de corriente

El cable entra por un pasacables con sujeción. Detrás van el varistor y el fusible térmico.

### 6.2 Pistas de potencia

Son anchas y cortas. Se calientan 20 °C sobre el ambiente como mucho.

- **Requisito:** P-222-R19, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.3 Filtrado

Los condensadores dejan un rizado de 50 mV como mucho en la alimentación.

- **Requisito:** P-222-R18, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.4 Consumo en reposo y toma de tierra

Enchufado y sin usar, solo queda en marcha la fuente del control: 0,5 W como mucho.

- **Requisito:** P-222-R14, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta el informe del laboratorio.

Las piezas de metal van unidas al cable de tierra, con 0,1 Ω como mucho.

- **Requisito:** P-222-R16, está por seguridad.
- **Ensayo:** tiene.

### 6.5 Alimentación del control y red baja

Dos reguladores dan 12 V y 5 V a la placa. La de 5 V se queda por encima de 4,75 V cuando entra el relé.

- **Requisito:** P-222-R17, es una decisión de diseño.
- **Ensayo:** no tiene.

El equipo arranca con la red al 90 % de su valor.

- **Requisito:** P-222-R20, es una decisión de diseño.
- **Ensayo:** tiene.

### 6.6 Consumo y aislamiento

A plena carga no pasa de 165 W. De este dato salen el cable, el relé y el fusible.

- **Requisito:** P-222-R13, lo pide el cliente.
- **Ensayo:** no tiene.

Las partes con tensión de red van separadas de las que se tocan. El aislamiento llega a 7 MΩ.

- **Requisito:** P-222-R15, está por seguridad.
- **Ensayo:** tiene.

## 7. Software

Responde [[Software]].

### 7.1 Estados

Apagado, preparado, en marcha y aviso. Un pulsador lleva a apagado desde cualquiera.

### 7.2 Arranque

Antes de dar potencia, el programa comprueba los sensores.

### 7.3 Avisos

Cada fallo tiene su número de parpadeos.

### 7.4 Medida de temperatura y pruebas del programa

El programa compara los sensores entre sí. El error no pasa de 1,5 °C.

- **Requisito:** P-222-R24, lo pide el cliente.
- **Ensayo:** tiene.

Se pasan en cada versión y cubren al menos el 80 % del código de control.

- **Requisito:** P-222-R25, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta probarlo con la tensión un 10 % por debajo.

### 7.5 Respuesta

El programa atiende primero a los pulsadores. Contesta antes de 150 ms.

- **Requisito:** P-222-R21, lo pide el cliente.
- **Ensayo:** tiene.

### 7.6 Bloqueo y registro

Si el programa se queda parado, se corta la potencia y el control se reinicia antes de 500 ms.

- **Requisito:** P-222-R22, está por seguridad.
- **Ensayo:** tiene.

La placa guarda los últimos 1000 eventos: arranques, paradas y avisos.

- **Requisito:** P-222-R23, lo pide el cliente.
- **Ensayo:** no tiene.

## 8. Ambiente

Responde [[Calidad]].

### 8.1 Ruido

Los pies de goma y la fijación del soporte cortan la vibración. A un metro se oyen 64 dB como mucho.

- **Requisito:** P-222-R26, lo pide el cliente.
- **Ensayo:** cubierto a medias. Falta hacerlo a la temperatura más alta.

### 8.2 Limpieza

Se limpia con un paño húmedo, desenchufado.

### 8.3 Almacén

Se guarda en su caja, en un sitio seco.

### 8.4 Corrosión y goteo

Las piezas de metal van tratadas y aguantan 24 h en la cámara de niebla salina.

- **Requisito:** P-222-R27, lo pide el cliente.
- **Ensayo:** tiene.

Una junta cierra la unión de las dos mitades de la carcasa. Aguanta 10 min de goteo.

- **Requisito:** P-222-R28, lo pide el cliente.
- **Ensayo:** tiene.

### 8.5 Transporte

La caja se puede apilar.

### 8.6 Vibración

Los conectores llevan seguro para que no se suelten. Aguantan 30 min por eje.

- **Requisito:** P-222-R29, lo pide el cliente.
- **Ensayo:** tiene.

## 9. Fabricación

Responde [[Compras]].

### 9.1 Orden de montaje

Primero el soporte, después la placa y los cables, y al final la tapa.

### 9.2 Piezas críticas

Están marcadas en [[P-222 Piezas]].

### 9.3 Montaje

El equipo se monta desde arriba, sin darle la vuelta, en 90 min como mucho.

- **Requisito:** P-222-R30, lo pide fabricación.
- **Ensayo:** tiene.

### 9.4 Tornillería

Se usan 4 referencias de tornillo como mucho, para no cambiar de herramienta.

- **Requisito:** P-222-R32, lo pide fabricación.
- **Ensayo:** no tiene.

### 9.5 Coste de materiales

Tiene un tope de 66 €. Las piezas, en [[P-222 Piezas]].

- **Requisito:** P-222-R31, lo pide el cliente.
- **Ensayo:** cubierto a medias. Solo se ha hecho en vacío.

## 10. Calidad

Responde [[Calidad]].

### 10.1 Número de serie

Cada unidad lleva el suyo y se guarda 10 años.

- **Requisito:** P-222-R35, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta medirlo después del ensayo de vida.

### 10.2 Muestras

Los ensayos se hacen con varias muestras de cada serie.

### 10.3 Marcado

La etiqueta se lee después de 50 pasadas con un paño húmedo.

- **Requisito:** P-222-R34, lo pide Calidad.
- **Ensayo:** tiene.

### 10.4 Resultados

Están en [[P-222 Ensayos]].

### 10.5 Equipos de medida

Se usan solo equipos con la calibración al día.

### 10.6 Repetibilidad

La medida principal se repite con una diferencia del 5 % como mucho.

- **Requisito:** P-222-R33, lo pide Calidad.
- **Ensayo:** cubierto a medias. Falta repetirlo con tres muestras más.

## 11. Puntos abiertos

- **H-12**, bloquea: R-20 no cumple en la muestra M01 (P-222-R20). ¿Ha fallado la muestra, el método o el diseño?
- **H-01**, corregir: La cantidad de «Condensador electrolítico» no coincide (P-222-R01). ¿Se corrige la lista o el diseño?
- **H-10**, corregir: El plano y R-17 no dicen lo mismo (P-222-R17). ¿Cuál de los dos manda?
- **H-15**, corregir: Falta la tolerancia de «Caja de cartón» (P-222-R28). ¿Qué tolerancia admite el montaje?
- **H-20**, corregir: R-35 no dice en qué condiciones se mide (P-222-R35). ¿En qué condiciones se da por bueno?
- **H-02**, observación: «Cable de red con clavija» depende de un solo proveedor (P-222-R08). ¿Se busca una segunda fuente?
- **H-05**, observación: «Arandela dentada M4» depende de un solo proveedor (P-222-R11). ¿Se busca una segunda fuente?
- **H-07**, observación: «Cable de red con clavija» depende de un solo proveedor (P-222-R13). ¿Se busca una segunda fuente?

Hay 3 más sin cerrar en [[P-222 Hallazgos]].

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 11-12-2026 | Documento de partida | |
