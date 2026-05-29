print("Bienvenido al conversor de milas a kilómetros")

print("Escribe un número en millas:")
millas = input() #string

print("Tipos de datos de millas:", type(millas))
#Convertir de string a numero
millas = float(millas)
print("Tipos de datos de millas:", type(millas))

# 1 milla = 1.609 kms
kilómetros = millas * 1.609

print("Millas ingresadas:", millas)
print("kilómetros:",kilómetros)