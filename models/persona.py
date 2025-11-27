class Persona:
    def __init__(self, id, nombre, edad, peso, talla):
        self.id = id
        self.nombre = nombre
        self.edad = edad
        self.peso = peso
        self.talla = talla

    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años, peso es {self.peso} y mi talla es {self.talla}"
