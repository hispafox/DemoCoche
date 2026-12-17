---
tipo: hallazgos
proyecto: P-236
original: material/CLING-cartera-40-productos.xlsx
---

# P-236 Hallazgos

Proyecto: [[P-236 Deshumidificador de 12 litros]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-01 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Software | 20-04-2026 | Se acepta | Diseño mecánico | 26-05-2026 |
| H-02 | R-02 | La cantidad de «Mazo de cables interno» no coincide | Contradicción | Corregir | diseño, 4.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Electrónica | 17-04-2026 | Se acepta | Electrónica | 31-05-2026 |
| H-03 | R-02 | R-02 cumple con un margen del 3,2 % | Duda técnica | Corregir | diseño, 4.3 | La medida es 103,2 mm y el límite, 100 mm. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 24-01-2026 |  |  |  |
| H-04 | R-03 | «Tornillo M3 × 8» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Plásticos Noreste, en 12 días. | ¿Se busca una segunda fuente? | Software | 09-09-2026 | Se acepta | Calidad | 08-11-2026 |
| H-05 | R-04 | R-04 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 4.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 24-02-2026 | Se acepta | Electrónica | 17-04-2026 |
| H-06 | R-05 | El plano y R-05 no dicen lo mismo | Contradicción | Corregir | diseño, 4.4 | El requisito pide 0,4 mm y el plano lleva 0,44 mm. | ¿Cuál de los dos manda? | Software | 15-08-2026 | Se cambia el diseño | Diseño mecánico | 03-10-2026 |
| H-07 | R-06 | «Varistor» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.6 | Solo la sirve Pulsadores Trigal, en 5 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 06-09-2026 | Se cambia el diseño | Calidad | 29-10-2026 |
| H-08 | R-06 | El manual redondea el dato de R-06 | Contradicción | Observación | diseño, 4.6 | El manual dice «unos 8 N·m» y el requisito, 8 N·m. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 06-07-2026 | Se acepta | Compras | 14-07-2026 |
| H-09 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 25000 ciclos y el plano lleva 30000 ciclos. | ¿Cuál de los dos manda? | Calidad | 27-05-2026 |  |  |  |
| H-10 | R-09 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 5.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 31-07-2026 | Se acepta | Calidad | 24-08-2026 |
| H-11 | R-09 | «Condensador electrolítico» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.5 | Solo la sirve Cableados Entrerríos, en 15 días. | ¿Se busca una segunda fuente? | Electrónica | 16-10-2025 | Se acepta | Calidad | 07-12-2025 |
| H-12 | R-12 | No se sabe cómo envejece lo que pide R-12 | Duda técnica | Corregir | diseño, 5.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 05-03-2026 | Se cambia el requisito | Software | 13-03-2026 |
| H-13 | R-13 | Falta la tolerancia de «Resistencia de 1 %» | Hueco | Corregir | diseño, 6.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 31-05-2026 |  |  |  |
| H-14 | R-14 | El manual redondea el dato de R-14 | Contradicción | Observación | diseño, 6.1 | El manual dice «unos 0 W» y el requisito, 0,5 W. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 11-12-2026 | Se cambia el diseño | Electrónica | 11-12-2026 |
| H-15 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 01-05-2026 | Se acepta | Calidad | 03-05-2026 |
| H-16 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 28-01-2026 |  |  |  |
| H-17 | R-22 | La cantidad de «Diodo rectificador» no coincide | Contradicción | Corregir | diseño, 7.6 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Software | 25-06-2026 | Se cambia el requisito | Diseño mecánico | 07-09-2026 |
| H-18 | R-23 | El precio de «Cable de red con clavija» está sin confirmar | Hueco | Observación | diseño, 7.5 | Los 10,32 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 25-11-2025 | Se cambia el requisito | Diseño mecánico | 08-12-2025 |
| H-19 | R-23 | El manual redondea el dato de R-23 | Contradicción | Observación | diseño, 7.5 | El manual dice «unos 1000 eventos» y el requisito, 1000 eventos. | ¿Se pone el valor exacto en el manual? | Calidad | 03-11-2026 | Se cambia el diseño | Compras | 11-12-2026 |
| H-20 | R-25 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 08-07-2026 | Se cambia el requisito | Electrónica | 01-08-2026 |
| H-21 | R-29 | «Sensor de temperatura» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.1 | Solo la sirve Sondas Térmicas Retama, en 45 días. | ¿Se busca una segunda fuente? | Electrónica | 22-03-2026 | Se cambia el requisito | Compras | 12-04-2026 |
| H-22 | R-30 | R-30 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 11-07-2026 | Se cambia el diseño | Software | 02-08-2026 |
| H-23 | R-32 | El precio de «Casquillo de bronce» está sin confirmar | Hueco | Observación | diseño, 9.4 | Los 1,66 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 17-11-2026 | Se acepta | Compras | 11-12-2026 |
| H-24 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Diseño mecánico | 09-03-2026 | Se cambia el requisito | Diseño mecánico | 26-04-2026 |
