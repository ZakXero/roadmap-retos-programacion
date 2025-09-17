#!/usr/bin/env python3

### RECURSIVIDAD
print(f"\nRecursividad 1:")
def recursividad():
    ran = range(0, 100)
    for n in ran:
        print(n)

recursividad()

# Versión recursiva
print(f"\nRecursividad 2:")
def imprimir_numeros(n):
    # Caso base
    if n >= 100:
        return
    
    # Acción
    print(n)
    
    # Caso recursivo
    imprimir_numeros(n + 1)

imprimir_numeros(n=7)




### DIFICULTAD EXTRA

## FACTORIAL NÚMERO
print(f"\nFactorial Número:")
def factorial_numero(n):
    if n == 1:
        return 1
    else:
        print(n)
        return n * factorial_numero(n-1)

factorial_numero(5)



## FIBONACCI
print(f"\nFibonacci:")
def fibonacci():
    a, b = 0, 1
    while a < 10:
        print(a)
        a, b = b, a+b


fibonacci()