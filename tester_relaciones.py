import numpy as np

# (Aquí no repito funciones: usa las del programa principal)
from Trabajo_Final_MD import *

def probar(nombre, matriz):
    print("\n============================================")
    print("🔍 PRUEBA:", nombre)
    print("============================================")
    print(matriz)

    print("\nPropiedades:")
    print("Reflexiva:", es_reflexiva(matriz))
    print("Irreflexiva:", es_irreflexiva(matriz))
    print("Simétrica:", es_simetrica(matriz))
    print("Antisimétrica:", es_antisimetrica(matriz))
    print("Asimétrica:", es_asimetrica(matriz))
    print("Transitiva:", es_transitiva(matriz))
    print("Equivalencia:", es_equivalencia(matriz))
    print("Orden Parcial:", es_orden_parcial(matriz))
    print("Orden Total:", es_orden_total(matriz))
    print("Orden Estricto:", es_orden_estricto(matriz))
    print("============================================\n")

# MATRICES DE PRUEBA

matrices = {
    "Relación de equivalencia": np.array([
        [1,1,0],
        [1,1,0],
        [0,0,1]
    ]),

    "Orden parcial": np.array([
        [1,1,0],
        [0,1,0],
        [1,1,1]
    ]),

    "Orden total": np.array([
        [1,1,1],
        [0,1,1],
        [0,0,1]
    ]),

    "Irreflexiva": np.array([
        [0,1],
        [1,0]
    ]),

    "Transitiva simple": np.array([
        [0,1,1],
        [0,0,1],
        [0,0,0]
    ]),

    "Asimétrica": np.array([
        [0,1,1],
        [0,0,1],
        [0,0,0]
    ])
}

for nombre, matriz in matrices.items():
    probar(nombre, matriz)
