---
tipo: hallazgos
proyecto: P-231
original: material/CLING-cartera-40-productos.xlsx
---

# P-231 Hallazgos

Proyecto: [[P-231 Ventilador de torre]]

| Hallazgo | Requisito | Frase | Tipo | Gravedad | Dónde | Qué se ve | Pregunta | Lo vio | Abierto | Decisión | Decide | Cerrado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-01 | R-02 | El manual redondea el dato de R-02 | Contradicción | Observación | diseño, 4.2 | El manual dice «unos 800 mm» y el requisito, 800 mm. | ¿Se pone el valor exacto en el manual? | Calidad | 28-06-2026 | Se acepta | Software | 10-08-2026 |
| H-02 | R-03 | El precio de «Eje de acero de 6 mm» está sin confirmar | Hueco | Observación | diseño, 4.2 | Los 1,03 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Compras | 15-09-2026 | Se acepta | Diseño mecánico | 20-09-2026 |
| H-03 | R-04 | La cantidad de «Junta tórica» no coincide | Contradicción | Corregir | diseño, 4.5 | La lista de piezas lleva 2 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 11-07-2025 | Se cambia el diseño | Electrónica | 02-08-2025 |
| H-04 | R-07 | La cantidad de «Cable de red con clavija» no coincide | Contradicción | Corregir | diseño, 4.5 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Electrónica | 17-11-2025 | Se cambia el diseño | Compras | 17-12-2025 |
| H-05 | R-08 | El manual redondea el dato de R-08 | Contradicción | Observación | diseño, 4.3 | El manual dice «unos 20 N» y el requisito, 20 N. | ¿Se pone el valor exacto en el manual? | Software | 21-07-2025 | Se acepta | Compras | 21-09-2025 |
| H-06 | R-09 | El manual redondea el dato de R-09 | Contradicción | Observación | diseño, 5.2 | El manual dice «unos 60 °C» y el requisito, 60 °C. | ¿Se pone el valor exacto en el manual? | Compras | 09-12-2025 | Se cambia el diseño | Diseño mecánico | 27-01-2026 |
| H-07 | R-09 | «Relé de 12 V» depende de un solo proveedor | Duda técnica | Observación | diseño, 5.2 | Solo la sirve Transformadores Peñalara Baja, en 12 días. | ¿Se busca una segunda fuente? | Diseño mecánico | 06-12-2025 |  |  |  |
| H-08 | R-14 | «Resistencia de 1 %» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.5 | Solo la sirve Componentes Levadía, en 25 días. | ¿Se busca una segunda fuente? | Electrónica | 29-08-2025 | Se cambia el diseño | Diseño mecánico | 21-10-2025 |
| H-09 | R-14 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 6.5 | Los 2,87 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Software | 18-01-2026 | Se cambia el requisito | Diseño mecánico | 30-01-2026 |
| H-10 | R-15 | R-15 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 6.2 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Software | 02-12-2026 | Se cambia el requisito | Diseño mecánico | 11-12-2026 |
| H-11 | R-16 | El precio de «Placa de control» está sin confirmar | Hueco | Observación | diseño, 6.2 | Los 2,87 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 12-01-2026 | Se acepta | Compras | 14-03-2026 |
| H-12 | R-16 | El manual redondea el dato de R-16 | Contradicción | Observación | diseño, 6.2 | El manual dice «unos 0 Ω» y el requisito, 0,1 Ω. | ¿Se pone el valor exacto en el manual? | Software | 18-06-2026 | Se cambia el diseño | Compras | 12-08-2026 |
| H-13 | R-18 | El precio de «Etiqueta de características» está sin confirmar | Hueco | Observación | diseño, 6.3 | Los 0,05 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Diseño mecánico | 21-11-2025 | Se cambia el diseño | Electrónica | 14-01-2026 |
| H-14 | R-18 | Falta la tolerancia de «Pulsador» | Hueco | Corregir | diseño, 6.3 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Diseño mecánico | 31-07-2026 | Se cambia el requisito | Compras | 22-09-2026 |
| H-15 | R-20 | «Casquillo de bronce» depende de un solo proveedor | Duda técnica | Observación | diseño, 6.6 | Solo la sirve Mecanizados Albariza, en 12 días. | ¿Se busca una segunda fuente? | Calidad | 05-12-2025 | Se acepta | Software | 01-02-2026 |
| H-16 | R-20 | La cantidad de «Microcontrolador de 8 bits» no coincide | Contradicción | Corregir | diseño, 6.6 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Software | 14-01-2026 | Se cambia el diseño | Electrónica | 30-03-2026 |
| H-17 | R-23 | El plano y R-23 no dicen lo mismo | Contradicción | Corregir | diseño, 7.5 | El requisito pide 1000 eventos y el plano lleva 1100 eventos. | ¿Cuál de los dos manda? | Electrónica | 09-12-2025 | Se cambia el diseño | Calidad | 24-12-2025 |
| H-18 | R-23 | Falta la tolerancia de «Placa de control» | Hueco | Corregir | diseño, 7.5 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Calidad | 07-09-2026 | Se cambia el requisito | Software | 27-10-2026 |
| H-19 | R-26 | Falta la tolerancia de «Regulador de 5 V» | Hueco | Corregir | diseño, 8.2 | El plano da la medida nominal y deja la tolerancia en blanco. | ¿Qué tolerancia admite el montaje? | Electrónica | 21-08-2026 | Se cambia el requisito | Software | 15-10-2026 |
| H-20 | R-27 | El plano y R-27 no dicen lo mismo | Contradicción | Corregir | diseño, 8.2 | El requisito pide 24 h y el plano lleva 21,6 h. | ¿Cuál de los dos manda? | Software | 21-09-2025 | Se cambia el requisito | Software | 26-09-2025 |
| H-21 | R-28 | No se sabe cómo envejece lo que pide R-28 | Duda técnica | Corregir | diseño, 8.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 26-06-2026 | Se acepta | Software | 21-07-2026 |
| H-22 | R-29 | La cantidad de «Caja de cartón» no coincide | Contradicción | Corregir | diseño, 8.6 | La lista de piezas lleva 1 y el diseño habla de 3. | ¿Se corrige la lista o el diseño? | Diseño mecánico | 28-02-2026 |  |  |  |
| H-23 | R-30 | No se sabe cómo envejece lo que pide R-30 | Duda técnica | Corregir | diseño, 9.1 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Compras | 01-08-2026 | Se cambia el diseño | Software | 13-08-2026 |
| H-24 | R-30 | R-30 no dice en qué condiciones se mide | Hueco | Corregir | diseño, 9.1 | No consta la temperatura del laboratorio ni la tensión de alimentación. | ¿En qué condiciones se da por bueno? | Diseño mecánico | 17-04-2026 |  |  |  |
| H-25 | R-32 | No se sabe cómo envejece lo que pide R-32 | Duda técnica | Corregir | diseño, 9.3 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Software | 09-11-2026 | Se cambia el diseño | Diseño mecánico | 02-12-2026 |
| H-26 | R-32 | El precio de «Diodo rectificador» está sin confirmar | Hueco | Observación | diseño, 9.3 | Los 0,04 € salen de una oferta sin fecha. | ¿Quién pide una oferta nueva? | Calidad | 12-03-2026 | Se acepta | Diseño mecánico | 20-05-2026 |
| H-27 | R-33 | No se sabe cómo envejece lo que pide R-33 | Duda técnica | Corregir | diseño, 10.6 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Calidad | 05-05-2026 | Se acepta | Software | 16-06-2026 |
| H-28 | R-34 | El manual redondea el dato de R-34 | Contradicción | Observación | diseño, 10.1 | El manual dice «unos 50 pasadas» y el requisito, 50 pasadas. | ¿Se pone el valor exacto en el manual? | Compras | 05-06-2026 |  |  |  |
| H-29 | R-35 | No se sabe cómo envejece lo que pide R-35 | Duda técnica | Corregir | diseño, 10.2 | Todas las medidas son de muestras nuevas. | ¿Hace falta medirlo después del ensayo de vida? | Electrónica | 10-12-2026 | Se acepta | Diseño mecánico | 11-12-2026 |
