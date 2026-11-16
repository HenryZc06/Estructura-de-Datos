# Ejercicio 1: Potencia y Conteo Regresivo
# Implemente una función recursiva potencia(base, exponente) que calcule $base^{exponente}$ sin usar el operador ** ni bucles for/while.


# def potencia(base, exponente):
#     # Caso base: cualquier número elevado a 0 es 1
#     if exponente == 0:
#         return 1
#     # Caso recursivo: multiplicar la base por la potencia de la base con el exponente reducido en 1
#     else:
#         return base * potencia(base, exponente - 1)

# print(potencia(2,4))

# Ejercicio 2: Contador de Dígitos de un Número
# Cree una función recursiva contar_digitos(n) que retorne la cantidad de dígitos que integran un número entero positivo dividiendo entre 10 sucesivamente.

def contar_digitos(n):
    if n < 0:          # Si es negativo, lo rechaza devolviendo 0
        return 0
    if n < 10:         # Si es 0, 1, 2 
        return 1
    return contar_digitos(n // 10) + 1

print(contar_digitos(123456789))

# Ejercicio 3: Búsqueda del Elemento Máximo en una Lista
# Diseñe una función recursiva maximo_recursivo(lista) que compare la cabeza de la lista con el máximo obtenido de 
# la sublista restante hasta determinar el valor mayor.

def maximo_recursivo(lista):
    if not lista:
        return 0
    else: 
        max_sublista = maximo_recursivo(lista[1:])  # Llamada recursiva a la sublista (sin el primer elemento)
        return lista[0] if lista[0] > max_sublista else max_sublista # Comparación entre el primer elemento y el máximo de la sublista
print(maximo_recursivo([1, 2, 3, 5, 5]))