import random

def tirar_dados():
    return random.randint(2,12)

def pedir_respuesta():
    print("Ingresa tu prediccion:")
    print("1, Par")
    print("2, impar")
    print("3, Salir del juego")

    return  int(input() )

def  imprimir_resultado(numeros, prediccion):
    
    es_par = numeros % 2 == 0
    
    if es_par and prediccion == 1:
        print("Ganaste!Numero de los dados:", numeros)
    elif not es_par and prediccion == 2:
        print("Ganaste!Numero de los dados:", numeros)
    else:
        print("Perdiste!Numero de los dados:", numeros)
    pass


while True:
    numeros = tirar_dados()
    prediccion = pedir_respuesta()
    if prediccion == 3:
        break
    imprimir_resultado(numeros, prediccion)
print("Gracias por jugar")

#print("Tiro de dados:", tirar_dados())