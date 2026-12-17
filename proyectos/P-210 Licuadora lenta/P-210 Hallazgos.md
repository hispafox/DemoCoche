---
tipo: hallazgos
proyecto: P-210
original: material/CLING-cartera-40-productos.xlsx
---

# P-210 Hallazgos

Proyecto: [[P-210 Licuadora lenta]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-04 | El manual redondea el dato de R-04 | Contradicción | Observación | diseño, 4.4 | El manual dice «unos 2 mm» y el requisito, 1,5 mm. | ¿Se pone el valor exacto en el manual? | Calidad | 10-12-2025 |  |  |  |
| H-02 | R-05 | El precio de «Microcontrolador de 8 bits» está sin confirmar | Hueco | Observación | diseño, 4.1 | Los 1,32 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 19-10-2026 | Se acepta | Calidad | 05-11-2026 |
| H-03 | R-07 | Falta la tolerancia de «Varistor» | Hueco | Corregir | diseño, 4.1 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 06-12-2025 |  |  |  |
| H-04 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.4 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Diseño mecánico | 25-11-2026 |  |  |  |
| H-05 | R-09 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 5.4 | La lista de piezas lleva 1 y el diseño habla de 2. | ¿Se corrige la lista o el diseño? | Software | 30-07-2026 |  |  |  |
| H-06 | R-12 | No se sabe cómo envejece lo que pide R-12 | Duda técnica | Corregir | diseño, 5.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 30-11-2025 | Se cambia el requisito | Electrónica | 18-01-2026 |
| H-07 | R-12 | Falta la tolerancia de «Etiqueta de características» | Hueco | Corregir | diseño, 5.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Software | 27-03-2026 |  |  |  |
| H-08 | R-13 | El plano y R-13 no dicen lo mismo | Contradicción | Corregir | diseño, 6.6 | El requisito pide 240 W y el plano lleva 288 W. | ¿Cuál de los dos manda? | Electrónica | 03-10-2026 | Se cambia el requisito | Compras | 22-11-2026 |
| H-09 | R-15 | «Regulador de 5 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.1 | Solo la sirve Pulsadores Trigal, en 5 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 15-02-2026 |  |  |  |
| H-10 | R-16 | No se sabe cómo envejece lo que pide R-16 | Duda técnica | Bloquea | diseño, 6.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 15-01-2026 |  |  |  |
| H-11 | R-18 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 21-12-2025 |  |  |  |
| H-12 | R-20 | R-20 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.4 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Electrónica | 10-09-2026 | Se acepta | Compras | 10-11-2026 |
| H-13 | R-21 | Falta la tolerancia de «Pie de goma» | Hueco | Corregir | diseño, 7.6 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 22-12-2025 |  |  |  |
| H-14 | R-23 | El plano y R-23 no dicen lo mismo | Contradicción | Corregir | diseño, 7.1 | El requisito pide 1000 eventos y el plano lleva 1100 eventos. | ¿Cuál de los dos manda? | Calidad | 07-05-2026 |  |  |  |
| H-15 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.5 | El requisito pide 24 h y el plano lleva 26,4 h. | ¿Cuál de los dos manda? | Electrónica | 24-08-2026 |  |  |  |
| H-16 | R-27 | El manual redondea el dato de R-27 | Contradicción | Observación | diseño, 8.5 | El manual dice «unos 24 h» y el requisito, 24 h. | ¿Se pone el valor exacto en el manual? | Electrónica | 06-10-2026 |  |  |  |
| H-17 | R-31 | «Tornillo M4 × 12» depende de un solo proveedor | Duda técnica | Observación | diseño, 9.6 | Solo la sirve Mecanizados Albariza, en 12 días. | ¿Se busca una segunda fuente? | Software | 05-06-2026 |  |  |  |
| H-18 | R-31 | R-31 no cumple en la muestra M03 | Duda técnica | Bloquea | diseño, 9.6 | La medida es 69,53 € y el límite, 64 €. | ¿Ha fallado la muestra, el método o el diseño? | Compras | 11-04-2026 |  |  |  |
| H-19 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 21-10-2026 |  |  |  |
| H-20 | R-32 | El plano y R-32 no dicen lo mismo | Contradicción | Corregir | diseño, 9.2 | El requisito pide 4 ref. y el plano lleva 5 ref.. | ¿Cuál de los dos manda? | Diseño mecánico | 31-08-2026 | Se cambia el requisito | Diseño mecánico | 09-09-2026 |
| H-21 | R-33 | R-33 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 10.6 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 20-06-2026 |  |  |  |
| H-22 | R-34 | La cantidad de «Fusible térmico» no coincide | Contradicción | Corregir | diseño, 10.2 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Compras | 19-05-2026 | Se cambia el diseño | Calidad | 25-07-2026 |
