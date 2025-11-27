from models.persona import Persona

class Profesor(Persona):
    def __init__(self, id, nombre, edad, materia):
        super().__init__(id, nombre, edad)
        self.materia = materia

    def presentarse(self):
        return f"Soy {self.nombre}, tengo {self.edad} años y enseño {self.materia}."
