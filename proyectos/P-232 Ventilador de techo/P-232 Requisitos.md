---
tipo: requisitos
proyecto: P-232
original: material/CLING-cartera-40-productos.xlsx
---

# P-232 Requisitos

Proyecto: [[P-232 Ventilador de techo]]

| Requisito | Área | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Mecánica | La masa total no pasa de 6,2 kg | 6,2 | kg | Como máximo | Cliente | 4.2 | C09 | Sin ensayo |  |
| R-02 | Mecánica | El conjunto aguanta una caída de 100 mm sobre superficie dura | 100 | mm | Como mínimo | Cliente | 4.2 | C17, C24, C29 | Parcial | Falta el informe del laboratorio |
| R-03 | Mecánica | La carcasa soporta una fuerza de 900 N en el centro de la tapa | 900 | N | Como mínimo | Diseño | 4.2 | C04, C11, C24 | Con ensayo |  |
| R-04 | Mecánica | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | 4.6 | C28 | Con ensayo |  |
| R-05 | Mecánica | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | 4.2 | C19, C25 | Con ensayo |  |
| R-06 | Mecánica | El par de apriete de los tornillos de cierre llega a 8 N·m | 8 | N·m | Como mínimo | Fabricación | 4.4 | C08, C16, C29 | Con ensayo |  |
| R-07 | Mecánica | El mecanismo aguanta 50000 ciclos de uso | 50000 | ciclos | Como mínimo | Cliente | 4.6 | C26 | Sin ensayo |  |
| R-08 | Mecánica | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | 4.5 | C17 | Con ensayo |  |
| R-09 | Térmica | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | 5.5 | C04, C09, C27 | Parcial | Falta medirlo después del ensayo de vida |
| R-10 | Térmica | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | 5.1 | C07, C08, C14 | Con ensayo |  |
| R-11 | Térmica | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | 5.2 | C13 | Con ensayo |  |
| R-12 | Térmica | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | 5.6 | C05, C08 | Parcial | Solo se ha hecho en vacío |
| R-13 | Electrónica | El consumo no pasa de 65 W | 65 | W | Como máximo | Cliente | 6.6 | C03, C09, C14 | Parcial | Solo se ha hecho en vacío |
| R-14 | Electrónica | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | 6.4 | C25, C29 | Sin ensayo |  |
| R-15 | Electrónica | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | 6.4 | C17, C23 | Con ensayo |  |
| R-16 | Electrónica | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | 6.2 | C07 | Con ensayo |  |
| R-17 | Electrónica | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | 6.1 | C19, C26 | Parcial | Solo se ha hecho en vacío |
| R-18 | Electrónica | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | 6.1 | C05 | Sin ensayo |  |
| R-19 | Electrónica | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | 6.4 | C10 | Sin ensayo |  |
| R-20 | Electrónica | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | 6.6 | C17 | Parcial | Falta hacerlo a la temperatura más alta |
| R-21 | Software | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | 7.4 | C06, C10 | Sin ensayo |  |
| R-22 | Software | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | 7.4 | C09, C10 | Con ensayo |  |
| R-23 | Software | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | 7.5 | C09, C24 | Con ensayo |  |
| R-24 | Software | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | 7.4 | C08, C21, C28 | Con ensayo |  |
| R-25 | Software | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | 7.3 | C18 | Con ensayo |  |
| R-26 | Ambiente | El ruido a un metro no pasa de 48 dB | 48 | dB | Como máximo | Cliente | 8.4 | C03, C12, C23 | Sin ensayo |  |
| R-27 | Ambiente | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | 8.2 | C01, C11, C22 | Parcial | Falta medirlo después del ensayo de vida |
| R-28 | Ambiente | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | 8.4 | C02, C06, C11 | Parcial | Falta el informe del laboratorio |
| R-29 | Ambiente | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | 8.3 | C01, C19 | Con ensayo |  |
| R-30 | Fabricación | El montaje de una unidad no pasa de 90 min | 90 | min | Como máximo | Fabricación | 9.1 | C02 | Con ensayo |  |
| R-31 | Fabricación | El coste de materiales no pasa de 59 € | 59 | € | Como máximo | Cliente | 9.1 | C15, C17, C18 | Parcial | Falta hacerlo a la temperatura más alta |
| R-32 | Fabricación | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | 9.2 | C20, C26 | Con ensayo |  |
| R-33 | Calidad | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | 10.1 | C03, C24, C30 | Sin ensayo |  |
| R-34 | Calidad | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | 10.6 | C08, C10 | Sin ensayo |  |
| R-35 | Calidad | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | 10.1 | C08, C24 | Con ensayo |  |
