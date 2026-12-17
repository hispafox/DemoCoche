---
tipo: sistema
---

# Datos para probar

Con qué se prueba cada skill. Todo está ya en el vault, y los ficheros sueltos, en `demos/ficheros/`.

Trabaja en una rama para poder volver atrás:

```
Crea una rama que se llame pruebas y trabaja en ella.
```

## Los ficheros sueltos

| Fichero | Para qué | Dónde está la gracia |
|---|---|---|
| `Motor de rueda MR-500.docx` | [[Skill importar-documento\|importar-documento]] | Trae el precio que falta en las piezas del coche |
| `Ofertas de motores del coche.xlsx` | [[Skill importar-documento\|importar-documento]] | Tres ofertas. La más barata pide diez motores, y cada coche lleva cuatro |
| `Conector de potencia CP-60.pdf` | [[Skill importar-documento\|importar-documento]] | El conector aguanta 60 A, y el coche pide 43,9 |
| `Notas reunión del coche.txt` | [[Skill acta-reunion\|acta-reunion]] | De la quinta rueda se habla mucho y no se decide |
| `Notas reunión de la tostadora.txt` | [[Skill acta-reunion\|acta-reunion]] | Software retira su idea y después duda |
| `Transcripción seguimiento semanal.txt` | [[Agente gestor\|gestor]] | Varios proyectos en una reunión, y una fase que no es verdad |
| `Notas visita al cliente del coche.txt` | [[Skill acta-reunion\|acta-reunion]] | Uno dice que sí al peso y otro que hay que mirarlo. No es una decisión |
| `Encargo del remolque.txt` | [[Skill nuevo-proyecto\|nuevo-proyecto]] | No trae el coste, y hay una duda de seguridad |
| `Captura del chasis.jpg` | [[Skill imagenes\|imagenes]] | Enseña un anclaje que no está en el diseño |

## Skill por skill

| Skill | Con qué | Qué se pide |
|---|---|---|
| [[Skill consultar\|consultar]] | Los 47 proyectos. Para ver dos valores distintos, el cable de red de la tostadora: 0,75 mm² en el diseño y 1,5 mm² en el escandallo | «¿Qué fusible general lleva el coche?» |
| [[Skill estado-proyecto\|estado-proyecto]] | El coche, que tiene de todo. La cafetera de cápsulas (P-104), que dice Producción y no ha entregado nada. La nevera para vinos (P-223), que va bien | «¿Cómo va el coche?» |
| [[Skill novedades\|novedades]] | El coche: un cambio aplicado, cuatro propuestas abiertas y una rechazada | «Soy de Electrónica. ¿Qué ha cambiado en el coche y qué me toca?» |
| [[Skill proponer-cambio\|proponer-cambio]] | Cualquier proyecto. Para ver que encuentra las repetidas, propón la música de la tostadora, que ya está | «Quiero proponer que el coche lleve una luz de marcha atrás. Soy de Calidad.» |
| [[Skill revisar-propuestas\|revisar-propuestas]] | Cuatro propuestas abiertas en la tostadora y cuatro en el coche. Dos del coche se tocan: la rueda y la batería | «Revisa las propuestas de la tostadora de dos ranuras.» |
| [[Skill aplicar-cambio\|aplicar-cambio]] | Uno revisado y sin decidir: [[P-104 Regulador de 12 V de otro proveedor]]. Uno aprobado y sin aplicar: [[P-211 Etiqueta de superficie caliente]]. Uno para rechazar: [[P-101 Música y luces al terminar]] | «Soy Marta Ruiz, de Dirección. Apruebo el regulador de 12 V de la cafetera de cápsulas. Aplícalo.» |
| [[Skill tareas\|tareas]] | 418 tareas en 47 proyectos. Las que esperan a otra: la T-01 de la tostadora y la T-05 del coche | «¿Qué tiene pendiente Compras en el coche?» |
| [[Skill riesgos\|riesgos]] | El coche, con cinco riesgos abiertos, y los demás proyectos con los suyos | «¿Qué nos puede parar el segundo prototipo del coche?» |
| [[Skill informe-semanal\|informe-semanal]] | Once familias. Café y bebidas tiene retrasos, vencimientos y una propuesta revisada | «Prepárame el informe semanal de la familia Café y bebidas.» |
| [[Skill acta-reunion\|acta-reunion]] | Cuatro notas en sucio en `demos/ficheros/`: la del coche, la de la tostadora, una transcripción de varios proyectos y una visita al cliente en la que nadie decide. Y cuatro actas hechas para comparar | «Haz el acta con las notas de demos/ficheros/Notas reunión de la tostadora.txt.» |
| [[Skill pasar-de-fase\|pasar-de-fase]] | Uno que puede pasar: la nevera para vinos (P-223). Uno al que le falta poco: el coche. Uno en el que la ficha y el plan no coinciden: la cafetera de cápsulas (P-104) | «¿Qué le falta al coche para pasar a Validación?» |
| [[Skill preparar-fabricacion\|preparar-fabricacion]] | Quince productos con su documento de fabricación y el coche. Hoy ninguno tiene todas las piezas: si bajas a 5 unidades, faltan menos | «¿Podemos fabricar 50 cafeteras de cápsulas?» |
| [[Skill panel\|panel]] | Cierra una tarea o rechaza una propuesta y vuelve a pedirlo: la cuenta baja en uno | «Pon al día el panel.» |
| [[Skill importar-documento\|importar-documento]] | Un Word, `Motor de rueda MR-500.docx`; un Excel, `Ofertas de motores del coche.xlsx`, y un PDF, `Conector de potencia CP-60.pdf`, en `demos/ficheros/` | «Mete en el proyecto del coche el Excel demos/ficheros/Ofertas de motores del coche.xlsx. Es de Compras.» |
| [[Skill entregar-word\|entregar-word]] | La tostadora, para verlo bien. La sandwichera (P-211), para ver el aviso | «Sácame en Word el diseño base de la tostadora de dos ranuras.» |
| [[Skill completar-proyecto\|completar-proyecto]] | El coche, con huecos por dentro. Para uno al que le falte un documento entero, bórralo en la rama de clase | «¿Está completa la documentación del coche?» |
| [[Skill nuevo-proyecto\|nuevo-proyecto]] | El encargo del remolque, en `demos/ficheros/` | «Empieza un proyecto con el encargo de demos/ficheros/Encargo del remolque.txt.» |
| [[Skill nueva-ficha\|nueva-ficha]] | Los tres proveedores del Excel de ofertas, que no tienen ficha. Para ver que encuentra los que ya están, pídele el alta de «Reles Orvalle» | «Da de alta a Motores Alcaraván como proveedor, con los datos de demos/ficheros/Ofertas de motores del coche.xlsx.» |
| [[Skill imagenes\|imagenes]] | La captura del chasis, las dos fotos del coche por debajo y una foto por producto | «Guarda en el coche la captura demos/ficheros/Captura del chasis.jpg. Es del chasis, versión 2, de Mecánica.» |
| [[Skill diagramas\|diagramas]] | Los `Diagramas` de los 47 proyectos. El más completo, [[P-301 Diagramas]] | «Hazme un diagrama de lo que hace el coche cuando un motor deja de contestar.» |

## Agente por agente

| Agente | Qué se le pide | Lo primero que tiene que decir |
|---|---|---|
| [[Agente mecanica\|mecanica]] | «Pregúntale a mecanica qué le parece la batería de 120 Ah del coche.» | Son 8 kg más: de 320 a 328 kg en vacío, con un límite de 330 (R01). |
| [[Agente electronica\|electronica]] | «Pregúntale a electronica si el coche aguanta una quinta rueda.» | No con lo que hay: 54,1 A con un fusible de 50 A. |
| [[Agente software\|software]] | «Pregúntale a software qué cambia en el programa con una quinta rueda.» | El número de motores está fijo en cuatro. |
| [[Agente calidad\|calidad]] | «Pregúntale a calidad qué le parece subir el coche a 30 km/h.» | Choca con el requisito R06, que es del cliente: 25 km/h como máximo. |
| [[Agente compras\|compras]] | «Pregúntale a compras qué supone pedir ya los motores del coche.» | Que están sin oferta, sin proveedor y sin precio. |
| [[Agente fabricacion\|fabricacion]] | «Pregúntale a fabricacion si podemos montar ya el segundo prototipo del coche.» | No: faltan seis referencias, y los motores no tienen proveedor. |
| [[Agente documentalista\|documentalista]] | «Pídele al documentalista qué requisitos de la tostadora de dos ranuras no tienen ningún ensayo.» | Seis: R08, R13, R22, R26, R28 y R35. |
| [[Agente gestor\|gestor]] | «Pídele al gestor el informe semanal de la familia Café y bebidas.» | Un informe, con lo que hay que decidir lo primero. |
| [[Agente delineante\|delineante]] | «Pídele al delineante que compruebe si los planos y los esquemas del coche están al día.» | Los planos, uno por uno, con el documento y la versión. |

Las cuentas son del 17-12-2026. Las que dependen de la fecha, como los retrasos, cambian con los días.
