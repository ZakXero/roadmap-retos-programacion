#!/usr/bin/env python3

# Tipos de Operadores
## Aritmético
print(f"\nAritmético:")
suma = 1 + 1
resta = 2 - 1
multiplicacion = 3 * 5
division = 10 / 2
modulo = 10 % 2
exponenciacion = 3 ** 5
print(suma, resta, multiplicacion, division, modulo, exponenciacion)

# Números (int, float)
a, b = 5, 2
print("Números:")
print(a + b)   # Suma
print(a - b)   # Resta
print(a * b)   # Multiplicación
print(a / b)   # División
print(a // b)  # División entera
print(a % b)   # Módulo
print(a ** b)  # Exponenciación
print(a > b, a < b, a == b, a != b)  # Comparación

# Cadenas (str)
s1, s2 = "Hola", "Mundo"
print("\nCadenas:")
print(s1 + " " + s2)   # Concatenación
print(s1 * 3)          # Repetición
print("H" in s1)       # Pertenencia
print(s1 == s2)        # Comparación
print(s1[0])           # Indexación

# Listas
l1, l2 = [1, 2], [3, 4]
print("\nListas:")
print(l1 + l2)         # Concatenación
print(l1 * 2)          # Repetición
print(2 in l1)         # Pertenencia
print(l1 == l2)        # Comparación
print(l1[0])           # Indexación
l1.append(5)           # Métodos específicos
print(l1)

# Tuplas
t1, t2 = (1, 2), (3, 4)
print("\nTuplas:")
print(t1 + t2)         # Concatenación
print(t1 * 2)          # Repetición
print(2 in t1)         # Pertenencia
print(t1 == t2)        # Comparación
print(t1[0])           # Indexación

# Diccionarios
d1 = {"a": 1, "b": 2}
print("\nDiccionarios:")
print("a" in d1)       # Pertenencia (en claves)
print(d1["a"])         # Indexación por clave
d1["c"] = 3            # Asignación de valor
print(d1)
print(d1 == {"a": 1, "b": 2, "c": 3})  # Comparación

# Conjuntos (set)
set1, set2 = {1, 2, 3}, {3, 4, 5}
print("\nConjuntos:")
print(2 in set1)       # Pertenencia
print(set1 | set2)     # Unión
print(set1 & set2)     # Intersección
print(set1 - set2)     # Diferencia
print(set1 ^ set2)     # Diferencia simétrica
print(set1 == set2)    # Comparación

# Operadores NO permitidos (ejemplos que dan error si se usan):
# print(l1 / l2)       # Error: no se puede dividir listas
# print(s1 - s2)       # Error: no se puede restar cadenas
# print(d1 + d1)       # Error: no se pueden sumar diccionarios



## Asignación
var1 = 10
var2 = 2
asignar_un_valor = 1
var1 += var2    # Suma y asigna
var1 -= var2    # Resta y asigna
var1 *= var2    # Multiplica y asigna
var1 /= var2    # Divide y asigna
var1 %= var2    # Módulo y asigna
var1 **= var2   # Exponenciación y asigna


## Lógico
AnD = True and False # Y
Or = True or False  # O
NoT = not True  # No es

## Comparación
print("Comparación:")
print("¿var1 == var2?", var1 == var2)
print("¿var1 != var2?", var1 != var2)
print("¿var1 > var2?", var1 > var2)
print("¿var1 < var2?", var1 < var2)
print("¿var1 >= var2?", var1 >= var2)
print("¿var1 <= var2?", var1 <= var2)


## Identidad
print(f"\nIdentidad:")
a = [1, 2]
b = a
c = [1, 2]
print("¿a is b?: ", a is b)
print("¿a is c?: ", a is c)
print("¿a is not c?: ", a is not c)


## Pertenencía
print(f"\nPertenencía:")
lista = [1, 2, 3]
print("¿2 in lista?: ", 2 in lista)
print("¿4 not in lista?: ", 4 not in lista)


## Bits
print(f"\nBits:")
x = 5   # 0b0101
y = 3   # 0b0011
print(x)
print(y)

print("x & y:", x & y)   # AND
print("x | y:", x | y)   # OR
print("x ^ y:", x ^ y)   # XOR
print("~x:", ~x)         # NOT
print("x << 1:", x << 1) # Desplaza a la izquierda
print("x >> 1:", x >> 1) # Desplaza a la derecha



# Tipos de Estructura de Control
## Condicionales
print(f"\nCondicionales:")
count = 0
while True:
    print("Esto es un condicional Siempre que sea True se repite 3 veces.")
    count += 1
    if count == 3:
        break



## Iterativas
print(f"\nIteractivas:")
opcion = int(input("Eliga un número de 1 al 5: ").strip())

if opcion == 1:
    print("Has elegido 1")

elif opcion == 2:
    print("Has elegido 2")

elif opcion == 3:
    print("Has elegido 3")

elif opcion == 4:
    print("Has elegido 4")

elif opcion == 5:
    print("Has elegido 5")

else:
    print("Elge una opción disponible.")



## Excepciones
print(f"\nExcepciones:")
iunt = 11
try:
    print(iunt)
    if iunt == 1:
        print("Dentro del try:")
    else:
        print("Esto es un else:")
except:
    print("Dentro del except:")


### DIFICULTAD EXTRA ###
print(f"\nDIFICULTAD EXTRA")
num = list(range(10, 56))
#num *= 2 and not 
def numbers():
    a, b, c = 2, 16, 3
    print(a, b, c)
    result = [n for n in num if n % 2 == 0 and n % 16 != 0 and n % 3 != 0]  
    #num = list(range(10, 56, 2))
    print(num)
    print(result)
    

numbers()