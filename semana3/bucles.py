import random

# ==========================================
# EJERCICIO 1 – NÚMEROS PARES EN UN RANGO
# ==========================================
print("--- EJERCICIO 1: Números Pares en un Rango ---")
try:
    limite_inferior = int(input("Ingrese el límite inferior: "))
    limite_superior = int(input("Ingrese el límite superior: "))
    
    if limite_inferior > limite_superior:
        print("Error: El límite inferior no puede ser mayor que el superior.\n")
    else:
        print(f"Números pares entre {limite_inferior} y {limite_superior}:")
        for i in range(limite_inferior, limite_superior + 1):
            if i % 2 == 0:
                print(i, end=" ")
        print("\n")
except ValueError:
    print("Error: Ingrese números enteros válidos.\n")


# ==========================================
# EJERCICIO 2 – TABLA DE MULTIPLICAR
# ==========================================
print("--- EJERCICIO 2: Tabla de Multiplicar ---")
try:
    numero_tabla = int(input("Ingrese un número entero para ver su tabla de multiplicar: "))
    
    print(f"Tabla del {numero_tabla}:")
    for i in range(1, 11):
        resultado = numero_tabla * i
        print(f"{numero_tabla} x {i} = {resultado}")
    print()
except ValueError:
    print("Error: Ingrese un número entero válido.\n")


# ==========================================
# EJERCICIO 3 – SUMA DE NÚMEROS
# ==========================================
print("--- EJERCICIO 3: Suma de Números (Hasta ingresar un negativo) ---")
suma_total = 0
numero_ingresado = 0

print("Ingrese números enteros positivos (ingrese un número negativo para terminar):")
while numero_ingresado >= 0:
    try:
        numero_ingresado = int(input("Ingrese un número: "))
        if numero_ingresado >= 0:
            suma_total += numero_ingresado
        else:
            print("Número negativo detectado. Finalizando suma...")
    except ValueError:
        print("Error: Ingrese un valor entero válido.")

print(f"La suma total de los números ingresados es: {suma_total}\n")


# ==========================================
# EJERCICIO 4 – ADIVINA EL NÚMERO
# ==========================================
print("--- EJERCICIO 4: Adivina el Número ---")
numero_secreto = random.randint(1, 10)
intentos = 0
adivinado = False

print("Se ha generado un número secreto entre 1 y 10. ¡Intenta adivinarlo!")

while not adivinado:
    try:
        intento_usuario = int(input("Adivina el número (1 al 10): "))
        intentos += 1
        
        if intento_usuario == numero_secreto:
            print(f"¡Felicitaciones! Has adivinado el número.")
            print(f"Número de intentos realizados: {intentos}\n")
            adivinado = True
        elif intento_usuario < numero_secreto:
            print("El número secreto es mayor. Sigue intentando.")
        else:
            print("El número secreto es menor. Sigue intentando.")
    except ValueError:
        print("Error: Ingrese un número entero válido.")