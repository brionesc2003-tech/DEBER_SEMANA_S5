#Crear una calculadora modular con funciones separadas para:
#sumar,
#restar,
#multiplicar,
#dividir.
#Debe existir una función principal que:
#pida dos números,
#pida la operación,
#llame a la función correspondiente,
#muestre el resultado.

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    
    if b == 0:
        return "Error: No se puede dividir entre cero."
    return a / b

def calculadora():
    print("--- CALCULADORA MODULAR ---")
  
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))
    
    print("\nOperaciones disponibles:")
    print(" +  : Sumar")
    print(" -  : Restar")
    print(" * : Multiplicar")
    print(" /  : Dividir")
    operacion = input("Elige una operación (+, -, *, /): ")
    
    resultado = None  
    
    if operacion == "+":
        resultado = sumar(num1, num2)
    elif operacion == "-":
        resultado = restar(num1, num2)
    elif operacion == "*":
        resultado = multiplicar(num1, num2)
    elif operacion == "/":
        resultado = dividir(num1, num2)
    else:
        resultado = "Operación no válida."

    print("\n-------------------------")
    print(f"Resultado: {resultado}")
    print("-------------------------")


calculadora()