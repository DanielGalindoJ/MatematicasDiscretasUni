import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import random

# -----------------------------------------------------
# PROGRAMA FINAL DE MATEMÁTICAS DISCRETAS - RELACIONES
# -----------------------------------------------------

# ============ MÉTODOS DE MATRIZ ============

def crear_matriz(n):
    return np.zeros((n, n), dtype=int)

def llenar_matriz_teclado(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            while True:
                try:
                    val = int(input(f"Ingrese 0 o 1 para la posición ({i},{j}): "))
                    if val in (0, 1):
                        m[i][j] = val
                        break
                except:
                    pass
                print("Valor inválido. Solo 0 o 1.")
    return m

def llenar_matriz_random(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            m[i][j] = random.randint(0, 1)
    return m

# ============ OBTENER RELACIONES ============
def obtener_relaciones(m):
    relaciones = []
    for i in range(len(m)):
        for j in range(len(m)):
            if m[i][j] == 1:
                relaciones.append((i, j))
    return relaciones

# Reemplaza la función obtener_relaciones(m)
# def obtener_relaciones(m):
#     return list(map(tuple, np.argwhere(m == 1)))

# ============ PROPIEDADES RELACIONALES ============

def es_reflexiva(m):
    return all(m[i][i] == 1 for i in range(len(m)))

def es_irreflexiva(m):
    return all(m[i][i] == 0 for i in range(len(m)))

def es_simetrica(m):
    return np.array_equal(m, m.T)

def es_antisimetrica(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            if i != j and m[i][j] == 1 and m[j][i] == 1:
                return False
    return True

def es_asimetrica(m):
    if not es_irreflexiva(m):
        return False
    n = len(m)
    for i in range(n):
        for j in range(n):
            if m[i][j] == 1 and m[j][i] == 1:
                return False
    return True

def es_transitiva(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if m[i][j] == 1 and m[j][k] == 1 and m[i][k] != 1:
                    return False
    return True

# def es_transitiva(m):
#     m_squared = (np.dot(m, m) > 0).astype(int) 
#     return not np.any(m_squared > m)


def es_equivalencia(m):
    return es_reflexiva(m) and es_simetrica(m) and es_transitiva(m)

def es_comparabilidad(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            if i != j and m[i][j] == 0 and m[j][i] == 0:
                return False
    return True

def es_orden_parcial(m):
    return es_reflexiva(m) and es_antisimetrica(m) and es_transitiva(m)

def es_orden_total(m):
    return es_orden_parcial(m) and es_comparabilidad(m)

def es_orden_estricto(m):
    return es_irreflexiva(m) and es_transitiva(m)

# ============ GRAFO DIRIGIDO ============

def dibujar_grafo(relaciones):
    G = nx.DiGraph()
    G.add_edges_from(relaciones)
    nx.draw(G, with_labels=True, arrows=True, node_color="lightblue")
    plt.show()

# ============ MENÚ PRINCIPAL ============

def main():
    print("=== PROGRAMA - RELACIONES SOBRE CONJUNTOS ===")

    while True:
        try:
            n = int(input("Ingrese tamaño de matriz n (n>0): "))
            if n > 0:
                break
        except:
            pass
        print("Número inválido.")

    m = crear_matriz(n)

    print("\n1. Ingresar matriz manualmente")
    print("2. Generar matriz automáticamente")

    while True:
        op = input("Seleccione opción: ")
        if op == "1":
            m = llenar_matriz_teclado(m)
            break
        elif op == "2":
            m = llenar_matriz_random(m)
            break
        print("Opción inválida.")

    # Mostrar matriz
    print("\nMatriz ingresada:")
    print(m)

    # Relaciones
    relaciones = obtener_relaciones(m)
    print("\nRelaciones encontradas:", relaciones)

    # Propiedades
    print("\n=== PROPIEDADES ===")
    print("Reflexiva:", es_reflexiva(m))
    print("Irreflexiva:", es_irreflexiva(m))
    print("Simétrica:", es_simetrica(m))
    print("Antisimétrica:", es_antisimetrica(m))
    print("Asimétrica:", es_asimetrica(m))
    print("Transitiva:", es_transitiva(m))
    print("Equivalencia:", es_equivalencia(m))

    # Relaciones de orden
    print("\n=== RELACIONES DE ORDEN ===")
    print("Orden Parcial:", es_orden_parcial(m))
    print("Orden Total:", es_orden_total(m))
    print("Orden Estricto:", es_orden_estricto(m))

    # Grafo
    print("\nSe va a mostrar el grafo dirigido...")
    dibujar_grafo(relaciones)

if __name__ == "__main__":
    main()

