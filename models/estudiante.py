from models.persona import Persona

class Estudiante(Persona):
    def __init__(self, id, nombre, edad, carrera, peso, talla):
        super().__init__(id, nombre, edad, peso, talla)
        self.carrera = carrera

    def presentarse(self):
        return f"Soy {self.nombre}, tengo {self.edad} años, estudio {self.carrera}, peso {self.peso} gramos y mido {self.talla}"