class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 50

    def alimentar(self):
        self.hambre -= 10
        print(f"{self.nombre} ha comido. Nivel de hambre: {self.hambre}")

mi_perro = Mascota("Firulais")
mi_perro.alimentar()