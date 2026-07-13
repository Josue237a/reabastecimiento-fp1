# Sistema de Alerta de Reabastecimiento y Quiebre de Stock

Trabajo Final del curso **Fundamentos de Programacion 1 (2615)** — Ingenieria de Sistemas, UPC.
Autor: **Josue Quevedo**

## Descripcion
Programa en Python que automatiza la deteccion de quiebres de stock. Recorre el catalogo de
productos, compara el stock actual contra el punto de reorden y sugiere que productos
reabastecer y por que monto, entregando un analisis de la informacion.

## Estructuras de programacion aplicadas
- **Repetitivas:** `for` (recorrido del catalogo) y `while` (menu y registro de productos).
- **Selectivas:** `if / elif / else` para clasificar el stock en OK / CRITICO / QUIEBRE.
- **Arreglos:** listas paralelas de productos.
- **Cadenas:** manejo de codigos SKU y nombres.
- **Contadores y acumuladores:** operador `+=`.

## Como ejecutar
```bash
python sistema_reabastecimiento.py
```
Opcion 1: analizar el stock y generar el reporte.
Opcion 2: agregar productos al catalogo.
Opcion 3: salir.
