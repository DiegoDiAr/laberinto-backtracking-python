"""
Evaluacion T3 - Analisis de Algoritmos
Problema 1: Laberinto del raton con backtracking.

Reglas:
- Inicio: esquina inferior izquierda (I)
- Final: esquina superior izquierda (F)
- Orden de movimientos: abajo, derecha, arriba, izquierda
- Celdas 0 son paredes.
- Celdas 1 permiten paso normal.
- Celdas -1 quitan 1 vida y celdas -2 quitan 2 vidas.
- I y F equivalen a valor 1, pero no descuentan vida.
- Si las vidas llegan a 0, el camino es inviable.
"""

from copy import deepcopy
from textwrap import wrap

LABERINTO = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2,  0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,  1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,  1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1,  0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,  1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1],
]

FILAS = len(LABERINTO)
COLUMNAS = len(LABERINTO[0])
INICIO = (8, 0)
FIN = (0, 0)
VIDAS_INICIALES = 3

# Orden pedido en el enunciado: abajo, derecha, arriba e izquierda.
MOVIMIENTOS = [
    (1, 0, "abajo"),
    (0, 1, "derecha"),
    (-1, 0, "arriba"),
    (0, -1, "izquierda"),
]


def costo_celda(valor):
    """Devuelve cuantas vidas se pierden al entrar a una celda."""
    if valor == -1:
        return 1
    if valor == -2:
        return 2
    return 0


def imprimir_matriz(matriz):
    """Imprime una matriz alineada."""
    for fila in matriz:
        print(" ".join(f"{str(celda):>2}" for celda in fila))
    print()


def matriz_con_ruta(ruta):
    """Crea una matriz con la ruta encontrada marcada con '*' para mostrar la salida."""
    solucion = deepcopy(LABERINTO)
    for fila, columna in ruta:
        if (fila, columna) not in (INICIO, FIN):
            solucion[fila][columna] = "*"
    return solucion


def matriz_del_paso(ruta_parcial):
    """Crea una matriz para mostrar el avance paso a paso."""
    paso = deepcopy(LABERINTO)
    for fila, columna in ruta_parcial[:-1]:
        if (fila, columna) not in (INICIO, FIN):
            paso[fila][columna] = "."
    fila_actual, columna_actual = ruta_parcial[-1]
    if (fila_actual, columna_actual) not in (INICIO, FIN):
        paso[fila_actual][columna_actual] = "R"
    return paso


def es_posicion_valida(fila, columna, visitados):
    """Valida limites, paredes y celdas ya visitadas."""
    if fila < 0 or fila >= FILAS or columna < 0 or columna >= COLUMNAS:
        return False
    if LABERINTO[fila][columna] == 0:
        return False
    if (fila, columna) in visitados:
        return False
    return True


def backtracking(fila, columna, vidas, visitados, ruta, historial):
    """Busca la salida usando backtracking."""
    if not es_posicion_valida(fila, columna, visitados):
        return False

    vidas_restantes = vidas - costo_celda(LABERINTO[fila][columna])

    # Si llega a 0 vidas, el camino no es viable.
    if vidas_restantes <= 0:
        return False

    visitados.add((fila, columna))
    ruta.append((fila, columna))

    historial.append((len(historial) + 1, fila, columna, vidas_restantes, list(ruta)))

    if (fila, columna) == FIN:
        return True

    for df, dc, _nombre in MOVIMIENTOS:
        nueva_fila = fila + df
        nueva_columna = columna + dc
        if backtracking(nueva_fila, nueva_columna, vidas_restantes, visitados, ruta, historial):
            return True

    # Si ninguna opcion sirve, retrocede.
    ruta.pop()
    visitados.remove((fila, columna))
    return False


def resolver_laberinto():
    visitados = set()
    ruta = []
    historial = []

    print("LABERINTO ORIGINAL")
    imprimir_matriz(LABERINTO)
    print("Reglas principales:")
    print("- Inicio: I en (8, 0)")
    print("- Final: F en (0, 0)")
    print("- Vidas iniciales: 3")
    print("- Orden de movimiento: abajo, derecha, arriba, izquierda")
    print("- R = posicion actual, . = camino recorrido, * = ruta solucion")
    print("=" * 70)

    existe_solucion = backtracking(INICIO[0], INICIO[1], VIDAS_INICIALES, visitados, ruta, historial)

    print("AVANCE PASO A PASO")
    for numero, fila, columna, vidas, ruta_parcial in historial:
        print(f"Paso {numero}: posicion ({fila}, {columna}) | vidas restantes: {vidas}")
        imprimir_matriz(matriz_del_paso(ruta_parcial))

    print("=" * 70)
    if existe_solucion:
        print("RESULTADO: El raton SI logro encontrar la salida.")
        print(f"Vidas restantes al llegar: {historial[-1][3]}")
        print("Ruta encontrada:")
        ruta_texto = " -> ".join(f"({f},{c})" for f, c in ruta)
        for linea in wrap(ruta_texto, width=95):
            print(linea)
        print("\nMATRIZ DE SOLUCION")
        imprimir_matriz(matriz_con_ruta(ruta))
    else:
        print("RESULTADO: El raton NO logro encontrar una ruta viable.")
        print("MATRIZ SIN SOLUCION")
        imprimir_matriz(LABERINTO)


if __name__ == "__main__":
    resolver_laberinto()
