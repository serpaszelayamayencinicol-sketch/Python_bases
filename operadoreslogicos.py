#elif
#operadores logicos
#and(y) / or (o)
#and = Todas las expresiones sean True
#or : Con que unas de las expresiones sea True

print("Escribe tu nombre:")
nombre = input()

print("Escribe tu edad:")
edad = int(input())

#elif

if nombre == "Mayenci" and edad > 20 :
    print("Saludos Mayenci, eres un adulto")
elif nombre == "Mayenci" and edad < 20 :
    print("Saludos Mayenci, eres una joven")
