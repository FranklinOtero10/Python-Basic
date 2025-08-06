usuarios = [
    ["Juan", 7],
    ["Pedro", 1],
    ["Luis", 4]
]

# nombres = []
# for usuario in usuarios:
#     nombres.append(usuario[0])
# print(nombres)

# #map
# nombres = [usuario[0] for usuario in usuarios]

# #filtrar - filter
# nombres = [usuario for usuario in usuarios if usuario[1] > 2]

# nombres = [usuario[0] for usuario in usuarios if usuario[1] > 2]
# print(nombres)

# nombres = list(map(lambda usuario: usuario[0], usuarios))
# print(nombres) 

menosUsuarios = list(filter(lambda usuario: usuario[1] > 2, usuarios))
print(menosUsuarios) 
