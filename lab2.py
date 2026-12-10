# Ingreso datos por Teclado
nombre = input("Ingrese su Nombre: ").title()
apellido = input("Ingrese su Apellido: ").title()
ci = input("Ingrese su CI: ")

while True:                                                       # ciclo while que se repite hasta que se ingrese el dato correcto
    try:                                                          # intenta ejecutar codigo que puede generar un error
        edad = int(input("Ingrese su edad: "))                    # conversion explicita a entero
        break                                                     # sale del ciclo while si la conversión es exitosa
    except ValueError:                                            # si el dato no se puede convertir se captura el error
        print("La edad debe ser un valor numerico")               # indica por consola que el dato esta mal ingresado    
       
while True:                                                       # ciclo while que se repite hasta que se ingrese el dato correcto
    try:                                                          # intenta ejecutar codigo que puede generar un error
        # conversion explicita a flotante y se reemplaza la coma por un punto
        estatura = float(input("Ingrese su altura en metros: ").replace(",", "."))  
        break                                                     # sale del ciclo while si la conversión es exitosa
    except ValueError:                                            # si el dato no se puede convertir se captura el error
        print("La estatura debe ser un valor numerico")           # indica por consola que el dato esta mal ingresado

#Imprimir el resultado por consola
print(f"Te identificas como {nombre} {apellido}, con CI {ci}, tienes {edad} años y tu altura es de {estatura} m")

