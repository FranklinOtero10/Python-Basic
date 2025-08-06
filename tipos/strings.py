nombre_curso = "Ultimate python"
descripcion_curso = """
Ultimate Python, 
todos los detalles sobre
el lenguaje de programacion
python
"""
print(nombre_curso, descripcion_curso)
print(len(nombre_curso))
print(nombre_curso[0])
print(nombre_curso[0:8]) #Izquierda desde donde inicia el recorte, derecha hasta donde termina
print(nombre_curso[9:])  #si solo pasa el de la izquierda toma hasta el final
print(nombre_curso[:9])  #si solo pasa el de la derecha toma desde el inicio hasta el numero indicado 
print(nombre_curso[:])   #si no lleva valor es la longitud completa