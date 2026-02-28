
# EJERCICIOS KATAS PYTHON

# 1. Escribe una función que reciba una cadena de texto como parámetro
# y devuelva un diccionario con las frecuencias de cada letra.
# Los espacios no deben ser considerados.

def frecuencia_letras(texto):
    frecuencias = {}

    for letra in texto:
        if letra != " ":
            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                frecuencias[letra] = 1

    return frecuencias


# 2. Dada una lista de números, obtén una nueva lista
# con el doble de cada valor. Usa la función map().

def doble_numeros(lista):
    return list(map(lambda x: x * 2, lista))


# 3. Escribe una función que tome una lista de palabras y una palabra objetivo.
# Devuelve una lista con las palabras que contengan la palabra objetivo.

def filtrar_palabras(lista_palabras, palabra_objetivo):
    resultado = []

    for palabra in lista_palabras:
        if palabra_objetivo in palabra:
            resultado.append(palabra)

    return resultado


# 4. Genera una función que calcule la diferencia
# entre los valores de dos listas. Usa la función map().

def diferencia_listas(lista1, lista2):
    return list(map(lambda a, b: a - b, lista1, lista2))


# 5. Escribe una función que calcule la media de una lista de números
# y determine si está aprobado o suspenso.
# Devuelve una tupla con la media y el estado.

def evaluar_notas(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)

    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"

    return media, estado


# 6. Escribe una función que calcule el factorial
# de un número de manera recursiva.

def factorial(numero):
    if numero == 1:
        return 1
    else:
        return numero * factorial(numero - 1)


# 7. Genera una función que convierta una lista de tuplas
# a una lista de strings. Usa la función map().

def convertir_tuplas_a_strings(lista_tuplas):
    def tupla_a_string(tupla):
        return " ".join(tupla)

    return list(map(tupla_a_string, lista_tuplas))



# Ejercicio 8
# Escribe un programa que pida al usuario dos números e intente dividirlos.
# Maneja excepciones si los valores no son numéricos o si se divide entre cero.


try:
    a = float(input("Introduce el primer número: "))
    b = float(input("Introduce el segundo número: "))
    resultado = a / b
    print(f"Resultado de la división: {resultado}")
except ValueError:
    print("Error: Debes introducir números.")
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")

# Ejercicio 9
# Escribe una función que tome una lista de nombres de mascotas
# y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España.
# Usa la función filter().


def filtrar_mascotas(lista_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]

    def mascota_valida(mascota):
        return mascota not in prohibidas

    return list(filter(mascota_valida, lista_mascotas))


# Ejercicio 10
# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada.

class ListaVaciaError(Exception):
    pass

def calcular_promedio(numeros):
    if not numeros:
        raise ListaVaciaError("La lista está vacía")
    return sum(numeros) / len(numeros)

try:
    print(calcular_promedio([]))
except ListaVaciaError as error:
    print(error)

    # Ejercicio 11:
# Programa que pide la edad al usuario y controla errores

try:
    edad = int(input("Introduce tu edad: "))

    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120")

    print(f"Tu edad es {edad}")

except ValueError as error:
    print("Error:", error)

    # Ejercicio 12:
# Devuelve una lista con la longitud de cada palabra de una frase

def longitud_palabras(frase):
    palabras = frase.split()
    longitudes = list(map(len, palabras))
    return longitudes

print(longitud_palabras("Hola me llamo Ana"))


# Ejercicio 13:
# Genera una función que, para un conjunto de caracteres,
# devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas.
# Las letras no pueden estar repetidas. Usa la función map().

# Función que recibe una letra y devuelve una tupla
# con la letra en mayúscula y minúscula
def convertir(letra):
    return (letra.upper(), letra.lower())

# Función principal que usa map para aplicar la función convertir
def mayus_minus(caracteres):
    return list(map(convertir, caracteres))

# Ejemplo de uso
print(mayus_minus({'a', 'B', 'c'}))


# Ejercicio 14:
# Retorna las palabras que comienzan con una letra específica usando filter()

# Función que comprueba si una palabra empieza por una letra
def empieza_con_letra(palabra, letra):
    return palabra.startswith(letra)

# Función principal que usa filter
def filtrar_palabras(lista_palabras, letra):
    return list(filter(lambda palabra: empieza_con_letra(palabra, letra), lista_palabras))

# Ejemplo de uso
palabras = ["casa", "coche", "perro", "camino", "gato"]
print(filtrar_palabras(palabras, "c"))


# Ejercicio 15:
# Suma 3 a cada número de una lista usando map y lambda

# Función lambda que suma 3 a un número
def sumar_tres(lista):
    return list(map(lambda x: x + 3, lista))

# Ejemplo de uso
print(sumar_tres([1, 2, 3]))  # [4, 5, 6]


# Ejercicio 16:
# Devuelve palabras más largas que n usando filter

# Función que filtra palabras según su longitud
def palabras_mas_largas(texto, n):
    palabras = texto.split()  # Separa el texto en palabras
    return list(filter(lambda p: len(p) > n, palabras))

# Ejemplo de uso
print(palabras_mas_largas("Python es un lenguaje poderoso", 6))


# Ejercicio 17:
# Convierte una lista de dígitos en un número usando reduce

from functools import reduce

# Función que transforma la lista en un número
def lista_a_numero(lista):
    return reduce(lambda x, y: x * 10 + y, lista)

# Ejemplo de uso
print(lista_a_numero([5, 7, 2]))


# Ejercicio 18:
# Filtra estudiantes con calificación >= 90

estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 85},
    {"nombre": "María", "edad": 19, "calificacion": 90}
]

destacados = list(filter(lambda e: e["calificacion"] >= 90, estudiantes))

# Ejemplo de uso
print(destacados)

# Ejercicio 19:
# Filtra los números impares de una lista

def filtrar_impares(lista):
    return list(filter(lambda x: x % 2 != 0, lista))

# Ejemplo de uso
print(filtrar_impares([1, 2, 3, 4, 5]))


# Ejercicio 20:
# Obtiene solo los valores enteros de una lista

def solo_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

# Ejemplo de uso
print(solo_enteros([1, "hola", 3, "mundo", 5]))





# Ejercicio 21:
# Calcula el cubo de un número usando lambda

# Lambda = función pequeña que eleva al cubo
cubo = lambda x: x ** 3

# Ejemplo de uso
print(cubo(3))  # 27


# Ejercicio 22:
# Calcula el producto total de una lista usando reduce

from functools import reduce

def producto_total(lista):
    # reduce aplica la función lambda a todos los elementos
    # lambda x, y: x * y → multiplica el acumulado x por y
    return reduce(lambda x, y: x * y, lista)

# Ejemplo de uso
print(producto_total([2, 3, 4]))  # 24


# Ejercicio 23:
# Concatena una lista de palabras usando reduce

from functools import reduce

def concatenar(lista):
    # reduce une las palabras paso a paso
    return reduce(lambda x, y: x + y, lista)

# Ejemplo de uso
print(concatenar(["Hola", " ", "Mundo"]))  # Hola Mundo



# Ejercicio 24:
# Calcula la diferencia total de los valores de una lista usando reduce

from functools import reduce

def diferencia_total(lista):
    # reduce resta los elementos de la lista uno a uno
    return reduce(lambda x, y: x - y, lista)

# Ejemplo de uso
print(diferencia_total([10, 2, 3]))  # 5


# Ejercicio 25:
# Cuenta el número de caracteres en una cadena de texto

def contar_caracteres(cadena):
    # len() devuelve la cantidad de caracteres de la cadena
    return len(cadena)

# Ejemplo de uso
print(contar_caracteres("Hola mundo"))  # 10


# Ejercicio 26:
# Calcula el resto de la división entre dos números dados usando lambda

# Lambda que recibe dos números y devuelve el resto de la división
resto = lambda a, b: a % b

# Ejemplo de uso
print(resto(10, 3))  # 1


# Ejercicio 27:
# Calcula el promedio de una lista de números

def promedio(lista):
    # sum(lista) → suma todos los números
    # len(lista) → cantidad de números
    return sum(lista) / len(lista)

# Ejemplo de uso
print(promedio([10, 20, 30, 40]))  # 25.0




# Ejercicio 28:
# Devuelve el primer elemento duplicado de una lista

def primer_duplicado(lista):
    vistos = set()  # conjunto para guardar los elementos que ya hemos visto
    for elemento in lista:
        if elemento in vistos:
            return elemento  # devolvemos el primer duplicado
        vistos.add(elemento)  # agregamos el elemento al conjunto
    return None  # si no hay duplicados

# Ejemplo de uso
print(primer_duplicado([1, 2, 3, 2, 4]))  # Salida: 2

# Ejercicio 29:
# Convierte un valor en texto y enmascara todos los caracteres con '#' excepto los últimos cuatro

def enmascarar_variable(valor):
    texto = str(valor)      # convertir el valor a texto
    resultado = ""          # empezamos con un resultado vacío
    
    # recorremos cada carácter de la cadena
    for caracter in texto:
        # si estamos en los últimos 4 caracteres, lo dejamos tal cual
        if len(resultado) >= len(texto) - 4:
            resultado = resultado + caracter
        else:
            resultado = resultado + "#"  # si no, ponemos #
    
    return resultado

# Ejemplo de uso con palabras
print(enmascarar_variable("holaamigos"))  # ######igos
print(enmascarar_variable("python"))      # ##thon
print(enmascarar_variable("casa"))        # casa


# Ejercicio 30:
# Determina si dos palabras son anagramas (asumiendo que ya están en minúsculas)

def son_anagramas(palabra1, palabra2):
    return sorted(palabra1) == sorted(palabra2)

# Ejemplo de uso
print(son_anagramas("roma", "amor"))       # True
print(son_anagramas("python", "typhon"))  # True
print(son_anagramas("hola", "adios"))     # False


# Ejercicio 31:
# Solicita al usuario una lista de nombres y luego un nombre a buscar
# Si el nombre está en la lista, imprime un mensaje
# Si no, lanza una excepción

def buscar_nombre():
    nombres = input("Ingresa una lista de nombres separados por comas: ").split(",")
    nombres = [nombre.strip() for nombre in nombres]  # quitamos espacios
    nombre_buscar = input("Ingresa el nombre a buscar: ").strip()
    
    if nombre_buscar in nombres:
        print(nombre_buscar + " fue encontrado en la lista.")
    else:
        raise Exception(nombre_buscar + " no se encuentra en la lista.")

# Ejemplo de uso
# buscar_nombre()  # Al ejecutarlo, pedirá nombres y luego el nombre a buscar


# Ejercicio 32:
# Toma un nombre completo y una lista de empleados
# Devuelve el puesto si se encuentra, si no un mensaje indicando que no trabaja aquí

def obtener_puesto(nombre, empleados):
    for empleado in empleados:
        if empleado['nombre'] == nombre:
            return empleado['puesto']
    return "La persona no trabaja aquí."

# Ejemplo de uso
empleados = [
    {"nombre": "Juan Perez", "puesto": "Gerente"},
    {"nombre": "Ana Lopez", "puesto": "Secretaria"}
]
print(obtener_puesto("Ana Lopez", empleados))  # Secretaria
print(obtener_puesto("Carlos", empleados))    # La persona no trabaja aquí.


# Ejercicio 33:
# Crea una función lambda que sume elementos correspondientes de dos listas

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

suma_listas = list(map(lambda x, y: x + y, lista1, lista2))

# Ejemplo de uso
print(suma_listas)  # [5, 7, 9]


# Ejercicio 34:
# Crea la clase Arbol con tronco y ramas
# Métodos: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol

class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        for i in range(len(self.ramas)):
            self.ramas[i] += 1

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)

    def info_arbol(self):
        return f"Tronco: {self.tronco}, Ramas: {self.ramas}"

# Ejemplo de uso
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.quitar_rama(2)
print(arbol.info_arbol())  # Tronco: 2, Ramas: [2, 2]


# Ejercicio 35:
# Clase UsuarioBanco con nombre, saldo y cuenta corriente
# Métodos: agregar_dinero, retirar_dinero, transferir_dinero

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad

    def retirar_dinero(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
        else:
            raise Exception("Saldo insuficiente")

    def transferir_dinero(self, otro_usuario, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            otro_usuario.saldo += cantidad
        else:
            raise Exception("Saldo insuficiente para transferir")

# Ejemplo de uso
alice = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

bob.agregar_dinero(20)
bob.transferir_dinero(alice, 80)
alice.retirar_dinero(50)

print(alice.saldo)  # 130
print(bob.saldo)    # -10



# Ejercicio 36:
# Procesa un texto según la opción: contar palabras, reemplazar palabras o eliminar palabra

def contar_palabras(texto):
    palabras = texto.split()  # separa el texto en palabras
    conteo = {}
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def reemplazar_palabras(texto, original, nuevo):
    return texto.replace(original, nuevo)

def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    palabras = [p for p in palabras if p != palabra]
    return " ".join(palabras)

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)

# Ejemplo de uso
texto = "hola mundo hola"
print(procesar_texto(texto, "contar"))           # {'hola': 2, 'mundo': 1}
print(procesar_texto(texto, "reemplazar", "hola", "hi"))  # hi mundo hi
print(procesar_texto(texto, "eliminar", "hola"))           # mundo



# Ejercicio 37:
# Indica si es de día, tarde o noche según la hora ingresada

hora = int(input("Ingresa la hora (0-23): "))

if 6 <= hora < 12:
    print("Es de día")
elif 12 <= hora < 18:  # CORRECTO: se usa 'elif' en lugar de 'else if'
    print("Es de tarde")
else:
    print("Es de noche")



# Ejercicio 38:
# Determina la calificación en texto según la nota numérica

nota = int(input("Ingresa la calificación (0-100): "))

if 0 <= nota <= 69:
    print("Insuficiente")
elif 70 <= nota <= 79:
    print("Bien")
elif 80 <= nota <= 89:
    print("Muy bien")
elif 90 <= nota <= 100:
    print("Excelente")



# Ejercicio 39:
# Calcula área de figura según tipo: rectángulo, círculo o triángulo

import math

def area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    elif figura == "circulo":
        radio, = datos
        return math.pi * radio**2

# Ejemplo de uso
print(area("rectangulo", (5, 10)))  # 50
print(area("triangulo", (4, 6)))    # 12.0
print(area("circulo", (3,)))        # 28.27...


# Ejercicio 40:
# Calcula el precio final de una compra con posible descuento

precio = float(input("Precio original del artículo: "))
tiene_cupon = input("¿Tienes cupón de descuento? (sí/no): ").lower()

if tiene_cupon == "sí":
    descuento = float(input("Valor del cupón: "))
    if descuento > 0:
        precio -= descuento

print("Precio final de la compra:", precio)


