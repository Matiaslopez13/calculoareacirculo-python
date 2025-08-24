#   Paso 1: Solicitar al usuario que ingrese el radio del circulo.
import math


radio=float(input("Ingrese el radio del círculo: "))

#   Paso 2: Cacular el area del circulo utilizando la formula area= π * radio ^ 2
area= math.pi * (radio**2)



 #   Paso 3: Mostrar el mensaje con el area calculada.
print("El area del circulo con radio", radio, "es: " , area)
