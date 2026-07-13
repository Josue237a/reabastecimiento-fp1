# -*- coding: utf-8 -*-
# =============================================================================
#  TRABAJO FINAL - 1FIS0274 FUNDAMENTOS DE PROGRAMACION 1
#  Proyecto : Sistema de Alerta de Reabastecimiento y Quiebre de Stock
#  Autor    : Josue Quevedo - Ingenieria de Sistemas (UPC)
#  Descripcion:
#     Automatiza la deteccion de productos en riesgo de quiebre de stock.
#     Recorre el catalogo (arreglos), compara el stock actual contra el punto
#     de reorden (estructura selectiva), calcula la cantidad y el monto a
#     reabastecer (acumuladores) y entrega un analisis de la informacion.
#
#  Estructuras de Fundamentos de Programacion 1 evidenciadas:
#     - Secuenciales : asignaciones y calculos paso a paso.
#     - Selectivas   : if / elif / else para clasificar el estado del stock.
#     - Repetitivas  : while (menu principal) y for (recorrido del catalogo).
#     - Arreglos     : listas paralelas (sku, nombre, stock, reorden, etc.).
#     - Cadenas      : manejo de codigos SKU y nombres de producto (str).
# =============================================================================


# -----------------------------------------------------------------------------
# 1) ARREGLOS (LISTAS PARALELAS) - Datos precargados del catalogo
#    Cada posicion i representa a un mismo producto en todas las listas.
# -----------------------------------------------------------------------------
sku          = ["SKU-001", "SKU-002", "SKU-003", "SKU-004", "SKU-005", "SKU-006"]
nombre       = ["Teclado USB", "Mouse Optico", "Monitor 24\"", "Cable HDMI", "Laptop i5", "Audifonos"]
stock_actual = [12,          0,             3,             40,           2,           0]
punto_reorden= [10,          5,             4,             15,           3,           6]
stock_maximo = [30,          20,            10,            60,           8,           25]
precio_unit  = [55.0,        30.0,          650.0,         18.0,         2800.0,      45.0]


# -----------------------------------------------------------------------------
# 2) FUNCION DE ANALISIS - Aqui vive la ITERACION principal (for)
# -----------------------------------------------------------------------------
def analizar_stock():
    """Recorre el catalogo con un bucle FOR y clasifica cada producto.
    Usa contadores y acumuladores para producir el analisis de la informacion.
    """
    # --- Inicializacion de contadores y acumuladores (antes del bucle) ---
    total_productos   = len(sku)
    en_quiebre        = 0      # contador: productos con stock = 0
    en_critico        = 0      # contador: productos por debajo/igual al reorden
    en_ok             = 0      # contador: productos con stock suficiente
    monto_reabastecer = 0.0    # acumulador: valorizacion (S/) de la compra sugerida
    unidades_comprar  = 0      # acumulador: total de unidades a reponer

    print("\n" + "=" * 78)
    print("  REPORTE DE REABASTECIMIENTO Y QUIEBRE DE STOCK")
    print("=" * 78)
    print(f"{'SKU':<9}{'PRODUCTO':<16}{'STOCK':>6}{'REORD':>6}{'ESTADO':>12}{'REPONER':>9}{'MONTO S/':>11}")
    print("-" * 78)

    # --- ITERACION PRINCIPAL: recorre TODOS los productos del arreglo ---
    for i in range(total_productos):
        # --- ESTRUCTURA SELECTIVA: clasifica el estado del stock ---
        if stock_actual[i] == 0:
            estado = "QUIEBRE"
            en_quiebre += 1
        elif stock_actual[i] <= punto_reorden[i]:
            estado = "CRITICO"
            en_critico += 1
        else:
            estado = "OK"
            en_ok += 1

        # --- Calculo de reposicion solo si el producto lo necesita ---
        if estado == "QUIEBRE" or estado == "CRITICO":
            cantidad = stock_maximo[i] - stock_actual[i]   # cuanto comprar
            costo    = cantidad * precio_unit[i]           # cuanto cuesta
            unidades_comprar  += cantidad                  # acumula unidades
            monto_reabastecer += costo                     # acumula soles
        else:
            cantidad = 0
            costo    = 0.0

        # --- Salida de una fila del reporte ---
        print(f"{sku[i]:<9}{nombre[i]:<16}{stock_actual[i]:>6}{punto_reorden[i]:>6}"
              f"{estado:>12}{cantidad:>9}{costo:>11.2f}")

    # --- ANALISIS DE LA INFORMACION (despues del bucle) ---
    print("-" * 78)
    print("  RESUMEN DEL ANALISIS")
    print("-" * 78)
    print(f"  Total de productos analizados : {total_productos}")
    print(f"  En QUIEBRE (stock = 0)        : {en_quiebre}")
    print(f"  En estado CRITICO            : {en_critico}")
    print(f"  En estado OK                 : {en_ok}")

    en_riesgo = en_quiebre + en_critico
    porcentaje_riesgo = (en_riesgo / total_productos) * 100
    print(f"  Productos en riesgo          : {en_riesgo} ({porcentaje_riesgo:.1f}% del catalogo)")
    print(f"  Unidades totales a reponer   : {unidades_comprar}")
    print(f"  Inversion sugerida de compra : S/ {monto_reabastecer:.2f}")

    # --- Conclusion automatica segun el nivel de riesgo ---
    if porcentaje_riesgo >= 50:
        print("  CONCLUSION: Riesgo ALTO. Se requiere una orden de compra URGENTE.")
    elif porcentaje_riesgo > 0:
        print("  CONCLUSION: Riesgo MODERADO. Programar reabastecimiento esta semana.")
    else:
        print("  CONCLUSION: Inventario saludable. No se requieren compras.")
    print("=" * 78 + "\n")


# -----------------------------------------------------------------------------
# 3) FUNCION PARA AGREGAR PRODUCTOS - Iteracion abierta (while)
# -----------------------------------------------------------------------------
def agregar_productos():
    """Permite registrar nuevos productos usando un bucle WHILE.
    El registro continua hasta que el usuario escriba 'FIN' como SKU.
    """
    print("\n-- Registro de nuevos productos (escriba 'FIN' en SKU para terminar) --")
    codigo = input("SKU del producto: ").strip().upper()   # cadena

    # --- ITERACION ABIERTA: no sabemos cuantos productos se agregaran ---
    while codigo != "FIN":
        nom  = input("  Nombre           : ").strip()
        s    = int(input("  Stock actual     : "))
        r    = int(input("  Punto de reorden : "))
        smax = int(input("  Stock maximo     : "))
        p    = float(input("  Precio unitario  : "))

        # Se agregan los datos a cada arreglo (misma posicion en todos)
        sku.append(codigo)
        nombre.append(nom)
        stock_actual.append(s)
        punto_reorden.append(r)
        stock_maximo.append(smax)
        precio_unit.append(p)
        print("  -> Producto agregado.\n")

        codigo = input("SKU del producto: ").strip().upper()

    print("Registro finalizado.\n")


# -----------------------------------------------------------------------------
# 4) PROGRAMA PRINCIPAL - Menu con iteracion controlada (while)
# -----------------------------------------------------------------------------
def main():
    opcion = ""
    # --- ITERACION DEL MENU: se repite hasta elegir la opcion de salida ---
    while opcion != "3":
        print("========== SISTEMA DE ALERTA DE REABASTECIMIENTO ==========")
        print("  1. Analizar stock y generar reporte")
        print("  2. Agregar productos al catalogo")
        print("  3. Salir")
        opcion = input("Seleccione una opcion (1-3): ").strip()

        if opcion == "1":
            analizar_stock()
        elif opcion == "2":
            agregar_productos()
        elif opcion == "3":
            print("Gracias por usar el sistema. Hasta pronto.")
        else:
            print(">> Opcion invalida. Intente nuevamente.\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
