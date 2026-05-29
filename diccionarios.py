persona = {"nombre":"Mayenci",
           "edad": 20   ,
           "Apellido": "Serpas"}

persona["apodo"] = "Ringa Tech"

#print(persona.items())

for key, value in persona.items():
    print(f"La llave {key} tiene el valor {value}")