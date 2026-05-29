# # random
# import random

# #randint(min,max)
# resultado = random.randint(1, 100)
# print(resultado)

def saludar_y_sumar(nombre, num1,num2=0):
    print("Saludos",nombre)
    print("resultado de la suma", num1 + num2)

saludar_y_sumar("Rodrigo", 10,5)
print()
saludar_y_sumar("Juan", 2)
print()
saludar_y_sumar("Pedro", 800,5000)