---
tipo: diseño
proyecto: P-301
departamento: Software
version: 1
---

# P-301 Software de control

Proyecto: [[P-301 Coche de reparto]]

## 1. Qué hace

Al encender el coche desde el cuadro, comprueba que los cuatro motores contestan. Después lee el pedal, reparte la potencia entre las ruedas y vigila que ninguna patine.

## 2. Reparto de potencia

En recto, cada motor recibe el 25 % de lo que pide el pedal. En curva, las ruedas de fuera reciben más que las de dentro.

## 3. Motores en el bus

| Motor | Rueda | Dirección |
|---|---|---|
| M1 | Delantera izquierda | 0x11 |
| M2 | Delantera derecha | 0x12 |
| M3 | Trasera izquierda | 0x13 |
| M4 | Trasera derecha | 0x14 |

El número de motores está fijo en el programa: cuatro.

## 4. Patinaje

El programa compara la velocidad de cada rueda con la media de las cuatro. Si una gira un 15 % más rápido, le baja la potencia.

## 5. Cuando algo falla

- Si un motor deja de contestar, el coche se para.
- Si se pierde la señal del pedal, se corta la potencia.
- Para salir de una parada hay que apagar y volver a encender, y la comprobación empieza de nuevo.

## 6. Puntos abiertos

- Ajustar el 15 % del patinaje con el suelo mojado.

## Historial

| Versión | Fecha | Qué cambia | Propuesta |
|---|---|---|---|
| 1 | 07-12-2026 | Documento de partida | |
