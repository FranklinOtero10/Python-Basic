numeros = [2, 4, 1, 9, 45, 96, 22]

#numeros.sort()
#numeros.sort(reverse=True)
#numeros2 = sorted(numeros) #genera una copia de la lista original
numeros2 = sorted(numeros, reverse=True)

print(numeros)
print(numeros2)

usuarios = [
    ["Juan", 7],
    ["Pedro", 1],
    ["Luis", 4]
]

# def ordena(elemento):
#     return elemento[1]

# usuarios.sort(key=ordena, reverse=True)
# print(usuarios)

#Utilizando funciones lambda
usuarios.sort(key=lambda el: el[1])
print(usuarios)