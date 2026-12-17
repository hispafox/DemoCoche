---
tipo: hallazgos
proyecto: P-207
original: material/CLING-cartera-40-productos.xlsx
---

# P-207 Hallazgos

Proyecto: [[P-207 Robot de cocina]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-01 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 4.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 23-08-2026 | Se cambia el requisito | Calidad | 24-08-2026 |
| H-02 | R-03 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 12-09-2026 | Se acepta | Compras | 26-10-2026 |
| H-03 | R-04 | R-04 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 30-12-2025 |  |  |  |
| H-04 | R-05 | R-05 cumple con un margen del 2,5 % | Duda técnica | Corregir | diseño, 4.3 | La medida es 0,39 mm y el límite, 0,4 mm. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 19-10-2026 |  |  |  |
| H-05 | R-06 | R-06 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 14-12-2025 | Se acepta | Compras | 13-01-2026 |
| H-06 | R-07 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 0,34 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 25-03-2026 | Se acepta | Diseño mecánico | 03-05-2026 |
| H-07 | R-08 | El plano y R-08 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 20 N y el plano lleva 25 N. | ¿Cuál de los dos manda? | Software | 22-04-2026 | Se acepta | Calidad | 21-06-2026 |
| H-08 | R-10 | No se sabe cómo envejece lo que pide R-10 | Duda técnica | Corregir | diseño, 5.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 12-04-2026 | Se cambia el requisito | Compras | 14-05-2026 |
| H-09 | R-12 | El plano y R-12 no dicen lo mismo | Contradicción | Corregir | diseño, 5.5 | El requisito pide 120 s y el plano lleva 96 s. | ¿Cuál de los dos manda? | Calidad | 03-04-2026 | Se cambia el diseño | Calidad | 15-05-2026 |
| H-10 | R-16 | El precio de «Regulador de 12 V» está sin confirmar | Hueco | Observación | diseño, 6.4 | Los 3,7 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 08-02-2026 | Se cambia el diseño | Electrónica | 10-04-2026 |
| H-11 | R-16 | El plano y R-16 no dicen lo mismo | Contradicción | Corregir | diseño, 6.4 | El requisito pide 0,1 Ω y el plano lleva 0,11 Ω. | ¿Cuál de los dos manda? | Electrónica | 29-04-2026 | Se acepta | Compras | 22-05-2026 |
| H-12 | R-18 | R-18 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 16-06-2026 | Se cambia el requisito | Software | 23-07-2026 |
| H-13 | R-19 | El precio de «Relé de 12 V» está sin confirmar | Hueco | Observación | diseño, 6.1 | Los 10,71 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 23-01-2026 | Se acepta | Diseño mecánico | 18-02-2026 |
| H-14 | R-20 | No se sabe cómo envejece lo que pide R-20 | Duda técnica | Corregir | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 25-04-2026 |  |  |  |
| H-15 | R-20 | El manual redondea el dato de R-20 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 90 %» y el requisito, 90 %. | ¿Se pone el valor exacto en el manual? | Software | 22-01-2026 |  |  |  |
| H-16 | R-25 | El manual redondea el dato de R-25 | Contradicción | Observación | diseño, 7.6 | El manual dice «unos 80 %» y el requisito, 80 %. | ¿Se pone el valor exacto en el manual? | Compras | 16-08-2026 | Se cambia el diseño | Diseño mecánico | 24-09-2026 |
| H-17 | R-28 | La cantidad de «Microcontrolador de 8 bits» no coincide | Contradicción | Corregir | diseño, 8.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 23-04-2026 | Se acepta | Compras | 06-07-2026 |
| H-18 | R-31 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 9.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 26-03-2026 | Se cambia el diseño | Diseño mecánico | 17-05-2026 |
| H-19 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.1 | El requisito pide 4 ref. y el plano lleva 3,2 ref.. | ¿Cuál de los dos manda? | Diseño mecánico | 24-09-2026 | Se acepta | Calidad | 25-11-2026 |
| H-20 | R-33 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 10.5 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Compras | 08-11-2026 | Se cambia el requisito | Compras | 11-12-2026 |
| H-21 | R-35 | R-35 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 02-06-2026 | Se cambia el requisito | Software | 04-08-2026 |
