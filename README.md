# programa-python

**Fase 5 - Evaluación Final POA**

- **Curso:** Fundamentos de Programación (213022) - UNAD
- **Estudiante:** Cristian Alexander Manrique Sepúlveda
- **Grupo:** 213022_424
- **Programa:** Ingeniería de Sistemas

## Problema 3: Reabastecimiento de inventario

El programa tiene una matriz con el inventario de 6 artículos con el formato
[código, nombre, stock actual, stock mínimo].

La función `cantidad_a_pedir()` calcula cuánto se debe pedir de cada artículo:

- Si el stock actual es menor que el stock mínimo: se pide stock mínimo - stock actual
- Si el stock actual es mayor o igual al stock mínimo: se pide 0

Al final se muestra un reporte con el nombre de cada artículo y la cantidad a pedir.

## Cómo ejecutarlo

```
python fase5_problema3.py
```
