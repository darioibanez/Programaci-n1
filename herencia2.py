#Programa que permite abrir la camara y elegir un filtro, OpenCv
import cv2


#Clase Padre
class Camara:
    def __init__(self,nombre_ventana):
        self.nombre_ventana=nombre_ventana
    #Filtro Padre recibe una foto
    def procesar(self,imagen):
        return imagen

    #Metodo que abre la camara y muestra el video
    def iniciar(self):
        #Encendemos la camara
        camara= cv2.VideoCapture(0)
        #Si la no enciende mostramos lo siguiente
        if not camara.isOpened():
            print("No se pudo abrir la cámara")
            return

        #Le decimos al usuario como salir del programa
        print("Haz clic en la ventana y presiona q  para salir")

        #Repetir sin parar hasta seleccionar el filtro

        while True:
            #Tomamos una foto se lee y dice si funciona o no
            se_leyo,imagen=camara.read()
            #Si no se pudo tomar la foto
            if not se_leyo:
                break #Salimos del ciclo

            #Aplicamos el filtro a cada clase hija
            imagen_final= self.procesar(imagen)
            #Mostrar la foto en la ventana
            cv2.imshow(self.nombre_ventana, imagen_final)
            # si el usuario presionó la tecla q...
            if cv2.waitKey(1) == ord("q"):
                #Salimos del ciclo
                break

        #Apagar la camara
        camara.release()
        #Cerrar la ventana
        cv2.destroyAllWindows()

#Clase hija, que hereda todo de camara

class CamaraEspejo(Camara):
    #Sobrescribe el filtro del padre
    def procesar(self, imagen):
        return cv2.flip(imagen,1)

class CamaraGris(Camara):
    def procesar(self, imagen):
        return cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)


#MENU DEL PROGRAMA
#
print("1. Normal")
print("2 Espejo")
print("3 Blanco y Negro")
print("4 Bordes ")
print("5 Detector de rostros")
opcion= input("Elije un filtro:")

if opcion =="2":
    camara_elejida=CamaraEspejo("Espejo")
elif opcion =="3":
    camara_elejida=CamaraGris("Blanco y negro")
else:
    camara_elejida=Camara("Normal")
camara_elejida.iniciar()
