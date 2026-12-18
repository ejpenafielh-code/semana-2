    
# Clase que representa a un estudiante
class Estudiante:

    # Constructor
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    # Metodo para presentarse
    def presentarse(self):
        print(f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}.")

    # Metodo para estudiar
    def estudiar(self):
        print(f"{self.nombre} está estudiando para sus clases.")

# Creacion de dos objetos
estudiante1 = Estudiante("Carlos", 18, "Informática")
estudiante2 = Estudiante("Maria", 19, "Administración")

# Mostrar informacion
print("=== ESTUDIANTES ===")

estudiante1.presentarse()
estudiante1.estudiar()

print()

estudiante2.presentarse()
estudiante2.estudiar()