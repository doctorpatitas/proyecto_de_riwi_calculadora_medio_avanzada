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