try:
    numero = float(input("Ingresa un número: "))
    
    if numero > 0:
        print("El número es Positivo.")
    elif numero < 0:
        print("El número es Negativo.")
    else:
        print("El número es igual a Cero.")
except ValueError:
    print("Error: Debes ingresar un valor numérico válido.")