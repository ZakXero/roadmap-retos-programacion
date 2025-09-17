#!/usr/bin/env python3

### VALOR Y REFERENCÍA

## VALOR
print(f"\nVALOR: ")
'''
En Python, esto ocurre con tipos de datos inmutables como:

Números (int, float)
Strings
Tuplas
Booleanos
'''

# Ejemplo de asignación por valor
numero_1 = 5
numero_2 = numero_1  # Se crea una copia independiente

print(f"Valor inicial - numero_1: {numero_1}, numero_2: {numero_2}")

numero_1 = 10  # Modificamos numero_1
print(f"Después del cambio - numero_1: {numero_1}, numero_2: {numero_2}")
# numero_2 mantiene su valor original


## REFERENCÍA
print(f"\nREFERENCÍA:")
'''
En Python, esto ocurre con tipos de datos mutables como:

Listas
Diccionarios
Conjuntos (sets)
'''

# Ejemplo de asignación por referencia
lista_1 = [1, 2, 3]
lista_2 = lista_1  # Ambas variables apuntan al mismo objeto

print(f"Valor inicial - lista_1: {lista_1}, lista_2: {lista_2}")

lista_1.append(4)  # Modificamos lista_1
print(f"Después del cambio - lista_1: {lista_1}, lista_2: {lista_2}")
# El cambio se refleja en ambas listas

# Para crear una copia independiente podemos usar:
lista_3 = lista_1.copy()  # o list(lista_1) o lista_1[:]
lista_3.append(5)
print(f"Con copia independiente - lista_1: {lista_1}, lista_3: {lista_3}")
'''
Puntos importantes a recordar:

Los tipos inmutables siempre se asignan por valor.
Los tipos mutables se asignan por referencia.
Puedes crear copias independientes de objetos mutables usando .copy(), list(), o slicing [:].
En Python, todo es un objeto y las variables son referencias a objetos.
'''


### DIFICULTAD EXTRA


valor1 = 10
valor2 = 20

referencia1 = [1, 2, 3]
referencia2 = [4, 5, 6]

print("\nValores iniciales:")
print(f"valor1: {valor1}, valor2: {valor2}")
print(f"referencia1: {referencia1}, referencia2: {referencia2}")


print(f"\nPrograma 1:")
# Programa 1: Intercambio por valor
def intercambiar_valores(a, b):
    temp = a    # Guardamos el valor de 'a' temporalmente
    a = b       # Asignamos el valor de 'b' a 'a'
    b = temp    # Asignamos el valor temporal (antiguo 'a') a 'b'
    return a, b # Retornamos ambos valores

# Realizamos el intercambio
valor1, valor2 = intercambiar_valores(valor1, valor2)

print("\nDespués del intercambio por valor:")
print(f"valor1: {valor1}, valor2: {valor2}")



print(f"\nPrograma 2:")
# Programa 2 : Intercambio por referencía
def intercambiar_referencias(lista1, lista2):
    temp = lista1.copy()  # Hacemos una copia de lista1
    lista1.clear()        # Limpiamos lista1
    lista1.extend(lista2) # Añadimos elementos de lista2 a lista1
    lista2.clear()        # Limpiamos lista2
    lista2.extend(temp)   # Añadimos elementos de la copia temporal a lista2
    return lista1, lista2

# Realizamos el intercambio
referencia1, referencia2 = intercambiar_referencias(referencia1, referencia2)

print("\nDespués del intercambio por referencia:")
print(f"referencia1: {referencia1}, referencia2: {referencia2}")

