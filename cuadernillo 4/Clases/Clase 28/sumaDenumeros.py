# Recursividad
def recursividad(i):
    if i <= 5:
        print(i)
        return i + recursividad(i + 1)
    else: 
        return 0
print ("La suma de los numeros del 1 al 5 es:", recursividad(1))

# Ej
def sumar_iterativo(numero):
    resultado = 0

    for i in range(1, numero + 1 ):
        resultado += i

    return resultado

print(sumar_iterativo(5))