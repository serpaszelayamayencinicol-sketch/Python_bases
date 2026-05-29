nombre = ["Rodrigo", "Juan","Pedro", "Santiao", "Jorge", "Reymundo"]
print(nombre)
#f-strings
for i, nombre in enumerate(nombre):
    #print("Se inscribio", i, " en la lista:", i, nombre)
    print(f"Se inscribio {nombre} en la lista con el indice {i}")
print("Bienvenidos a la fiesta", nombre[:3])
print("Lo sentimos", nombre[3:])