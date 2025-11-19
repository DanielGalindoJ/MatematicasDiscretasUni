import networkx as nx
import matplotlib.pyplot as plt 
import random
import numpy as np



np.set_printoptions(threshold=np.inf)

y = 0
s = None
n = 0
m=[n,n]

def Crear():
    global m, n, y
    m = np.zeros((n, n), dtype=int)
    y = 1
    Asignar()

def Asignar():
    global m
    while True:
        print("1. Llenar matriz automaticamente")
        print("2. Ingresar los datos por teclado")
        op = int(input("Seleccione una opción: "))
        if op == 1:
            Random()
            break
        elif op == 2:
            Teclado()
            break
        else:
            print("Opción incorrecta, inténtelo de nuevo.")

def Teclado():
    global m, n
    for i in range(n):
        for j in range(n):
            while True:
                try:
                    x = int(input("Ingrese datos binarios (0 ó 1): "))
                    if x == 0 or x == 1:
                        m[i][j] = x
                        break
                    else:
                        print("Ese no es un 1 o un 0. Intenta de nuevo.")
                except ValueError:
                    print("Ese no es un número. Intenta de nuevo.")

def Random():
    global m
    for i in range(n):
        for j in range(n):
            m[i,j] = random.randint(0, 1)

def Mostrar():
    print(m)

def ObtenerRelaciones(m):
    relaciones = []
    for i in range(len(m)):
        for j in range(len(m)):
            if m[i][j] == 1:
                relaciones.append((i, j))
    return relaciones

def MostrarRelaciones(relaciones):
    print("Relaciones: ", end="")
    for relacion in relaciones:
        print(relacion, end=" ")
    print()

def es_reflexiva(m):
    n = len(m)
    if n != len(m[0]):
        return False
    for i in range(n):
        if m[i][i] != 1:
            return False
    return True

def es_irreflexiva(m):
    n = len(m)
    if n != len(m[0]):
        return False
    for i in range(n):
        if m[i][i] != 0:
            return False
    return True

def es_simetrica(m):
    return np.array_equal(m, np.transpose(m))

def es_antisimetrica(m):
    n = len(m)
    if n != len(m[0]):
        return False
    for i in range(n):
        for j in range(n):
            if i != j and m[i][j] == 1 and m[j][i] == 1:
                return False
    return True

def es_transitiva(m):
    n = len(m)
    if n != len(m[0]):
        return False
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if m[i][j] == 1 and m[j][k] == 1 and m[i][k] != 1:
                    return False
    return True

def es_orden_parcial(m):
    return es_reflexiva(m) and es_antisimetrica(m) and es_transitiva(m)

def es_orden_total(m):
    return es_orden_parcial(m) and es_comparabilidad(m)

def es_comparabilidad(m):
    n = len(m)
    if n != len(m[0]):
        return False
    for i in range(n):
        for j in range(n):
            if i != j and m[i][j] == 0 and m[j][i] == 0 and i != j:
                return False
    return True

def es_orden_estricto(m):
    return es_irreflexiva(m) and es_transitiva(m)

def DibujarGrafo(relaciones):
    G = nx.DiGraph()
    G.add_edges_from(relaciones)
    nx.draw(G, with_labels=True, connectionstyle='arc3, rad = 0.1')
    plt.show()

while y == 0:
    n = int(input("Escriba el tamaño de la matriz: "))
    Crear()
    Mostrar()
    relaciones = ObtenerRelaciones(m)
    MostrarRelaciones(relaciones)
    if es_reflexiva(m):
        print("Posee  propiedades reflexivas.")
    else:
        print("No posee  propiedades reflexivas.")
    if es_irreflexiva(m):
        print("Posee  propiedades irreflexivas.")
    else:
        print("No posee  propiedades irreflexivas.")
    if es_simetrica(m):
        print("Posee  propiedades simétricas.")
    else:
        print("No posee  propiedades simétricas.")
    if es_antisimetrica(m):
        print("Posee  propiedades antisimétricas.")
    else:
        print("No posee  propiedades antisimétricas.")
    if es_transitiva(m):
        print("Posee  propiedades transitivas.")
    else:
        print("No posee  propiedades transitivas.")
    if es_orden_parcial(m):
        print("Es de orden parcial.")
    else:
        print("No es de orden parcial.")
    if es_orden_total(m):
        print("Es de orden total.")
    else:
        print("No es de orden total.")
    if es_orden_estricto(m):
        print("Es de orden estricto.")
    else:
        print("No es de orden estricto.")
    DibujarGrafo(relaciones)
