# EJERCICIO 1: Burbuja Optimizado con Bandera de Intercambio
# Optimice el algoritmo de Burbuja utilizando una variable booleana
# que detecte si en una pasada no hubo intercambios para finalizar tempranamente si la lista ya está ordenada.

def burbuja_optimizado(lista):
    n = len(lista)
    for i in range(n):
        hubo_intercambio = False  # Bandera booleana que reinicia en cada pasada
        
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                hubo_intercambio = True  # Se activa si hubo al menos un cambio
                
        # Si recorrió toda la lista sin hacer ni un solo intercambio, ya está ordenada
        if not hubo_intercambio:
            break
            
    return lista


print("EJERCICIO 1: BURBUJA OPTIMIZADO")
datos_casi_ordenados = [1, 2, 4, 5, 4]
print("Lista original:", datos_casi_ordenados)
print("Lista ordenada:", burbuja_optimizado(datos_casi_ordenados))


# EJERCICIO 2: Ordenamiento Descendente de Registros (usando Selección)

def seleccion_descendente(calificaciones):
    n = len(calificaciones)
    for i in range(n):
        max_idx = i  # Buscamos el índice del valor MAYOR en el resto de la lista
        
        for j in range(i + 1, n):
            if calificaciones[j] > calificaciones[max_idx]:
                max_idx = j
                
        # Colocamos la calificación más alta en la posición actual i
        calificaciones[i], calificaciones[max_idx] = calificaciones[max_idx], calificaciones[i]
        
    return calificaciones


print("\nEJERCICIO 2: CALIFICACIONES EN ORDEN DESCENDENTE")
notas = [7.5, 9.8, 6.0, 10.0, 8.4, 5.2]
print("Calificaciones originales:", notas)
print("Calificaciones ordenadas (mayor a menor):", seleccion_descendente(notas))