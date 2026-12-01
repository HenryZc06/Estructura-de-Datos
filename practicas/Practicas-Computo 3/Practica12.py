# Ejercicio 1: Planificador de Turnos de Procesador
# Implemente una ListaCircularSimple para simular un planificador del sistema operativo.
#  Agregue 4 procesos y realice un recorrido que simule 3 vueltas completas de ejecución continua.


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaCircularSimple:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo_nodo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            nuevo_nodo.siguiente = self.cabeza
        else:
            actual = self.cabeza
            while actual.siguiente != self.cabeza:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
            nuevo_nodo.siguiente = self.cabeza
    
    def recorrer(self, vueltas_totales = 3):
        if not self.cabeza:
            return
        actual = self.cabeza
        vueltas = 0
        while True:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
            if actual == self.cabeza:
                vueltas += 1
                print(f"\nVuelta {vueltas} completada.")

                if vueltas == vueltas_totales:
                    print(f"Se han completado {vueltas_totales} vueltas de ejecución continua.")
                    break
planificador = ListaCircularSimple()
planificador.insertar("Proceso 1 (Chrome)")
planificador.insertar("Proceso 2 (Spotify)")
planificador.insertar("Proceso 3 (VS Code)")
planificador.insertar("Proceso 4 (Terminal)") 
planificador.recorrer(3)
