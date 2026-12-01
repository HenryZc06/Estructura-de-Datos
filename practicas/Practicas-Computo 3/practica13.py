# # EJERCICIO 1: Contador de Pasos y Comparaciones

# # Modifique ambas funciones de búsqueda para que retornen una tupla (posicion, iteraciones). 
# # Pruebe buscar un número cercano al final en una lista ordenada de 1,000 
# # elementos e imprima las iteraciones de cada método.

# def busqueda_secuencial(lista, objetivo):
#     iteraciones = 0
#     for i in range(len(lista)):
#         iteraciones += 1
#         if lista[i] == objetivo:
#             return (i, iteraciones)
#     return (-1, iteraciones)


# def busqueda_binaria(lista, objetivo):
#     inicio = 0
#     fin = len(lista) - 1
#     iteraciones = 0
    
#     while inicio <= fin:
#         iteraciones += 1
#         medio = (inicio + fin) // 2
        
#         if lista[medio] == objetivo:
#             return (medio, iteraciones)
#         elif lista[medio] < objetivo:
#             inicio = medio + 1
#         else:
#             fin = medio - 1
            
#     return (-1, iteraciones)


# # Prueba con una lista ordenada de 1,000 elementos (del 1 al 1000)
# lista_mil = list(range(1, 1001))
# objetivo_prueba = 987  # Número cercano al final

# pos_sec, iter_sec = busqueda_secuencial(lista_mil, objetivo_prueba)
# pos_bin, iter_bin = busqueda_binaria(lista_mil, objetivo_prueba)

# print("EJERCICIO 1: COMPARACIÓN DE RENDIMIENTO ")
# print(f"Buscando el número {objetivo_prueba} en 1,000 elementos:")
# print(f"Búsqueda Secuencial -> Posición: {pos_sec} | Iteraciones: {iter_sec}")
# print(f"Búsqueda Binaria    -> Posición: {pos_bin} | Iteraciones: {iter_bin}")


# EJERCICIO 2: Búsqueda Binaria Recursiva

#  Implemente la versión recursiva busqueda_binaria_recursiva(lista, objetivo, inicio, fin) 
# calculando los punteros móviles en cada llamada.

def busqueda_binaria_recursiva(lista, objetivo, inicio, fin):
    # Caso base 1: Si los punteros se cruzan, el número no existe en la lista
    if inicio > fin:
        return -1
    
    medio = (inicio + fin) // 2
    
    # Caso base 2: Encontramos el objetivo exactamente en el centro
    if lista[medio] == objetivo:
        return medio
    
    # Casos recursivos: Partimos la búsqueda a la mitad moviendo inicio o fin
    elif lista[medio] < objetivo:
        return busqueda_binaria_recursiva(lista, objetivo, medio + 1, fin)
    else:
        return busqueda_binaria_recursiva(lista, objetivo, inicio, medio - 1)


print("\nEJERCICIO 2: BÚSQUEDA BINARIA RECURSIVA")
ordenados = [2, 5, 8, 14, 17, 99, 120, 250]
numero_a_buscar = 99

resultado_rec = busqueda_binaria_recursiva(ordenados, numero_a_buscar, 0, len(ordenados) - 1)
print(f"El número {numero_a_buscar} se encuentra en el índice: {resultado_rec}")