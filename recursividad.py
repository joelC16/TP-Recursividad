# Actividad 1: Factorial recursivo:
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Ingrese un número: "))

for i in range(1, num + 1):
    print(f"{i}! = {factorial(i)}")


# Actividad 2: Fibbonacci recursivo:
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

posicion = int(input("Ingrese una posición: "))

for i in range(posicion + 1):
    print(fibonacci(i), end=" ")


# Actividad 3: Potencia recursiva:
def potencia(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencia(base, exponente - 1)

base = int(input("Ingrese la base: "))
exponente = int(input("Ingrese el exponente: "))

print("Resultado:", potencia(base, exponente))




# Actividad 4: Convertir un número decimal a binario usando recursividad:
def decimal_a_binario(n):
    if n == 0:
        return ""
    else:
        return decimal_a_binario(n // 2) + str(n % 2)

numero = int(input("Ingrese un número entero positivo: "))

if numero == 0:
    print("Binario: 0")
else:
    print("Binario:", decimal_a_binario(numero))





# Actividad 5: Palíndromo recursivo:
def es_palindromo(palabra):
    if len(palabra) <= 1:
        return True

    if palabra[0] != palabra[-1]:
        return False

    return es_palindromo(palabra[1:-1])

palabra = input("Ingrese una palabra: ")

print(es_palindromo(palabra))





# Actividad 6: Suma de dígitos de un número usando recursividad:
def suma_digitos(n):
    if n < 10:
        return n
    else:
        return (n % 10) + suma_digitos(n // 10)

numero = int(input("Ingrese un número: "))

print("La suma de los dígitos es:", suma_digitos(numero))






# Actividad 7: Contar bloques de una pirámide
def contar_bloques(n):
    if n == 1:
        return 1
    else:
        return n + contar_bloques(n - 1)

n = int(input("Ingrese la cantidad de bloques de la base: "))

print("Total de bloques:", contar_bloques(n))



# Actividad 8: Contar cuántas veces aparece un dígito en un número
def contar_digito(numero, digito):
    if numero == 0:
        return 0

    if numero % 10 == digito:
        return 1 + contar_digito(numero // 10, digito)
    else:
        return contar_digito(numero // 10, digito)

numero = int(input("Ingrese un número: "))
digito = int(input("Ingrese el dígito a buscar: "))

print("Cantidad de apariciones:", contar_digito(numero, digito))
