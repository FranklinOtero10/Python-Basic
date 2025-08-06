# for numero in range(5):
#     print(numero, numero * "hola mundo")

buscar = 35
for numero in range(5):
    print(numero)
    if numero == buscar:
        print("Encontrado", buscar)
        break
else:
    print("No se encontro el numero :(")


for char in "python":
    print(char)