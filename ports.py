# import socket #importo las herramientas para trabajar con sockets
# conexion= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# #Crear un socket nuevo y lo guarda en la variable,
# conexion.settimeout(0.5)
# # pone un limite de espera de 0.5 segundos 
# codigo_respuesta=conexion.connect_ex(("127.0.0.1",8080))
# conexion.close

# print("Codigo de respuesta",codigo_respuesta)
# if(codigo_respuesta==0):
#     print("El puerto 8080 esta ABIERTO")
# else:
#     print("El puerto 8080 esta cerrado")

import socket

direccion_ip = "127.0.0.1"
direccion_valida = ["127.0.0.1", "localhost"]

# puertos = [21, 22, 80, 443, 3389, 8080]
# puertos_abiertos = 0

# for puerto in puertos:
#     conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     conexion.settimeout(0.5)
#     codigo_respuesta = conexion.connect_ex((direccion_ip, puerto))
#     conexion.close()
#     if codigo_respuesta == 0:
#         print(puerto, "-> ABIERTO")
#         puertos_abiertos += 1
#     else:
#         print(puerto, "-> cerrado")


# print("Puertos abiertos encontrados:", puertos_abiertos)

while True:                                                       # ciclo while que se repite hasta que se ingrese el dato correcto
                                                             
    ip =input("Ingrese la ip: ")     
    if ip == "":
        print(direccion_ip) 
        break 
    elif ip == "127.0.0.1" or ip == "localhost" : 
            print("La ip ingresda es :", ip)  
            break
    else:
        print("Aviso: solo se permite escanear 127.0.0.1 o localhost. Intente de nuevo.")          # conversion explicita a entero


while True:                                                       
    try:                                                         
        p_inicial = int(input("Ingrese puerto inicial: "))                   
        break                                                     
    except ValueError:                                           
        print("El ´El puerto debe ser un valor numerico")                 
       
while True:                                                       
    try:                                                          
        
        p_inicial = int(input("Ingrese puerto final: "))
        break                                                    
    except ValueError:                                           
        print("El puerto debe ser un valor numerico")           

#Imprimir el resultado por consola
#print(f"Te identificas como {nombre} {apellido}, con CI {ci}, tienes {edad} años y tu altura es de {estatura} m")de
