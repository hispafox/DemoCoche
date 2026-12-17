---
tipo: proceso
---

# Dar de alta

Que un proveedor, una familia o un departamento nuevos nazcan con la misma forma que los demás y enlazados donde toca.

| | |
|---|---|
| Quién | Compras, los proveedores. Quien lleva los proyectos, las familias. Dirección, los departamentos |
| Skills | [[Skills#nueva-ficha\|nueva-ficha]], y [[Skills#nuevo-proyecto\|nuevo-proyecto]] si es un proyecto |
| Qué queda escrito | La ficha, sus enlaces y, si es un departamento, su agente |

```mermaid
flowchart LR
    A[Hace falta<br/>algo nuevo] --> B{¿Ya existe?}
    B -- Sí --> C[Se usa<br/>el que hay]
    B -- No --> D[Ficha desde<br/>su plantilla]
    D --> E{¿Está bien?}
    E -- Sí --> F[Enlaces<br/>y panel]
    E -- No --> D
```

## Paso a paso

1. Se pide con lo que se sepa.
2. Claude busca si ya existe, también con un nombre parecido.
3. Enseña la ficha antes de guardarla.
4. La enlaza donde toca y pone al día el panel, que avisa si algo se ha quedado suelto.

## Cómo se pide

```
Da de alta a Motores Alcaraván como proveedor, con los datos de demos/ficheros/Ofertas de motores del coche.xlsx.
```

```
Abre una familia para los productos que trabajan con vapor.
```

```
Crea el departamento de Logística. Responde del embalaje, el almacén y el transporte.
```

Todos los procesos: [[Procesos]].
