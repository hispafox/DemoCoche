---
tipo: hallazgos
proyecto: P-221
original: material/CLING-cartera-40-productos.xlsx
---

# P-221 Hallazgos

Proyecto: [[P-221 Panificadora]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-01 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 4.6 | Los 0,09 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 03-07-2026 | Se acepta | Software | 19-08-2026 |
| H-02 | R-02 | «Diodo rectificador» depende de un solo proveedor | Duda técnica | Observación | diseño, 4.4 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 29-05-2026 |  |  |  |
| H-03 | R-02 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 4.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 25-07-2026 |  |  |  |
| H-04 | R-05 | Falta la tolerancia de «Arandela dentada M4» | Hueco | Corregir | diseño, 4.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 06-12-2026 |  |  |  |
| H-05 | R-06 | El plano y R-06 no dicen lo mismo | Contradicción | Corregir | diseño, 4.3 | El requisito pide 8 N·m y el plano lleva 8,8 N·m. | ¿Cuál de los dos manda? | Compras | 14-07-2026 | Se acepta | Electrónica | 28-07-2026 |
| H-06 | R-10 | R-10 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Compras | 28-06-2026 | Se cambia el requisito | Software | 02-08-2026 |
| H-07 | R-11 | R-11 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 5.5 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Calidad | 29-11-2026 | Se cambia el diseño | Diseño mecánico | 11-12-2026 |
| H-08 | R-12 | La cantidad de «Muelle de retorno» no coincide | Contradicción | Corregir | diseño, 5.5 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 25-07-2026 |  |  |  |
| H-09 | R-14 | La cantidad de «Carcasa superior» no coincide | Contradicción | Corregir | diseño, 6.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 29-10-2026 |  |  |  |
| H-10 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 19-10-2026 |  |  |  |
| H-11 | R-15 | No se sabe cómo envejece lo que pide R-15 | Duda técnica | Bloquea | diseño, 6.5 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 27-05-2026 | Se cambia el requisito | Electrónica | 20-06-2026 |
| H-12 | R-16 | R-16 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 12-07-2026 |  |  |  |
| H-13 | R-16 | El manual redondea el dato de R-16 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 0 Ω» y el requisito, 0,1 Ω. | ¿Se pone el valor exacto en el manual? | Software | 10-06-2026 | Se acepta | Compras | 10-08-2026 |
| H-14 | R-19 | El manual redondea el dato de R-19 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 20 °C» y el requisito, 20 °C. | ¿Se pone el valor exacto en el manual? | Software | 30-09-2026 | Se acepta | Compras | 16-10-2026 |
| H-15 | R-21 | El precio de «Pulsador» está sin confirmar | Hueco | Observación | diseño, 7.1 | Los 0,39 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Electrónica | 02-06-2026 |  |  |  |
| H-16 | R-21 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 7.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 06-06-2026 |  |  |  |
| H-17 | R-24 | R-24 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 7.1 | La medida es 1,81 °C y el límite, 1,5 °C. | ¿Ha fallado la muestra, el método o el diseño? | Calidad | 09-06-2026 |  |  |  |
| H-18 | R-27 | Falta la tolerancia de «Muelle de retorno» | Hueco | Corregir | diseño, 8.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 03-12-2026 |  |  |  |
| H-19 | R-30 | El precio de «LED indicador» está sin confirmar | Hueco | Observación | diseño, 9.1 | Los 0,09 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 26-08-2026 |  |  |  |
| H-20 | R-32 | R-32 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 16-09-2026 | Se cambia el diseño | Compras | 21-11-2026 |
| H-21 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.4 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Software | 10-09-2026 | Se acepta | Software | 19-10-2026 |
| H-22 | R-34 | La cantidad de «Eje de acero de 6 mm» no coincide | Contradicción | Corregir | diseño, 10.3 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Calidad | 16-08-2026 |  |  |  |
