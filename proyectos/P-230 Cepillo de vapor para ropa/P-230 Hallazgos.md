---
tipo: hallazgos
proyecto: P-230
original: material/CLING-cartera-40-productos.xlsx
---

# P-230 Hallazgos

Proyecto: [[P-230 Cepillo de vapor para ropa]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-02 | Falta la tolerancia de «Microcontrolador de 8 bits» | Hueco | Corregir | diseño, 4.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 22-06-2026 | Se acepta | Software | 17-08-2026 |
| H-02 | R-03 | Falta la tolerancia de «Zumbador» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 28-10-2025 | Se acepta | Electrónica | 16-11-2025 |
| H-03 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 1,2 N·m y el plano lleva 1,08 N·m. | ¿Cuál de los dos manda? | Calidad | 11-01-2026 |  |  |  |
| H-04 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 7000 ciclos y el plano lleva 8750 ciclos. | ¿Cuál de los dos manda? | Electrónica | 29-09-2025 |  |  |  |
| H-05 | R-07 | El precio de «Soporte de chapa plegada» está sin confirmar | Hueco | Observación | diseño, 4.3 | Los 0,7 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 17-07-2025 |  |  |  |
| H-06 | R-08 | El precio de «Junta tórica» está sin confirmar | Hueco | Observación | diseño, 4.4 | Los 0,07 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 05-06-2026 | Se cambia el requisito | Electrónica | 25-06-2026 |
| H-07 | R-09 | La cantidad de «Sensor de temperatura» no coincide | Contradicción | Corregir | diseño, 5.4 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Compras | 31-08-2026 |  |  |  |
| H-08 | R-12 | «Casquillo de bronce» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.6 | Solo la sirve Juntas y Retenes Olivar, en 20 días. | ¿Se busca una segunda fuente? | Software | 28-11-2026 | Se cambia el diseño | Calidad | 11-12-2026 |
| H-09 | R-12 | La cantidad de «Zumbador» no coincide | Contradicción | Corregir | diseño, 5.6 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 20-01-2026 |  |  |  |
| H-10 | R-13 | El plano y R-13 no dicen lo mismo | Contradicción | Corregir | diseño, 6.1 | El requisito pide 1500 W y el plano lleva 1350 W. | ¿Cuál de los dos manda? | Software | 22-07-2025 |  |  |  |
| H-11 | R-15 | «Muelle de retorno» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.6 | Solo la sirve Estampados Valdelagua, en 20 días. | ¿Se busca una segunda fuente? | Compras | 13-11-2025 | Se cambia el diseño | Compras | 24-01-2026 |
| H-12 | R-15 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 6.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 22-10-2025 | Se cambia el diseño | Software | 03-12-2025 |
| H-13 | R-16 | R-16 cumple con un margen del 0 % | Duda técnica | Corregir | diseño, 6.6 | La medida es 0,1 Ω y el límite, 0,1 Ω. | ¿Basta ese margen con el producto envejecido? | Compras | 02-06-2026 | Se cambia el requisito | Software | 13-07-2026 |
| H-14 | R-16 | No se sabe cómo envejece lo que pide R-16 | Duda técnica | Bloquea | diseño, 6.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 03-09-2026 | Se cambia el diseño | Calidad | 30-10-2026 |
| H-15 | R-18 | El plano y R-18 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 50 mV y el plano lleva 40 mV. | ¿Cuál de los dos manda? | Calidad | 06-02-2026 | Se cambia el diseño | Electrónica | 19-04-2026 |
| H-16 | R-21 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 7.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 19-03-2026 | Se acepta | Electrónica | 25-04-2026 |
| H-17 | R-23 | No se sabe cómo envejece lo que pide R-23 | Duda técnica | Corregir | diseño, 7.4 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 15-07-2026 |  |  |  |
| H-18 | R-24 | La cantidad de «LED indicador» no coincide | Contradicción | Corregir | diseño, 7.5 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Electrónica | 03-10-2026 | Se cambia el requisito | Calidad | 11-12-2026 |
| H-19 | R-25 | R-25 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 7.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 03-12-2025 | Se cambia el diseño | Diseño mecánico | 29-01-2026 |
| H-20 | R-27 | R-27 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 8.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 30-06-2026 | Se acepta | Compras | 16-07-2026 |
| H-21 | R-29 | No se sabe cómo envejece lo que pide R-29 | Duda técnica | Corregir | diseño, 8.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 09-12-2026 | Se acepta | Compras | 11-12-2026 |
| H-22 | R-31 | «Sensor de temperatura» depende de un solo proveedor | Duda técnica | Observación | diseño, 9.6 | Solo la sirve Relés y Mandos Orvalle, en 60 días. | ¿Se busca una segunda fuente? | Software | 08-06-2026 | Se cambia el requisito | Compras | 19-07-2026 |
| H-23 | R-33 | El plano y R-33 no dicen lo mismo | Contradicción | Corregir | diseño, 10.6 | El requisito pide 5 % y el plano lleva 5,5 %. | ¿Cuál de los dos manda? | Software | 21-09-2025 | Se cambia el requisito | Electrónica | 03-12-2025 |
| H-24 | R-35 | El precio de «Pulsador» está sin confirmar | Hueco | Observación | diseño, 10.5 | Los 0,12 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 26-07-2026 |  |  |  |
