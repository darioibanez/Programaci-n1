#Crear clases dentro de Python

class Persona:
    def __init__(self,nombre, edad, correo,cedula):
        self.nombre=nombre
        self.edad=edad
        self.correo=correo
        self.cedula=cedula

    def mostrar_datos(self):
        print(f"Nombre:{self.nombre}")
        print(f"Edad:{self.edad}")
        print(f"Correo:{self.correo}")
        print(f"Cedula:{self.cedula}")

    def actualizar_edad(self, edad):
            self.edad=edad

    def Validar_cedula(self):
         if len(self.cedula) ==10 and self.cedula.isdigit():
              print("dat correcto")
         else:
            print("dat incorrecto")
persona1= Persona("Carlos",20, "aaaaaaa", "1234545")
persona1.mostrar_datos()
persona1.actualizar_edad(33)
persona1.mostrar_datos()
persona1.Validar_cedula()