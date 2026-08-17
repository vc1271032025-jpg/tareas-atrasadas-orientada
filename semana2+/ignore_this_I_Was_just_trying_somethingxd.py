class Estudiante:
    def __init__(self, nombre, carnet, promedio):
        self.nombre = nombre
        self.carnet = carnet
        self.promedio = promedio

    def estudiar(self):
        print(f"El estudiante {self.nombre} está estudiando.")

    def verificar_aprobacion(self):
        if self.promedio >= 6.0:
            print(f"El estudiante {self.nombre} ha aprobado con un promedio de {self.promedio}.")
        else:
            print(f"El estudiante {self.nombre} ha reprobado con un promedio de {self.promedio}.")

# Ejemplo de objeto interactivo
nombre_ingresado = input("Ingresa el nombre del estudiante: ")
carnet_ingresado = input("Ingresa el carnet del estudiante: ")
promedio_ingresado = float(input("Ingresa el promedio del estudiante: "))

estudiante1 = Estudiante(nombre_ingresado, carnet_ingresado, promedio_ingresado)

print("\n--- Resultados ---")
estudiante1.estudiar()
estudiante1.verificar_aprobacion()