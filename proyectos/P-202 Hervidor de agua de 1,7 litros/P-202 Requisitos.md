---
tipo: requisitos
proyecto: P-202
original: material/CLING-cartera-40-productos.xlsx
---

# P-202 Requisitos

Proyecto: [[P-202 Hervidor de agua de 1,7 litros]]

| Requisito | Área | Qué tiene que cumplir | Límite | Unidad | Sentido | Origen | Sección | Componentes | Cobertura | Qué falta |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Mecánica | La masa total no pasa de 1,3 kg | 1,3 | kg | Como máximo | Cliente | 4.1 | C03, C10 | Sin ensayo |  |
| R-02 | Mecánica | El conjunto aguanta una caída de 800 mm sobre superficie dura | 800 | mm | Como mínimo | Cliente | 4.6 | C02, C16, C29 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-03 | Mecánica | La carcasa soporta una fuerza de 250 N en el centro de la tapa | 250 | N | Como mínimo | Diseño | 4.3 | C06, C10 | Con ensayo |  |
| R-04 | Mecánica | La flecha máxima del soporte es de 1,5 mm con la carga de uso | 1,5 | mm | Como máximo | Diseño | 4.3 | C29 | Con ensayo |  |
| R-05 | Mecánica | La holgura entre piezas móviles no pasa de 0,4 mm | 0,4 | mm | Como máximo | Fabricación | 4.1 | C07 | Con ensayo |  |
| R-06 | Mecánica | El par de apriete de los tornillos de cierre llega a 1,2 N·m | 1,2 | N·m | Como mínimo | Fabricación | 4.1 | C21, C27 | Con ensayo |  |
| R-07 | Mecánica | El mecanismo aguanta 12000 ciclos de uso | 12000 | ciclos | Como mínimo | Cliente | 4.2 | C07, C13, C29 | Parcial | Falta medirlo después del ensayo de vida |
| R-08 | Mecánica | La fuerza para accionar el mando no pasa de 20 N | 20 | N | Como máximo | Cliente | 4.2 | C04, C24 | Con ensayo |  |
| R-09 | Térmica | Las zonas que se tocan no pasan de 60 °C | 60 | °C | Como máximo | Seguridad | 5.6 | C17, C22 | Con ensayo |  |
| R-10 | Térmica | El equipo funciona a 40 °C de temperatura ambiente | 40 | °C | Como mínimo | Cliente | 5.3 | C21, C30 | Con ensayo |  |
| R-11 | Térmica | El interior de la caja de control no pasa de 75 °C | 75 | °C | Como máximo | Diseño | 5.4 | C03 | Sin ensayo |  |
| R-12 | Térmica | El equipo llega a régimen antes de 120 s | 120 | s | Como máximo | Cliente | 5.1 | C13, C23 | Con ensayo |  |
| R-13 | Electrónica | El consumo no pasa de 2200 W | 2200 | W | Como máximo | Cliente | 6.4 | C03, C28 | Con ensayo |  |
| R-14 | Electrónica | El consumo en reposo no pasa de 0,5 W | 0,5 | W | Como máximo | Cliente | 6.2 | C05 | Con ensayo |  |
| R-15 | Electrónica | La resistencia de aislamiento llega a 7 MΩ | 7 | MΩ | Como mínimo | Seguridad | 6.1 | C10, C17, C24 | Con ensayo |  |
| R-16 | Electrónica | La continuidad de tierra no pasa de 0,1 Ω | 0,1 | Ω | Como máximo | Seguridad | 6.5 | C17 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-17 | Electrónica | La tensión de la alimentación de control se queda por encima de 4,75 V | 4,75 | V | Como mínimo | Diseño | 6.1 | C09, C10, C30 | Parcial | Falta probarlo con la tensión un 10 % por encima |
| R-18 | Electrónica | El rizado de la alimentación no pasa de 50 mV | 50 | mV | Como máximo | Diseño | 6.5 | C24 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-19 | Electrónica | Las pistas de potencia no se calientan más de 20 °C sobre el ambiente | 20 | °C | Como máximo | Diseño | 6.6 | C05, C07, C10 | Con ensayo |  |
| R-20 | Electrónica | El equipo arranca con la red al 90 % de su valor | 90 | % | Como máximo | Diseño | 6.1 | C22 | Con ensayo |  |
| R-21 | Software | El equipo responde a una pulsación antes de 150 ms | 150 | ms | Como máximo | Cliente | 7.4 | C04, C07 | Con ensayo |  |
| R-22 | Software | Tras un bloqueo, el control se reinicia antes de 500 ms | 500 | ms | Como máximo | Seguridad | 7.5 | C03, C05 | Con ensayo |  |
| R-23 | Software | El registro guarda al menos 1000 eventos | 1000 | eventos | Como mínimo | Cliente | 7.2 | C03, C24 | Con ensayo |  |
| R-24 | Software | El error de la medida de temperatura no pasa de 1,5 °C | 1,5 | °C | Como máximo | Cliente | 7.2 | C24 | Parcial | Falta el informe del laboratorio |
| R-25 | Software | Las pruebas automáticas cubren al menos el 80 % del código de control | 80 | % | Como mínimo | Calidad | 7.5 | C08, C15, C23 | Con ensayo |  |
| R-26 | Ambiente | El ruido a un metro no pasa de 68 dB | 68 | dB | Como máximo | Cliente | 8.2 | C23 | Con ensayo |  |
| R-27 | Ambiente | Las piezas metálicas aguantan 24 h en cámara de niebla salina | 24 | h | Como mínimo | Cliente | 8.6 | C03 | Con ensayo |  |
| R-28 | Ambiente | El equipo aguanta 10 min de goteo vertical sin que entre agua | 10 | min | Como mínimo | Cliente | 8.6 | C01, C14, C15 | Parcial | Falta probarlo con la tensión un 10 % por debajo |
| R-29 | Ambiente | El equipo aguanta 30 min de vibración por eje | 30 | min | Como mínimo | Cliente | 8.1 | C09, C13 | Con ensayo |  |
| R-30 | Fabricación | El montaje de una unidad no pasa de 12 min | 12 | min | Como máximo | Fabricación | 9.1 | C13, C15, C28 | Con ensayo |  |
| R-31 | Fabricación | El coste de materiales no pasa de 15 € | 15 | € | Como máximo | Cliente | 9.4 | C25, C27 | Con ensayo |  |
| R-32 | Fabricación | El número de referencias distintas de tornillo no pasa de 4 | 4 | ref. | Como máximo | Fabricación | 9.5 | C24, C27 | Parcial | Falta repetirlo con tres muestras más |
| R-33 | Calidad | La repetibilidad de la medida principal no pasa del 5 % | 5 | % | Como máximo | Calidad | 10.5 | C06, C25 | Con ensayo |  |
| R-34 | Calidad | El marcado se lee después de 50 pasadas con un paño húmedo | 50 | pasadas | Como mínimo | Calidad | 10.3 | C07, C10, C23 | Con ensayo |  |
| R-35 | Calidad | Cada unidad guarda su número de serie durante 10 años | 10 | años | Como mínimo | Calidad | 10.1 | C12, C27 | Parcial | Falta probarlo con la tensión un 10 % por encima |
