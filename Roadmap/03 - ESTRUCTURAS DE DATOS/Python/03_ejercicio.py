#!/usr/bin/env python3

### Tipos de Estructuras Soportadas
## Listas
print(f"\nListas / List:")
lista = [0, 1, 2, 3]
print(type(lista))
print(lista)

# Append
lista.append(4)
print(lista)

# Extend
lista.extend(lista)
print(lista)

# Insert
lista.insert(0, 0)
print(lista)

# Remove
lista.remove(0)
print(lista)

# Pop
lista.pop(0)    # Elimina y devuelve el elemento en posición i
print(lista)

# Index
elemento = lista.index(0)   # Busca el VALOR y da la POSICIÓN del VALOR
print(f"Elemento: {elemento} ,Indíce: 0")
elementos = [20, 1 ,2 ,3, 0]
# Usando index para BUSCAR un valor
posicion = elementos.index(20)  # Devuelve 1 porque 20 está en posición 1
print(f"El número 20 está en la posición: {posicion}")

# Usando [] para ACCEDER a una posición
elemento = elementos[0]  # Devuelve 4 porque está en posición 0
print(f"En la posición 0 está el número: {elemento}")

# Copy
nueva_lista = lista.copy()
print(nueva_lista)

# Clear
lista.clear()
print(lista)

# Reverse
nueva_lista.reverse()
print(nueva_lista)

# Sort (Ordenar Ascendente y Descendente)
nueva_lista.sort()
print(nueva_lista)

# Count
print(f"Se repite 1: {nueva_lista.count(1)} veces.")



## Tuplas
print(f"\nTuplas / Tuple:")
tupla = (0, 1, 2, 3)
print(type(tupla))

elem = tupla.index(0)
print(f"El elemento 0 esta en la posición: {elem}")

count = tupla.count(0)
print(f"Se repite el valor 0: {count} veces.")




## Dict
print(f"\nDict:")
diccionario = {"KEY": "VALOR", "ID": 12345, "NOMBRE": "Gardal", 123: 321}
print(type(diccionario))

# Copy
dictt = diccionario.copy()
print(dictt)

# Get
print(f"Obtencion del VALOR de la KEY: {diccionario.get('KEY')}")

# Items
for clave, valor in diccionario.items():
    print(f"Clave: {clave}, Valor: {valor}")
print(f"Items: {diccionario.items()}")

# Pop
valor = diccionario.pop(123)
print(f"Valor eliminado:{valor}")
print("Despues de pop: ", diccionario)

# Popitem
ultimo = diccionario.popitem()   # Elimina el último Item
print(f"Ultimo elemnto eliminado: {ultimo}")
print("Después de popitem: ", diccionario)

# Setdefault
default_dict = diccionario.setdefault("edad", 56)
print(default_dict)

# Update
diccionario.update({"ciudad": "Paris"})

# Values
valores = diccionario.values()
print(valores)
# Fromkeys
claves = [1 ,2, 3]
nuevo_dict = diccionario.fromkeys(claves, 0)
print(nuevo_dict)

# Keys
print(diccionario.keys())
print(diccionario)



# Conjunto / Set
print(f"\nConjuntos / Set:")
conjunto1 = {1, 2, 3, 4}
conjunto2 = {3, 4, 5, 6}

# add(): Añade un elemento
conjunto1.add(5)
print("Después de add:", conjunto1)

# clear(): Elimina todos los elementos
conjunto_temp = conjunto1.copy()
conjunto_temp.clear()
print("Después de clear:", conjunto_temp)

# copy(): Crea una copia del conjunto
copia = conjunto1.copy()
print("Copia del conjunto:", copia)


# difference_update(): Actualiza el conjunto con la diferencia
conjunto1.difference_update(conjunto2)
print("Después de difference_update:", conjunto1)

# discard(): Elimina un elemento si existe
conjunto1.discard(5)
print("Después de discard:", conjunto1)


# intersection_update(): Actualiza el conjunto con la intersección
conjunto1.intersection_update(conjunto2)
print("Después de intersection_update:", conjunto1)

# isdisjoint(): Comprueba si no hay elementos comunes
print("¿Son disjuntos?:", conjunto1.isdisjoint(conjunto2))

# issubset(): Comprueba si es subconjunto
print("¿Es subconjunto?:", conjunto1.issubset(conjunto2))

# issuperset(): Comprueba si es superconjunto
print("¿Es superconjunto?:", conjunto1.issuperset(conjunto2))

# pop(): Elimina y devuelve un elemento arbitrario
conjunto1.add(1)
conjunto1.add(2)
elemento = conjunto1.pop()
print("Elemento eliminado con pop:", elemento)

# remove(): Elimina un elemento (error si no existe)
conjunto1.add(2)
conjunto1.remove(2)
print("Después de remove:", conjunto1)

# symmetric_difference(): Devuelve la diferencia simétrica
sim_diff = conjunto1.symmetric_difference(conjunto2)
print("Diferencia simétrica:", sim_diff)

# symmetric_difference_update(): Actualiza con la diferencia simétrica
conjunto1.symmetric_difference_update(conjunto2)
print("Después de symmetric_difference_update:", conjunto1)


# update(): Actualiza el conjunto con la unión
conjunto1.update(conjunto2)
print("Después de update:", conjunto1)

# Operaciones entre conjuntos
otro_conjunto = {3, 4, 5}
print("Unión:", conjunto1.union(otro_conjunto))
print("Intersección:", conjunto1.intersection(otro_conjunto))
print("Diferencia:", conjunto1.difference(otro_conjunto))



## Transformaciones
print(f"\nTrasnformaciones:")
lista_a_tupla = tuple([1, 2, 3])
print(type(lista_a_tupla))
print(lista_a_tupla)

tupla_a_lista = list((1, 2, 3))
print(type(tupla_a_lista))
print(tupla_a_lista)

lista_a_dict = dict({1: 2, 2: 3, 3: 3})
print(type(lista_a_dict))
print(lista_a_dict)

lista_a_set = set({1, 2, 3})
print(type(lista_a_set))
print(lista_a_set)




### DIFICULTAD EXTRA
print(f"\nDificultad Extra:")
# Agenda
class Agenda:
    
    # __init__
    def __init__(self):
        self.contactos = {} # Variable de instancía (Disponible para toda la clase)
    

    # Check number is <= 11 digits
    def check_number(self, number):
        if number.isdigit() and len(number) <= 11:
            print(f"Número correcto: {number}")
            return True
        else:
            print("Error ponga un número de 11 dígigtos.")



    # Main Agenda
    def agenda_main(self):
        while True:
            # Opciones Disponibles:
            print(f"\nAgenda de contactos:")
            print(f"Opciones disponibles:\n")
            print("1 - Imprimir agenda")
            print("2 - Insertar contacto")
            print("3 - Buscar contacto")
            print("4 - Actualizar contacto")
            print("5 - Eliminar contacto")
            print(f"6 - Salir")
            option = str(input(f"\nEliga una opción disponible: ").strip())

            # Elección de las opciones
            if option == '6':
                return False
            
            elif option == '1':
                self.imprimir_agenda()
            
            elif option == '2':
                self.insert()
            
            elif option == '3':
                self.search()
            
            elif option == '4':
                self.update()

            elif option == '5':
                self.remove_contact()

            else:
                print("Eliga una de las opciones disponibles.")



    # Insert Contact
    def insert(self):
        #while True:
        print("Insertando contacto:")
        new_contact = str(input("Nuevo contacto: ").strip())
        new_number = input("Nuevo número: ").strip()
        if self.check_number(number=new_number):
            self.contactos[new_contact] = new_number
            self.imprimir_agenda()
            return True
        
        return False
    


    # Search Contact
    def search(self):
        print(f"\nBuscando contacto:")
        search_contact = str(input(f"Contacto a buscar:\nNombre: ").strip())
        if search_contact in self.contactos:
            print(f"Número: {self.contactos[search_contact]}")
            return search_contact



    # Update Contact
    def update(self):
        print(f"\nActualizando contacto:")
        print(self.contactos)
        update_contact = str(input(f"Eliga si desea cambiar el Nombre(1) o Número(2): ").strip())

        if update_contact == '1':
            search_name = str(input(f"Contacto a buscar: ").strip())
            if search_name in self.contactos:
                print(f"Antiguo nombre: {search_name}\nNúmero: {self.contactos[search_name]}")
                old_number = self.contactos[search_name]
                new_name = str(input("Nuevo nombre: ").strip())
                if new_name.isalnum():
                    del self.contactos[search_name] # Eliminamos la entrada antigua
                    self.contactos[new_name] = old_number
                    print(f"Añadido con exito:\n", self.contactos)
                    return self.contactos
                else:
                    print("Error con el nuevo nombre.")
            else:
                print("Error: no se ha encontrado el contacto...")


        elif update_contact == '2':
            search_name = str(input(f"Nombre a buscar:").strip())
            if search_name in self.contactos:
                print(f"Actual número: {self.contactos[search_name]}")
                new_number = input("Nuevo número: ").strip()
                if new_number.isdigit() and len(new_number) <= 11:
                    self.contactos[search_name] = new_number
                    print(f"Añadido con exito:\n",self.contactos)
                else:
                    print("Error ponga un número de 11 dígigtos.")
            else:
                print("Contacto no encontrado...")
        else:
            print("Eliga una opción disponible.")



    # Remove Contact
    def remove_contact(self):
        print(f"\nEliminando contacto:")
        print(self.contactos)
        remove_contact = str(input("Contacto a eliminar:").strip())
        if remove_contact in self.contactos:
            self.contactos.pop(remove_contact)
            print(self.contactos)
        else:
            print("Error: contacto no encontrado..")



    # Imprimir Agenda
    def imprimir_agenda(self):
        for key, value in self.contactos.items():
            print(f"Nombre\tNúmero\n{key}\t{value}")



# Iniciar la clase Agenda
if __name__ == "__main__":
    agen = Agenda()
    agen.agenda_main()