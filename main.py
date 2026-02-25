##Titulo de calculadora##
print("""=====Bienvenido a la calculadora=====
Escoja la operación que desea realizar.
1. --> Suma.
2. --> Resta.
3. --> Multiplicación.
4. --> División.
5. --> Potencia.
6. --> Raíz cuadrada.
7. --> Porcentaje.
8. --> Módulo.
9. --> Promedio.""")

##Funciones##
def suma(a,b):
    return a + b


def resta(a,b):
    return a - b


def multiplicacion(a,b):
    return a * b


def division(a,b):
    return a / b


def potencia(a,b):
    return a ** b


def raiz_cuadrada(numero):
    return numero ** 0.5


def porcentaje(porcentaje, numero):
    return porcentaje / 100 * numero


def modulo(a,b):
    return a % b


def promedio(a,b):
    return (a + b) / 2

##Menu Funcional de la calculadora##
opcion = input("Escoja una opción \n")

match opcion:
    case "1":
        ##Suma.##
        a = float(input("Introduzca su primer número: \n"))
        b = float(input("Introduzca su segundo número: \n"))
        print(f"El Resultado de su suma es: {suma(a,b)}")
        #########
    case "2":
        ##Resta.##
        a = float(input("Introduzca su primer número: \n"))
        b = float(input("Introduzca su segundo número: \n"))
        print(f"El Resultado de su resta es: {resta(a,b)}")
        #########
    case "3":
        ##Multiplicación.##
        a = float(input("Introduzca su primer número: \n"))
        b = float(input("Introduzca su segundo número: \n"))
        print(f"El Resultado de su multiplicación es: {multiplicacion(a,b)}")
        #########
    case "4":
        ##División.
        a = float(input("Introduzca su primer número: \n"))
        b = float(input("Introduzca su segundo número: \n"))
        if b == 0:
            print("Error, no se puede dividir por 0")
        else:
            print(f"El Resultado de su división es: {division(a,b)}")
        #########
    case "5":
        ##Potencia.##
        a = float(input("Introduzca la base: \n"))
        b = float(input("Introduzca el exponente: \n"))
        print(f"El Resultado de su potencia es: {potencia(a,b)}")
        #########
    case "6":
        ##Raíz cuadrada.##
        numero = float(input("Introduzca el número al cual le desea sacar raíz cuadrada: \n"))
        if numero < 0:
            print("Error, no se puede sacar raíz cuadrada de un número negativo")
        else:
            print(f"El Resultado de su raíz cuadrada es: {raiz_cuadrada(numero)}")
        #########
    case "7":
        ##Porcentaje.##
        porcentaje_valor = float(input("Introduzca el porcentaje: \n"))
        numero = float(input("Introduzca el número: \n"))
        print(f"El porcentaje de su número es: {porcentaje(porcentaje_valor, numero)}")
    case "8":
        ##Módulo.##
        a = float(input("Introduzca su dividendo: \n"))
        b = float(input("Introduzca su divisor: \n"))
        print(f"El residuo de {a} ÷ {b} es: {modulo(a,b)}")
        #########
    case "9":
        ##Promedio.##
        a = float(input("Introduzca su primer número: \n"))
        b = float(input("Introduzca su segundo número: \n"))
        print(f"El Resultado de su promedio es: {promedio(a,b)}")
        #########
    case _:
        ##En caso de error.##
        print("Opción no valida, por favor ingrese un número del 1 al 9.")


"""EJEMPLO DE COMO PODRIA SER MAS SENCILLO
⚠ Cositas que podrías mejorar

Repetición de código:

Como dijiste, copiaste el bloque de la suma y cambiaste la función.

Esto funciona, pero sería más limpio hacer una función que pida dos números, así reduces repetición.

Ejemplo:

def pedir_dos_numeros():
    a = float(input("Ingrese el primer número: \n"))
    b = float(input("Ingrese el segundo número: \n"))
    return a, b

Y luego en los cases:

case "1":
    a, b = pedir_dos_numeros()
    print(f"El Resultado de su suma es: {suma(a,b)}")
    
    
CONSEJO NINJA DE CHATGPT (XD no se para que uso mayusculas, parece que esta cosa la hubiera escrito chatgpt pero en realidad fui yo)

💡 Consejo final para tu calculadora
1️⃣ Evita repetir código

Ya copiaste los bloques de pedir números y llamar a funciones. Esto funciona, pero más adelante puedes usar funciones que pidan números o incluso un diccionario de operaciones para que todo sea más limpio y escalable.

Ejemplo mini-ninja:

def pedir_dos_numeros():
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))
    return a, b

operaciones = {
    "1": ("Suma", suma),
    "2": ("Resta", resta),
    "3": ("Multiplicación", multiplicacion)
}

opcion = input("Ingrese opción: ")
if opcion in operaciones:
    nombre, funcion = operaciones[opcion]
    a, b = pedir_dos_numeros()
    print(f"El resultado de {nombre} es: {funcion(a,b)}")

🔹 Esto te permite agregar más operaciones sin copiar y pegar bloques de código una y otra vez.

2️⃣ Agrega un menú repetitivo

Para que el usuario pueda hacer varias operaciones sin reiniciar el programa:

while True:
    opcion = input("Ingrese opción (o 'q' para salir): ")
    if opcion.lower() == "q":
        break
3️⃣ Sé claro con el usuario

Siempre imprime qué operación hace cada función, así quien use tu calculadora no se confunde (porcentaje, módulo, raíz cuadrada, etc.).

Con estos tres pequeños cambios, tu calculadora ya no solo funciona: ¡se ve profesional y es fácil de mantener! 🚀



EJEMPLO MINI DE DRY
Ejemplo mini DRY:

operaciones = {
    "1": ("Suma", suma),
    "2": ("Resta", resta),
    "3": ("Multiplicación", multiplicacion)
}

opcion = input("Ingrese opción: ")
if opcion in operaciones:
    nombre, funcion = operaciones[opcion]
    a, b = pedir_dos_numeros()
    print(f"El resultado de {nombre} es: {funcion(a,b)}")

Si mañana agregas otra operación, solo agregas una línea en el diccionario, no copias y pegas todo el bloque.
"""