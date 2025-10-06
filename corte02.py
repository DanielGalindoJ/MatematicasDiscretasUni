import itertools


def main():
  print("== Formar Subconjuntos y Particiones ==")
  conjunto = ingresar_conjunto()
  subconjuntos = generar_subconjuntos(conjunto)
  entra = generar_particiones(conjunto)
  mostrar_resultados(subconjuntos, entra)



def ingresar_conjunto():
    tam = int(input("Ingrese el tamaño del conjunto: "))
    conjunto = []
    for i in range(tam):
        elemento = input("Ingrese el elemento {}: ".format(i + 1))
        conjunto.extend(elemento)
    return conjunto

def generar_subconjuntos(conjunto):
    subconjuntos = []
    for i in range(len(conjunto) + 1):
        subconjuntos.extend(list(itertools.combinations(conjunto, i)))
    return subconjuntos

def generar_particiones(conjunto):
    particiones  = []
    for r in range(1, len(conjunto)):
     for particion in itertools.combinations(conjunto, r):
        particiones.extend([ list(set(conjunto) - set(particion))])
    return particiones

def mostrar_resultados(subconjuntos, entra):
    print("\nSubconjuntos generados:")
    for subconjunto in subconjuntos:
        print(subconjunto)
    print("\nNúmero de subconjuntos generados:", len(subconjuntos))

    print("\nElementos generados:")
    for particion in entra:
        print(particion)
    print("\nNúmero de participaciones generadas:", len(entra))

if __name__ == "__main__":
  main()
