#Creado por Felipe Bolivar
#Creado el 15/08/25

#Determinar si un numero esta mas cerca de 0 o de 100

import os

print("Primeramente deberas ingresar un numero entre 0 y 100")
numero = int(input())
if 0 < numero < 50:
    os.system("cls")
    print(f"Entonces el numero que ingresaste, {numero}, esta mas cerca de 0 que de 100")
elif 50 < numero < 100:
    os.system("cls")
    print(f"Entonces el numero que ingresaste, {numero}, esta mas cerca de 100 que de 0")
elif numero == 50:
    os.system("cls")
    print(f"Entonces el numero {numero} no se acerca a ningun lado es un punto neutro")
elif (numero < 0 or numero > 100):
    os.system("cls")
    print("Lamentamos informarte que ingresaste una opcion no valida")