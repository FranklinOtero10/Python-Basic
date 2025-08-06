# set significa grupo o conjunto

primer = {1, 1, 2, 2, 3, 4}
# primer.add(5)
# primer.remove(1)
print(primer)

segundo = [3, 4, 5]
segundo = set(segundo)

print(primer | segundo) # | operador union
print(primer & segundo) # | operador intersección
print(primer - segundo) # | operador diferencia
print(primer ^ segundo) # | operador diferencia simetrica

if 5 in segundo:
    print("Hola mundo")
