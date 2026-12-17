---
tipo: hallazgos
proyecto: P-214
original: material/CLING-cartera-40-productos.xlsx
---

# P-214 Hallazgos

Proyecto: [[P-214 Horno de sobremesa de 30 litros]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-01 | El manual redondea el dato de R-01 | Contradicción | Observación | diseño, 4.4 | El manual dice «unos 9 kg» y el requisito, 9,4 kg. | ¿Se pone el valor exacto en el manual? | Calidad | 07-12-2026 |  |  |  |
| H-02 | R-01 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 4.4 | La lista de piezas lleva 4 y el diseño habla de 6. | ¿Se corrige la lista o el diseño? | Software | 22-07-2026 | Se cambia el diseño | Calidad | 26-08-2026 |
| H-03 | R-02 | El manual redondea el dato de R-02 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 100 mm» y el requisito, 100 mm. | ¿Se pone el valor exacto en el manual? | Calidad | 25-09-2026 |  |  |  |
| H-04 | R-02 | Falta la tolerancia de «Resistencia de 1 %» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 27-08-2026 | Se cambia el diseño | Calidad | 05-11-2026 |
| H-05 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.1 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Compras | 18-09-2026 |  |  |  |
| H-06 | R-05 | El plano y R-05 no dicen lo mismo | Contradicción | Corregir | diseño, 4.5 | El requisito pide 0,4 mm y el plano lleva 0,36 mm. | ¿Cuál de los dos manda? | Software | 08-11-2026 |  |  |  |
| H-07 | R-06 | La cantidad de «Resistencia de 1 %» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 22 y el diseño habla de 23. | ¿Se corrige la lista o el diseño? | Compras | 25-08-2026 | Se acepta | Calidad | 26-09-2026 |
| H-08 | R-08 | El plano y R-08 no dicen lo mismo | Contradicción | Corregir | diseño, 4.1 | El requisito pide 20 N y el plano lleva 22 N. | ¿Cuál de los dos manda? | Compras | 04-08-2026 |  |  |  |
| H-09 | R-08 | No se sabe cómo envejece lo que pide R-08 | Duda técnica | Corregir | diseño, 4.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 25-08-2026 |  |  |  |
| H-10 | R-12 | R-12 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 20-07-2026 |  |  |  |
| H-11 | R-12 | El manual redondea el dato de R-12 | Contradicción | Observación | diseño, 5.1 | El manual dice «unos 120 s» y el requisito, 120 s. | ¿Se pone el valor exacto en el manual? | Electrónica | 07-10-2026 | Se acepta | Electrónica | 24-11-2026 |
| H-12 | R-13 | R-13 no cumple en la muestra M01 | Duda técnica | Bloquea | diseño, 6.5 | La medida es 1829,51 W y el límite, 1800 W. | ¿Ha fallado la muestra, el método o el diseño? | Electrónica | 14-10-2026 |  |  |  |
| H-13 | R-14 | El plano y R-14 no dicen lo mismo | Contradicción | Corregir | diseño, 6.5 | El requisito pide 0,5 W y el plano lleva 0,45 W. | ¿Cuál de los dos manda? | Diseño mecánico | 27-09-2026 | Se acepta | Electrónica | 07-10-2026 |
| H-14 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 19-08-2026 | Se cambia el diseño | Software | 20-08-2026 |
| H-15 | R-16 | El precio de «Arandela dentada M4» está sin confirmar | Hueco | Observación | diseño, 6.5 | Los 0,06 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 17-11-2026 | Se acepta | Diseño mecánico | 11-12-2026 |
| H-16 | R-17 | El plano y R-17 no dicen lo mismo | Contradicción | Corregir | diseño, 6.4 | El requisito pide 4,75 V y el plano lleva 4,28 V. | ¿Cuál de los dos manda? | Compras | 23-07-2026 | Se cambia el diseño | Diseño mecánico | 26-09-2026 |
| H-17 | R-19 | No se sabe cómo envejece lo que pide R-19 | Duda técnica | Corregir | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 08-10-2026 |  |  |  |
| H-18 | R-21 | El plano y R-21 no dicen lo mismo | Contradicción | Corregir | diseño, 7.4 | El requisito pide 150 ms y el plano lleva 135 ms. | ¿Cuál de los dos manda? | Electrónica | 21-08-2026 |  |  |  |
| H-19 | R-22 | El precio de «Soporte de chapa plegada» está sin confirmar | Hueco | Observación | diseño, 7.6 | Los 5,44 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 29-07-2026 |  |  |  |
| H-20 | R-22 | No se sabe cómo envejece lo que pide R-22 | Duda técnica | Bloquea | diseño, 7.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 20-09-2026 | Se cambia el diseño | Compras | 28-10-2026 |
| H-21 | R-28 | R-28 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 11-08-2026 |  |  |  |
| H-22 | R-28 | No se sabe cómo envejece lo que pide R-28 | Duda técnica | Corregir | diseño, 8.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 07-08-2026 |  |  |  |
| H-23 | R-29 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 8.2 | Los 0,12 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 02-07-2026 | Se acepta | Compras | 17-07-2026 |
| H-24 | R-29 | R-29 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 30-10-2026 |  |  |  |
| H-25 | R-30 | El plano y R-30 no dicen lo mismo | Contradicción | Corregir | diseño, 9.1 | El requisito pide 90 min y el plano lleva 108 min. | ¿Cuál de los dos manda? | Software | 06-10-2026 |  |  |  |
| H-26 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.5 | El requisito pide 4 ref. y el plano lleva 3,6 ref.. | ¿Cuál de los dos manda? | Software | 07-12-2026 | Se acepta | Software | 11-12-2026 |
| H-27 | R-35 | El manual redondea el dato de R-35 | Contradicción | Observación | diseño, 10.2 | El manual dice «unos 10 años» y el requisito, 10 años. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 25-07-2026 | Se cambia el requisito | Electrónica | 31-08-2026 |
| H-28 | R-35 | No se sabe cómo envejece lo que pide R-35 | Duda técnica | Corregir | diseño, 10.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 16-08-2026 |  |  |  |
