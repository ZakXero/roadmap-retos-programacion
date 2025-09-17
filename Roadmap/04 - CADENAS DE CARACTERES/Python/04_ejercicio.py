#!/usr/bin/env python3

### OPERACIONES CON CADENAS DE CARACTERES
print(f"\nOperaciones con cadenas de caracteres:")

txt1 = "hola"
txt2 = "mundo"
txt3 = "nuevo"
txt4 = "PYTHON"
txt5 = "12345"
txt6 = "abcd12345"
txt7 = "3.14"
txt8 = {'ID': 123}



### Métodos Básicos de Transformación
print(f"\nMétodos Básicos de Transformación:")
# Upper
print(txt1.upper())

# Capitalize
print(txt1.capitalize())

# Lower
print(txt4.lower())

# Casefold
print(txt1.casefold())

# Swapcase
print(f"{txt1.swapcase()}")

# Title
print(f"{txt1.title()}")




### Métodos de Búsqueda
print(f"\nMétodos de Búsqueda:")

# Count
print(f"h :{txt1.count('h')} veces.")


# Find
print(f" a se encuentra en la posición: {txt1.find('a')}")


# Rfind
print(f"{txt1.rfind('a')}")


# Index
print(f"La o se encuntra en la posición: {txt1.index('o')}")

# Rindex
print(f"{txt1.rindex('o')}")





### Métodos de Validación
print(f"\nMétodos de Validación:")

# Isalnum
print(f"¿txt1 isalnum?: {txt1.isalnum()}")

# Isalpha
print(f"¿txt1 isalpha?: {txt1.isalpha()}")

# Isascii
print(f"¿txt1 isascii?: {txt1.isascii()}")

# Isdecimal
print(f"¿txt1 isdecimal?: {txt1.isdecimal()}")

# Isdigital
print(f"¿txt1 isdigital?: {txt1.isdigit()}")

# Isidentifier
print(f"¿txt1 isidentifier?: {txt1.isidentifier()}")

# Islower
print(f"¿txt1 islower?: {txt1.islower()}")

# Istitle
print(f"¿txt1 istitle?: {txt1.istitle()}")

# Isupper
print(f"¿txt1 isupper?: {txt1.isupper()}")

# Isnumeric
print(f"¿txt1 isnumeric?: {txt1.isnumeric()}")

# Isprintable
print(f"¿txt1 isprintable?: {txt1.isprintable()}")

# Isspace
print(f"¿txt1 isspace?: {txt1.isspace()}")





### Métodos de Formato Y Alineación
print(f"\nMétodos de Formato Y Alineación:")

# Zfill
print(f"{txt1.zfill(10)}")  # Rellena con ceros hasta alcanzar 10 caracteres

# Format
print(f"{txt1.format()}")

# Format_map
print(txt1.format_map(txt1))

# Ljust
print(f"{txt1.ljust(1)}")

# Rjust con carácter personalizado
print(f"{txt1.rjust(10, '*')}")  # Justifica a la derecha con asteriscos

# Ljust con carácter personalizado
print(f"{txt1.ljust(10, '-')}")  # Justifica a la izquierda con guiones

# Center
print(txt1.center(10))




### Métodos de Manipulación
print(f"\nMétodos de Manipulación:")

# Split
print(f"{txt1.split()}")

# Rsplit
print(f"{txt1.rsplit()}")

# Splitlines
print(f"{txt1.splitlines()}")

# Join
print(f"{txt1.join(txt2)}")

# Strip
print(f"{txt1.strip()}")

# Rstrip
print(f"{txt1.rstrip()}")

# Lstrip
print(f"{txt1.lstrip()}")

# Replace
print(f"{txt1.replace(txt2, txt3)}")

# Translate
print(f"{txt1.translate('T')}")

# Maketrans
print(f"{txt1.maketrans('abc', '123')}")




### Métodos de Prefijo/Sufijo
print(f"\nMétodos de Prefijo/Sufijo:")

# Startswith
print(f"{txt1.startswith('h')}")

# Endswith
print(f"¿txt1 termina en a?: {txt1.endswith('a')}")

# Removeprefix
print(f"{txt1.removeprefix('h')}")

#Removesuffix
print(f"{txt1.removesuffix('a')}")



### Métodos de Partición
print(f"\nMétodos de Partición:")


# Partition
print(f"{txt1.partition('/')}")


# Rpartition
print(f"{txt1.rpartition('-')}")



### Métodos de Codificación
print(f"\nMétodos de Codificación:")


# Encode
print(txt1.encode())

# Expandtaps
print(f"{txt1.expandtabs()}")




### Operaciones con Cadenas
print(f"\nOperaciones con cadenas:\n")

### Operaciones Básicas
print(f"\nOperaciones Básicas:")

# Concatenación
texto1 = "Hola" + " " + "Mundo"  # "Hola Mundo"

# Repetición
texto2 = "Hola" * 3  # "HolaHolaHola"

# Indexación
texto = "Python"
print(texto[0])  # "P"
print(texto[-1])  # "n"

# Slicing
print(texto[0:2])  # "Py"
print(texto[::2])  # "Pto"
print(texto[::-1])  # "nohtyP"



### Operaciones de Comparación
print(f"\nOperaciones de Comparación:")

# Comparaciones
texto1 = "abc"
texto2 = "def"
print(texto1 < texto2)  # True
print(texto1 == texto2)  # False
print(texto1 != texto2)  # True




### Operador in
print(f"\nOperador in:")

# Verificar si una subcadena existe
texto = "Python Programming"
print("Python" in texto)  # True
print("Java" in texto)  # False




### Formateo de Cadenas
print(f"\nFormateo de cadenas:")
# % operador (antiguo estilo)
nombre = "Juan"
edad = 25
print("Me llamo %s y tengo %d años" % (nombre, edad))

# str.format()
print("Me llamo {} y tengo {} años".format(nombre, edad))

# f-strings (Python 3.6+)
print(f"Me llamo {nombre} y tengo {edad} años")

# Formato con especificadores
numero = 3.14159
print(f"{numero:.2f}")  # "3.14"



### Raw Strings
print(f"\nRaw Strings:")

# Strings crudos (ignoran caracteres de escape)
print(r"C:\Users\nombre")  # Imprime literalmente \




### Multiple Strings
print(f"\nMultiple Strings:")

texto = """
Esta es una cadena
de múltiples
líneas
"""


### Concatenación Implícita
print(f"\nConcatenación Implícita:")

# Python concatena automáticamente strings adyacentes
texto = ("Primera línea "
         "Segunda línea "
         "Tercera línea")



### Bytes y Bytearray
print(f"\nBytes y Bytearray:")

# Conversión entre strings y bytes
texto = "Hola"
bytes_texto = texto.encode('utf-8')
texto_original = bytes_texto.decode('utf-8')




### DIFICULTAD EXTRA
print(f"\nDIFICULTAD EXTRA:")

def es_palindromo(word1):
    word1 = word1.lower().replace(" ", "")
    return word1 == word1[::-1]

def son_anagramas(word1, word2):
    word1 = word1.lower().replace(" ", "")
    word2 = word2.lower().replace(" ", "")
    return sorted(word1) == sorted(word2)

def es_isograma(word1):
    word1 = word1.lower().replace(" ", "")
    return len(word1) == len(set(word1))




    # palidromo   # Se lee de derecha a izquierda por igual

    # anagrama   # Palabra que mediante la reorganinación crea otra palabra

    # isograma   # Palabra donde no se repite ninguna letra

def dificultad_extra(word1, word2):
    print("\nComprobaciones de palabras:")
    print(f"Palabras a analizar: '{word1}' y '{word2}'")
    
    # Comprobación de palíndromos
    print(f"\n¿Son palíndromos?")
    print(f"'{word1}' es palíndromo: {es_palindromo(word1)}")
    print(f"'{word2}' es palíndromo: {es_palindromo(word2)}")
    
    # Comprobación de anagramas
    print(f"\n¿Son anagramas entre sí?")
    print(f"'{word1}' y '{word2}' son anagramas: {son_anagramas(word1, word2)}")
    
    # Comprobación de isogramas
    print(f"\n¿Son isogramas?")
    print(f"'{word1}' es isograma: {es_isograma(word1)}")
    print(f"'{word2}' es isograma: {es_isograma(word2)}")

# Ejemplos de uso:
dificultad_extra("reconocer", "amor") # palíndromo, no anagrama, no isograma
dificultad_extra("amor", "roma")      # no palíndromo, sí anagrama, sí isograma
dificultad_extra("murcielago", "computadora") # no palíndromo, no anagrama, sí isograma