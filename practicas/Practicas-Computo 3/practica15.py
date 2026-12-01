import random
import time

# Algoritmos base necesarios para las pruebas

def ordenamiento_burbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def quicksort(lista):
    if len(lista) <= 1:
        return lista
    
    pivote = lista[len(lista) // 2]
    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]
    
    return quicksort(menores) + iguales + quicksort(mayores)


# EJERCICIO 1: Comparativa de Tiempos de Ejecución (10,000 elementos)
# Utilice el módulo time para medir la diferencia de tiempo al ordenar una lista aleatoria de 10,000 
# elementos mediante Burbuja frente a QuickSort.

print("EJERCICIO 1: COMPARATIVA DE TIEMPOS (10,000 ELEMENTOS)")

# Generamos una lista de 10,000 números aleatorios
datos_originales = [random.randint(1, 100000) for _ in range(10000)]

# Hacemos copias independientes para que ambos ordenen exactamente los mismos datos desordenados
copia_burbuja = datos_originales.copy()
copia_quicksort = datos_originales.copy()

# Medición de Burbuja
inicio_burbuja = time.time()
ordenamiento_burbuja(copia_burbuja)
fin_burbuja = time.time()
tiempo_burbuja = fin_burbuja - inicio_burbuja

# Medición de QuickSort
inicio_quick = time.time()
quicksort(copia_quicksort)
fin_quick = time.time()
tiempo_quick = fin_quick - inicio_quick

print(f"Tiempo Burbuja   : {tiempo_burbuja:.4f} segundos")
print(f"Tiempo QuickSort : {tiempo_quick:.4f} segundos")


# EJERCICIO 2: Selección del Pivote en QuickSort (Primer elemento)

def quicksort_primer_pivote(lista):
    if len(lista) <= 1:
        return lista
    
    # Cambiamos el pivote para tomar siempre el primer elemento (índice 0)
    pivote = lista[0]
    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]
    
    return quicksort_primer_pivote(menores) + iguales + quicksort_primer_pivote(mayores)


print("\nEJERCICIO 2: QUICKSORT CON PRIMER ELEMENTO COMO PIVOTE")

# Evaluamos su comportamiento con una lista previamente ordenada (500 elementos)
# Modifique el algoritmo QuickSort para tomar como pivote el primer elemento 
# de la lista y evalúe su comportamiento al ingresar una lista previamente ordenada.
lista_ordenada = list(range(1, 501))

inicio_peor_caso = time.time()
resultado_ordenado = quicksort_primer_pivote(lista_ordenada)
fin_peor_caso = time.time()

print(f"Elementos ordenados procesados: {len(resultado_ordenado)}")
print(f"Tiempo con lista ya ordenada (peor caso): {fin_peor_caso - inicio_peor_caso:.4f} segundos")
print("Comportamiento: Al elegir el primer elemento en una lista ya ordenada, el pivote siempre es el menor.")
print("Esto vacía la sublista 'menores' y deja n-1 elementos en 'mayores', degradando el algoritmo a O(n²).")