
a =int(input("Ingrese numero: "))
b =int(input("Ingrese numero: "))

def sumar(a , b):
    c = a + b
    print(c)


sumar(a , b)

nota1 =float(input("Ingrese nota 1: "))
nota2 =float(input("Ingrese nota 2: "))
nota3 =float(input("Ingrese nota 3: "))

def calcular_promedio(nota1,  nota2,  nota3 ):
    try:
        # nota1=float(nota1)
        # nota2=float(nota2)
        # nota3=float(nota3)
        promedio= (nota1+nota2+nota3) /3
        print(f"Promedio: {promedio:.2f}")
        if promedio >=7:
            print("Aprobado")
        else:
            print("Reprobado")
    except ValueError:
        print("Error, las notas deben ser numeros")
calcular_promedio(nota1,  nota2,  nota3 )
#calcular_promedio(6,"Hola",10)

def verificar_puertos(puertos):
    try:
        for puerto in puertos:

            puerto=int(puerto) # == sirve para comparar,  = asignacion
            if puerto == 22:
                print(puerto,"->SSH")
            elif puerto ==80:
                print(puerto,"->HTTP")
            elif puerto ==443:
                print(puerto,"->HTTPS")
            elif puerto<0 or puerto >65535:
                print(puerto,"->Puerto Privado")
            else:
                print(puerto,"->Otro puerto")
    except ValueError:
        print("Error: Puerto debe ser numerico")

verificar_puertos({22,80,443,8080,70000})

