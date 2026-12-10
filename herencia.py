#Herencia
class Persona:
    def __init__(self, nombre,cedula):
        self.nombre=nombre
        self.cedula=cedula
    def mostrar_datos(self):
        print(self.nombre)
        print(self.cedula)

class Estudiante(Persona): #Aqui le indico que estudiante es la clase hija o hereda de P
    def __init__(self, nombre, cedula,carrera):
        super().__init__(nombre, cedula)
        self.carrera=carrera        #Agrego el atributo de la clase hija

    def estudiar(self):
        print(f"{self.nombre} estudia {self.carrera}")

    def mostrar_datos(self):
        super().mostrar_datos()
        print(self.carrera)

estudiante=Estudiante("Carlos","09999999","Sistemas")
estudiante.mostrar_datos()
estudiante.estudiar()
estudiante.mostrar_datos()
