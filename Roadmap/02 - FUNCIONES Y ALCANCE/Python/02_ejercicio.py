#!/usr/bin/env python3

### FUNCIONES Y ALCANCE

### Función sin Arg
print(f"\nFunción sin Arg")
def imprimir():
    print("Hola, Mundo")

imprimir()


### Función con Arg
print(f"\nFunción con Arg")
def imprimir_pantalla(texto):
    print(texto)
texto = "Hola, Python"

imprimir_pantalla(texto)


### Función con Args
print(f"\nFunción con Args")
def imprimir_argumentos(texto, numero):
    print(texto, numero)

imprimir_argumentos(texto="Hola,", numero=1)


### Función con return
print(f"\nFunción con return")
def suma(a, b):
    return a + b  # Retorna el resultado

resultado = suma(5, 3)
print(f"El resultado es: {resultado}")



### Variable LOCAL
print(f"\nVariable LOCAL")
def ejemplo_local():
    variable_local = "Solo existo aquí"
    print(variable_local)

ejemplo_local()
# print(variable_local)  # Esto daría error


### Variable GLOBAL
print(f"\nVariable GLOBAL")
y = 20

def ejemplo_global():
    global y    # Declaramos que usamos la variable global
    y = 30      # Modificamos la variable GLOBAL
    print(y)

print(y)            #20
ejemplo_global()    #30
print(y)            #30



### DIFICULTAD EXTRA ###
print(f"\nDIFICULTAD EXTRA")

def dificultad_extra(texto1, texto2):
    count = 0
    for num in list(range(1,101)):
        if num % 3 == 0 and num % 5 == 0:
            print(texto1 + texto2)
            count += 1
        elif num % 3 == 0:
            print(texto1)
            count += 1
        elif num % 5 == 0:
            print(texto2)
            count += 1
        else:
            print(num)
    print(f"\n{count} veces")

dificultad_extra(texto1="FUZZ", texto2="BUZZ")


