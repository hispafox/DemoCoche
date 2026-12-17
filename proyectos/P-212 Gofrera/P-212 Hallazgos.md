---
tipo: hallazgos
proyecto: P-212
original: material/CLING-cartera-40-productos.xlsx
---

# P-212 Hallazgos

Proyecto: [[P-212 Gofrera]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-03 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 4.4 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Electrónica | 03-11-2026 |  |  |  |
| H-02 | R-05 | R-05 cumple con un margen del 5 % | Duda técnica | Corregir | diseño, 4.4 | La medida es 0,38 mm y el límite, 0,4 mm. | ¿Basta ese margen con el producto envejecido? | Diseño mecánico | 03-11-2026 |  |  |  |
| H-03 | R-06 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 4.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Compras | 09-12-2026 | Se acepta | Software | 11-12-2026 |
| H-04 | R-07 | El plano y R-07 no dicen lo mismo | Contradicción | Corregir | diseño, 4.2 | El requisito pide 8000 ciclos y el plano lleva 9600 ciclos. | ¿Cuál de los dos manda? | Compras | 28-09-2026 | Se cambia el diseño | Electrónica | 12-11-2026 |
| H-05 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.5 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 25-10-2026 |  |  |  |
| H-06 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.2 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Calidad | 15-10-2026 | Se acepta | Software | 11-12-2026 |
| H-07 | R-09 | Falta la tolerancia de «Soporte de chapa plegada» | Hueco | Corregir | diseño, 5.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 13-11-2026 | Se cambia el diseño | Software | 11-12-2026 |
| H-08 | R-11 | La cantidad de «Soporte de chapa plegada» no coincide | Contradicción | Corregir | diseño, 5.1 | La lista de piezas lleva 2 y el diseño habla de 4. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 03-12-2026 |  |  |  |
| H-09 | R-12 | «Soporte de chapa plegada» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.4 | Solo la sirve Aceros Montequinto, en 45 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 18-11-2026 |  |  |  |
| H-10 | R-17 | No se sabe cómo envejece lo que pide R-17 | Duda técnica | Corregir | diseño, 6.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 23-09-2026 | Se acepta | Compras | 05-12-2026 |
| H-11 | R-19 | Falta la tolerancia de «Condensador electrolítico» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 10-11-2026 |  |  |  |
| H-12 | R-20 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 6.4 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 25-10-2026 | Se cambia el requisito | Software | 01-12-2026 |
| H-13 | R-22 | No se sabe cómo envejece lo que pide R-22 | Duda técnica | Bloquea | diseño, 7.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 13-10-2026 |  |  |  |
| H-14 | R-23 | R-23 cumple con un margen del 3 % | Duda técnica | Corregir | diseño, 7.5 | La medida es 1030 eventos y el límite, 1000 eventos. | ¿Basta ese margen con el producto envejecido? | Compras | 03-12-2026 | Se cambia el requisito | Electrónica | 11-12-2026 |
| H-15 | R-24 | El precio de «Condensador electrolítico» está sin confirmar | Hueco | Observación | diseño, 7.6 | Los 0,09 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 09-12-2026 |  |  |  |
| H-16 | R-26 | «Placa de control» depende de un solo proveedor | Duda técnica | Observación | diseño, 8.4 | Solo la sirve Motores Pequeños Duero Alto, en 5 días. | ¿Se busca una segunda fuente? | Compras | 01-10-2026 | Se cambia el diseño | Diseño mecánico | 21-10-2026 |
| H-17 | R-28 | El plano y R-28 no dicen lo mismo | Contradicción | Corregir | diseño, 8.5 | El requisito pide 10 min y el plano lleva 12,5 min. | ¿Cuál de los dos manda? | Software | 09-11-2026 |  |  |  |
| H-18 | R-29 | Falta la tolerancia de «Carcasa superior» | Hueco | Corregir | diseño, 8.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 28-11-2026 | Se acepta | Calidad | 11-12-2026 |
| H-19 | R-30 | El manual redondea el dato de R-30 | Contradicción | Observación | diseño, 9.6 | El manual dice «unos 12 min» y el requisito, 12 min. | ¿Se pone el valor exacto en el manual? | Software | 28-11-2026 |  |  |  |
| H-20 | R-31 | La cantidad de «Condensador electrolítico» no coincide | Contradicción | Corregir | diseño, 9.3 | La lista de piezas lleva 4 y el diseño habla de 5. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 05-12-2026 | Se cambia el diseño | Diseño mecánico | 11-12-2026 |
| H-21 | R-31 | El plano y R-31 no dicen lo mismo | Contradicción | Corregir | diseño, 9.3 | El requisito pide 18 € y el plano lleva 14,4 €. | ¿Cuál de los dos manda? | Electrónica | 06-12-2026 |  |  |  |
| H-22 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.4 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 28-10-2026 |  |  |  |
| H-23 | R-32 | El manual redondea el dato de R-32 | Contradicción | Observación | diseño, 9.4 | El manual dice «unos 4 ref.» y el requisito, 4 ref.. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 19-10-2026 |  |  |  |
| H-24 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.3 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 09-10-2026 | Se acepta | Diseño mecánico | 11-12-2026 |
