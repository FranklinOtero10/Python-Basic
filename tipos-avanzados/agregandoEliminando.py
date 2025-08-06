mascotas = [
    "perro", 
    "gato", 
    "tortuga", 
    "gato", 
    "conejo"    
]

mascotas.insert(1, "pajaro")
mascotas.append("iguana")

mascotas.remove("iguana")
mascotas.pop()
mascotas.pop(1)
del mascotas[0]
#mascotas.clear()
print(mascotas)